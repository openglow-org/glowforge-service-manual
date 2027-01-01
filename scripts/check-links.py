#!/usr/bin/env python3
# Copyright 2026 514 LLC d/b/a OpenGlow
# Written by Scott Wiederhold
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Link check of the built site.

`zensical build` checks the links between Markdown files. This script reads
the finished pages in site/ and checks what the build does not see:

- the short links for test points, voltage lines, schematic sheets and parts
  ([A2], [M18], [sheet 7], [Q10][A-Q10]), which includes/links.md turns into addresses;
- every other link inside the site, with the place on the page it points to;
- pictures and files that a page uses.

Run `zensical build` first. Prints one line per finding and exits 1 if there
were any.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SHORT = re.compile(r"\[(?:[ABM]\d{1,2}|SV\d|HC\d|DC\d|[Rr]ibbon \d+|sheet (?:\d+|1[A-G])|[ABSHDGF]-[A-Z][A-Z\d_]*\d)\]")


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.twice: set[str] = set()
        self.links: list[str] = []
        self.left: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("code", "pre", "script", "style"):
            self.skip += 1
        if a.get("id"):
            if a["id"] in self.ids:
                self.twice.add(a["id"])
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])

    def handle_endtag(self, tag):
        if tag in ("code", "pre", "script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.left += SHORT.findall(data)


def main() -> int:
    if not SITE.is_dir():
        print("no site/ folder: run `zensical build` first")
        return 1
    pages: dict[str, Page] = {}
    for f in sorted(SITE.rglob("*.html")):
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        pages["/" + f.relative_to(SITE).as_posix()] = p

    out: list[str] = []
    count = 0
    for name, p in pages.items():
        if name == "/404.html":
            continue
        base = "http://site" + re.sub(r"index\.html$", "", name)
        out += [f"{name}: no address for {t} in includes/links.md" for t in sorted(set(p.left))]
        out += [f"{name}: the id '{i}' is used twice" for i in sorted(p.twice) if not i.startswith("__")]
        for link in p.links:
            u = urlsplit(urljoin(base, link))
            if u.netloc != "site":
                continue
            count += 1
            path = unquote(u.path)
            target = path + "index.html" if path.endswith("/") else path
            if not (SITE / target.lstrip("/")).is_file():
                out.append(f"{name}: {link}: no such page or file")
            elif u.fragment and target in pages:
                frag = unquote(u.fragment)
                if frag not in pages[target].ids and not frag.startswith("__"):
                    out.append(f"{name}: {link}: no such place on the page")
    for line in sorted(set(out)):
        print(line)
    if out:
        print(f"{len(set(out))} finding(s)")
        return 1
    print(f"links: {count} checked in {len(pages)} pages, all good")
    return 0


if __name__ == "__main__":
    sys.exit(main())
