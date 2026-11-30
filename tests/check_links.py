"""Check that the web links in the pages under content/ still work.

Run from the repository root:  python tests/check_links.py
A link counts as reachable when the server answers with anything below 400,
or with 401, 403 or 429, which mean the page exists but limits access.
"""

import re
import sys
from pathlib import Path

import requests

MARKDOWN_LINK = re.compile(r"\]\((https?://[^)\s]+)\)")
HTML_LINK = re.compile(r'href="(https?://[^"\s]+)"')


def links_in(path):
    in_code_block = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        line = re.sub(r"`[^`]*`", "", line)
        for pattern in (MARKDOWN_LINK, HTML_LINK):
            for match in pattern.finditer(line):
                yield match.group(1)


def reachable(url):
    try:
        response = requests.get(
            url,
            timeout=20,
            stream=True,
            allow_redirects=True,
            headers={"User-Agent": "cvat-api-cookbook-link-check"},
        )
    except requests.RequestException as error:
        return False, str(error)[:120]
    ok = response.status_code < 400 or response.status_code in (401, 403, 429)
    return ok, response.status_code


if __name__ == "__main__":
    failures = []
    seen = set()
    for page in sorted(Path("content").rglob("*.md")):
        for url in links_in(page):
            if url in seen:
                continue
            seen.add(url)
            ok, detail = reachable(url)
            print("PASS" if ok else "FAIL", url, "" if ok else detail)
            if not ok:
                failures.append(url)
    print("\nChecked %d link(s)" % len(seen))
    if failures:
        sys.exit(1)
