# SPDX-FileCopyrightText: Auny LLC and contributors
# SPDX-License-Identifier: MIT
"""Check GitHub's current PR metadata and the first-line v1 certification."""

import json
import os
import subprocess
import sys


# @aunysillyme on GitHub. Other organization members are separate accounts.
STACK_OWNER_ID = 126729345
STATEMENT = "I certify under Stack Contributor Certification v1 that I may submit this contribution under the applicable repository licenses."
QUERY = """
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      author { __typename ... on User { databaseId } }
      editor { __typename ... on User { databaseId } }
      lastEditedAt
      headRefOid
      body
    }
  }
}
"""


def check(pr, author_id, head):
    if not head or pr["headRefOid"] != head:
        raise ValueError("The pull request changed. Run the check for the current head.")
    author = {"__typename": "User", "databaseId": int(author_id)}
    if pr["author"] != author:
        raise ValueError("The certification requires the submitting GitHub user account.")
    exempt = (os.environ.get("GITHUB_REPOSITORY", "").lower() == "aunysillyme-dev/stack"
              and author["databaseId"] == STACK_OWNER_ID)
    editor = pr["editor"]
    if editor != author and (editor is not None or pr["lastEditedAt"] is not None):
        if exempt:
            raise ValueError("The owner must personally review and update the edited description.")
        raise ValueError("The submitter must personally review the description, then clear and recheck the first-line box if accurate.")
    if exempt:
        print("Stack owner verified. No certification checkbox is required.")
        return
    lines = pr["body"].split("\n", 1)
    if lines[0].removesuffix("\r") not in (
        "- [x] " + STATEMENT, "- [X] " + STATEMENT
    ):
        raise ValueError("Read the Stack v1 certification and check the first line if accurate.")


def main():
    owner, name = os.environ["GITHUB_REPOSITORY"].split("/")
    response = subprocess.check_output(
        ["gh", "api", "graphql", "--hostname", "github.com", "-f", "query=" + QUERY,
         "-f", "owner=" + owner, "-f", "name=" + name, "-F", "number=" + os.environ["PR_NUMBER"]]
    )
    result = json.loads(response)
    if not isinstance(result, dict) or result.get("errors"):
        raise ValueError("GitHub did not return complete certification metadata.")
    check(result["data"]["repository"]["pullRequest"], os.environ["PR_AUTHOR_ID"],
          os.environ["PR_HEAD_SHA"])


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Certification check failed: {error}")
    print("PR account and certification checks passed. Maintainer rights review is required.")
