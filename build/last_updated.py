#!/usr/bin/env python3
"""Stamp the footer's Last updated line in index.html and filings.html.

    python3 build/last_updated.py

Replaces the <p class="updated">...</p> line (or an empty
<!--last-updated--> marker inside it) with the current date, time and
zone, as a <time datetime> the page never computes itself. Run this right
before copying the pages to the published repos, so the stamp matches
what is actually being published.
"""

import datetime
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "filings.html"]
LINE = re.compile(
    r'<p class="updated">.*?</p>', re.S)


def stamp():
    now = datetime.datetime.now().astimezone()
    iso = now.strftime("%Y-%m-%dT%H:%M%z")
    iso = iso[:-2] + ":" + iso[-2:]
    human = now.strftime("%B %-d, %Y, %-I:%M %p %Z")
    return f'<p class="updated">Last updated <time datetime="{iso}">{human}</time></p>'


def main():
    new_line = stamp()
    for name in PAGES:
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        new_text, n = LINE.subn(new_line, text)
        if n != 1:
            raise SystemExit(f"{name}: expected exactly one "
                             f'<p class="updated">...</p>, found {n}')
        path.write_text(new_text, encoding="utf-8")
        print(f"{name}: {new_line}")


if __name__ == "__main__":
    main()
