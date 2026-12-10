# SPDX-FileCopyrightText: Auny LLC and contributors
# SPDX-License-Identifier: MIT
"""Generate and verify Markdown companions, free/freemium/premium splits and per-category docs for each stack."""

import json
import re
import sys
from pathlib import Path

TIER_ORDER = ("free", "freemium", "premium")

TIER_DESCRIPTIONS = {
    "free": "Free and open-access tools and resources.",
    "freemium": "Tools and platforms with a free tier alongside paid upgrades.",
    "premium": "Paid, subscription, metered API, or paywalled resources.",
}


def tier_for(cost_class: str) -> str:
    value = cost_class.strip().lower()
    if value == "free":
        return "free"
    if value == "freemium":
        return "freemium"
    if value in ("paid", "subscription", "metered"):
        return "premium"
    raise ValueError(f"Unsupported cost_class: {cost_class}")


def render_canonical_md(title: str, canonical: dict) -> str:
    lines = [
        f"# {title} stack: core tools and workflows",
        "",
        f"Curated by @{canonical['author']} · Reviewed {canonical['reviewed']}",
        "",
        f"Source: {canonical['source']}",
        "",
        f"## Core tools ({len(canonical['tools'])})",
        "",
    ]
    for tool in canonical["tools"]:
        lines.append(f"- **[{tool['name']}]({tool['url']}):** {tool['use']}")
    lines.extend(["", f"## Workflows ({len(canonical['workflows'])})", ""])
    for wf in canonical["workflows"]:
        lines.append(f"### {wf['name']}")
        lines.append("")
        lines.append(f"Source: {wf['source']}")
        lines.append("")
        for idx, step in enumerate(wf["steps"], 1):
            lines.append(f"{idx}. {step}")
        lines.append("")
    return "\n".join(lines)


def render_entries_md(heading: str, intro: str, source: str, reviewed: str, entries: list[dict], stack_name: str) -> str:
    lines = [
        f"# {heading}",
        "",
        intro,
        "",
        f"Reviewed {reviewed} · {len(entries)} entries · Source: {source}",
        "",
    ]
    if not entries:
        lines.extend([
            f"No entries in `{stack_name}/inventory.json` are currently classified in this tier.",
            "",
            f"Check [{stack_name}/canonical.md](../canonical.md) for core tools and [{stack_name}/inventory.md](../inventory.md) for all recorded entries.",
            "",
        ])
        return "\n".join(lines)

    for entry in entries:
        model_note = f" (`{entry['model_id']}`)" if entry.get("model_id") else ""
        lines.append(
            f"- **[{entry['name']}]({entry['link']})**{model_note}: "
            f"{entry['route']} · {entry['type']} · {entry['status']} (`{entry['cost_class']}`): {entry['notes']}"
        )
    lines.append("")
    return "\n".join(lines)


def category_slug(index: int, route: str) -> str:
    """Folder name for a category: its position in inventory order plus the route in kebab case."""
    words = re.sub(r"[^a-z0-9]+", "-", route.lower().replace("&", " and ")).strip("-")
    return f"{index:02d}-{words}"


def category_outputs(folder: Path, title: str, name: str, inv: dict) -> dict[Path, str]:
    """One folder per inventory category (route), in first-appearance order, plus an index."""
    order: list[str] = []
    for entry in inv["entries"]:
        if entry["route"] not in order:
            order.append(entry["route"])
    outputs: dict[Path, str] = {}
    index_lines = [
        f"# {title} stack: categories",
        "",
        f"The {len(inv['entries'])} resources in `{name}/inventory.json`, split into {len(order)} categories.",
        "Each folder has a Markdown list for reading and a JSON file for scripts and agents.",
        "",
        f"Reviewed {inv['reviewed']} · Source: {inv['source']}",
        "",
        "| Category | Free & freemium | Paid | Total |",
        "| --- | ---: | ---: | ---: |",
    ]
    for idx, route in enumerate(order, 1):
        slug = category_slug(idx, route)
        entries = [e for e in inv["entries"] if e["route"] == route]
        paid = sum(1 for e in entries if tier_for(e["cost_class"]) == "premium")
        index_lines.append(f"| [{idx:02d}. {route}]({slug}/{slug}.md) | {len(entries) - paid} | {paid} | {len(entries)} |")
        cat_obj = {"category": route, "source": inv["source"], "reviewed": inv["reviewed"], "entries": entries}
        outputs[folder / "categories" / slug / f"{slug}.json"] = json.dumps(cat_obj, indent=2) + "\n"
        md = [
            f"# {title} stack: {route}",
            "",
            f"Reviewed {inv['reviewed']} · {len(entries)} entries ({len(entries) - paid} free or freemium, {paid} paid) · Source: {inv['source']}",
            "",
        ]
        for entry in entries:
            model_note = f" (`{entry['model_id']}`)" if entry.get("model_id") else ""
            md.append(
                f"- **[{entry['name']}]({entry['link']})**{model_note}: "
                f"{entry['type']} | {entry['status']} (`{entry['cost_class']}`): {entry['notes']}"
            )
        md.append("")
        outputs[folder / "categories" / slug / f"{slug}.md"] = "\n".join(md)
        outputs[folder / "categories" / slug / "README.md"] = "\n".join([
            f"# {title} stack: {route}",
            "",
            f"Reviewed {inv['reviewed']} · {len(entries)} entries.",
            "",
            "## Files",
            "",
            f"- [{slug}.md]({slug}.md): plain-text Markdown list for reading and browsing",
            f"- [{slug}.json]({slug}.json): structured JSON data for scripts and agents",
            "- [../README.md](../README.md): all categories",
            "- [../../inventory.md](../../inventory.md): full stack inventory in Markdown",
            "",
        ])
    index_lines.append("")
    outputs[folder / "categories" / "README.md"] = "\n".join(index_lines)
    return outputs


def root_category_outputs(folder: Path, title: str, inv: dict) -> dict[Path, str]:
    """One folder per inventory category (route), in first-appearance order, at the stack root.

    Used when stack.json sets "categories": true. The stack README's inventory table is the index.
    """
    order: list[str] = []
    for entry in inv["entries"]:
        if entry["route"] not in order:
            order.append(entry["route"])
    outputs: dict[Path, str] = {}
    for idx, route in enumerate(order, 1):
        slug = category_slug(idx, route)
        entries = [e for e in inv["entries"] if e["route"] == route]
        paid = sum(1 for e in entries if tier_for(e["cost_class"]) == "premium")
        cat_obj = {"category": route, "source": inv["source"], "reviewed": inv["reviewed"], "entries": entries}
        outputs[folder / slug / f"{slug}.json"] = json.dumps(cat_obj, indent=2) + "\n"
        md = [
            f"# {title} stack: {route}",
            "",
            f"Reviewed {inv['reviewed']} · {len(entries)} entries ({len(entries) - paid} free or freemium, {paid} paid) · Source: {inv['source']}",
            "",
        ]
        for entry in entries:
            model_note = f" (`{entry['model_id']}`)" if entry.get("model_id") else ""
            md.append(
                f"- **[{entry['name']}]({entry['link']})**{model_note}: "
                f"{entry['type']} | {entry['status']} (`{entry['cost_class']}`): {entry['notes']}"
            )
        md.append("")
        outputs[folder / slug / f"{slug}.md"] = "\n".join(md)
        outputs[folder / slug / "README.md"] = "\n".join([
            f"# {title} stack: {route}",
            "",
            f"Reviewed {inv['reviewed']} · {len(entries)} entries.",
            "",
            "## Files",
            "",
            f"- [{slug}.md]({slug}.md): plain-text Markdown list for reading and browsing",
            f"- [{slug}.json]({slug}.json): structured JSON data for scripts and agents",
            "- [../README.md#inventory](../README.md#inventory): all categories",
            "- [../inventory.md](../inventory.md): full stack inventory in Markdown",
            "",
        ])
    return outputs


def expected_outputs(root: Path) -> dict[Path, str]:
    names = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    outputs: dict[Path, str] = {}
    for name in names:
        folder = root / name
        meta = json.loads((folder / "stack.json").read_text(encoding="utf-8"))
        title = meta["title"]

        if meta.get("canonical"):
            canonical = json.loads((folder / meta["canonical"]).read_text(encoding="utf-8"))
            outputs[folder / "canonical.md"] = render_canonical_md(title, canonical)

        if meta.get("inventory"):
            inv = json.loads((folder / meta["inventory"]).read_text(encoding="utf-8"))
            entries = inv["entries"]
            # Notice no em dashes in rendered markdown
            inv_lines = [
                f"# {title} stack: full inventory",
                "",
                f"Plain-text index of all {len(entries)} recorded resources in `{name}/inventory.json`.",
                "",
                f"Reviewed {inv['reviewed']} · Source: {inv['source']}",
                "",
                *([f"- [Resources by category]({'README.md#inventory' if meta['categories'] is True else 'categories/README.md'})"]
                  if meta.get("categories") else []),
                "- [Free resources](free/free.md)",
                "- [Freemium resources](freemium/freemium.md)",
                "- [Premium / paid resources](premium/premium.md)",
                "",
                "| Name | Category / Route | Type | Status | Cost class | Notes |",
                "| --- | --- | --- | --- | --- | --- |",
            ]
            for entry in entries:
                safe_name = entry["name"].replace("|", "\\|")
                safe_route = entry["route"].replace("|", "\\|")
                safe_type = entry["type"].replace("|", "\\|")
                safe_status = entry["status"].replace("|", "\\|")
                safe_notes = entry["notes"].replace("|", "\\|")
                inv_lines.append(
                    f"| [{safe_name}]({entry['link']}) | {safe_route} | {safe_type} | {safe_status} | `{entry['cost_class']}` | {safe_notes} |"
                )
            inv_lines.append("")
            outputs[folder / "inventory.md"] = "\n".join(inv_lines)

            if meta.get("categories") is True:
                outputs.update(root_category_outputs(folder, title, inv))
            elif meta.get("categories"):
                outputs.update(category_outputs(folder, title, name, inv))

            buckets = {tier: [] for tier in TIER_ORDER}
            for entry in entries:
                buckets[tier_for(entry["cost_class"])].append(entry)

            for tier in TIER_ORDER:
                tier_entries = buckets[tier]
                tier_obj = {
                    "tier": tier,
                    "source": inv["source"],
                    "reviewed": inv["reviewed"],
                    "entries": tier_entries,
                }
                outputs[folder / tier / f"{tier}.json"] = json.dumps(tier_obj, indent=2) + "\n"

                md_lines = [
                    f"# {title} stack: {tier} resources",
                    "",
                    TIER_DESCRIPTIONS[tier],
                    "",
                    f"Reviewed {inv['reviewed']} · {len(tier_entries)} entries · Source: {inv['source']}",
                    "",
                ]
                if not tier_entries:
                    md_lines.extend([
                        f"No entries in `{name}/inventory.json` are currently classified as `{tier}`.",
                        "",
                        f"Check [canonical.md](../canonical.md) for core tools and [inventory.md](../inventory.md) for all entries.",
                        "",
                    ])
                else:
                    for entry in tier_entries:
                        model_note = f" (`{entry['model_id']}`)" if entry.get("model_id") else ""
                        md_lines.append(
                            f"- **[{entry['name']}]({entry['link']})**{model_note}: "
                            f"{entry['route']} | {entry['type']} | {entry['status']} (`{entry['cost_class']}`): {entry['notes']}"
                        )
                    md_lines.append("")
                outputs[folder / tier / f"{tier}.md"] = "\n".join(md_lines)
                readme_lines = [
                    f"# {title} stack: {tier}",
                    "",
                    TIER_DESCRIPTIONS[tier],
                    "",
                    f"Reviewed {inv['reviewed']} · {len(tier_entries)} entries.",
                    "",
                    "## Files",
                    "",
                    f"- [{tier}.md]({tier}.md): plain-text Markdown list for reading and browsing",
                    f"- [{tier}.json]({tier}.json): structured JSON data for scripts and agents",
                    "- [../inventory.md](../inventory.md): full stack inventory in Markdown",
                    "- [../canonical.md](../canonical.md): core tools and workflows",
                    "",
                ]
                outputs[folder / tier / "README.md"] = "\n".join(readme_lines)
    return outputs


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] not in ("--write", "--check"):
        raise SystemExit("Usage: python3 scripts/sync_tiers.py --write|--check [ROOT]")
    mode = args[0]
    root = Path(args[1]) if len(args) > 1 else Path.cwd()
    outputs = expected_outputs(root)

    if mode == "--write":
        for path, content in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        print(f"Wrote {len(outputs)} tier, category and markdown files.")
        return

    stale = []
    for path, content in outputs.items():
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            stale.append(str(path.relative_to(root)))
    if stale:
        raise SystemExit("Out-of-date tier/category/markdown files: " + ", ".join(stale))
    print(f"Verified {len(outputs)} tier, category and markdown files.")


if __name__ == "__main__":
    main()
