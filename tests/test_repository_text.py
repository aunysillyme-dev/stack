# SPDX-FileCopyrightText: Auny LLC and contributors
# SPDX-License-Identifier: MIT

import html
import os
import re
import subprocess
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
# Skip comments, fenced code and inline code while preserving line numbers.
MARKDOWN_LITERAL = re.compile(
    r"<!--.*?-->"
    r"|^ {0,3}(?P<fence>`{3,}|~{3,})[^\n]*\n"
    r".*?(?:^ {0,3}(?P=fence)[`~]*[ \t]*(?=\n|$)|\Z)"
    r"|(?<!`)(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)",
    re.MULTILINE | re.DOTALL,
)
LINK_START = re.compile(
    r"(?=(?P<inline>(?<!\\)\[(?:\\.|[^\[\]\\]|\[[^\[\]]*\])*\]\(\s*))"
    r"|^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*(?:\n[ \t]*)?",
    re.MULTILINE,
)
LINK_DESTINATION = re.compile(r"<([^<>\n]+)>|((?:\\.|[^\s<>()]|\([^\s()]*\))+)")


def tracked_files(*patterns):
    paths = subprocess.check_output(["git", "ls-files", "-z", "--", *patterns], cwd=ROOT)
    return [Path(os.fsdecode(path)) for path in paths.split(b"\0") if path]


class RepositoryTextTests(unittest.TestCase):
    def test_no_em_dashes_in_tracked_text(self):
        violations = []
        for path in tracked_files("*.md", "*.json", "*.txt", "*.py"):
            for number, line in enumerate((ROOT / path).read_text(encoding="utf-8").splitlines(), 1):
                if "\u2014" in line:
                    violations.append(f"{path}:{number}")
        self.assertEqual(violations, [], "Em dash found at:\n" + "\n".join(violations))

    def test_relative_markdown_links_exist(self):
        missing = []
        for path in tracked_files("*.md"):
            markdown = (ROOT / path).read_text(encoding="utf-8")
            markdown = MARKDOWN_LITERAL.sub(lambda match: re.sub(r"[^\n]", " ", match[0]), markdown)
            for link in LINK_START.finditer(markdown):
                offset = link.end("inline") if link["inline"] else link.end()
                destination = LINK_DESTINATION.match(markdown, offset)
                if destination is None:
                    continue
                raw_target = destination[1] or destination[2]
                target = html.unescape(re.sub(r"\\([^\w\s])", r"\1", raw_target))
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                local_path = unquote(url.path)
                base = ROOT if local_path.startswith("/") else ROOT / path.parent
                resolved = base / local_path.lstrip("/")
                if not (resolved.is_file() or resolved.is_dir()):
                    number = markdown.count("\n", 0, link.start()) + 1
                    missing.append(f"{path}:{number}: {raw_target}")
        self.assertEqual(missing, [], "Missing relative Markdown targets:\n" + "\n".join(missing))
