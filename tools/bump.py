#!/usr/bin/env python3
"""count.txt += 1, then regenerate the badge line at the top of README.md."""

import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
COUNT = ROOT / "count.txt"
README = ROOT / "README.md"

LABEL = "被 push 了"
COLOR = "ff69b4"
START = "<!-- likes:badge -->"
END = "<!-- /likes:badge -->"


def badge(n: int) -> str:
    message = f"{n} 次"
    url = (
        "https://img.shields.io/badge/"
        f"{quote(LABEL, safe='')}-{quote(message, safe='')}-{COLOR}"
    )
    repo = os.environ.get("GITHUB_REPOSITORY", "Xendr1a/readme-like-counter")
    return f"[![{LABEL} {message}]({url})](https://github.com/{repo})"


def main() -> None:
    n = int(COUNT.read_text().strip() or 0) + 1
    COUNT.write_text(f"{n}\n")

    text = README.read_text()
    if START not in text or END not in text:
        sys.exit(f"README.md is missing {START} / {END} markers")

    block = f"{START}\n{badge(n)}\n{END}"
    pattern = re.escape(START) + r".*?" + re.escape(END)
    README.write_text(re.sub(pattern, lambda _: block, text, count=1, flags=re.S))
    print(f"count -> {n}")


if __name__ == "__main__":
    main()
