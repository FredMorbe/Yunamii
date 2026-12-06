#!/usr/bin/env python3
"""Builds site/sitemap.xml from the pages of site/.

A page is listed when it has a <link rel="canonical"> that points at its own address on https://yunamii.com
and no robots "noindex". Redirect pages (canonical points elsewhere, like /lingo/) and the 404 page are left out.
<lastmod> is the date of the last commit that touched the page (git), or today for a page with uncommitted changes.
Run it once more after committing: the dates are then the commit dates.

    python tools/build-sitemap.py            write site/sitemap.xml
    python tools/build-sitemap.py --check    only compare with the file on disk (exit 1 on a difference)
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ORIGIN = "https://yunamii.com"

CANONICAL = re.compile(r'<link\s+rel="canonical"\s+href="([^"]+)"', re.I)
NOINDEX = re.compile(r'<meta\s+name="robots"\s+content="[^"]*noindex', re.I)


def address(page: Path) -> str:
    rel = page.relative_to(SITE).as_posix()
    if rel == "index.html":
        return ORIGIN + "/"
    if rel.endswith("/index.html"):
        return ORIGIN + "/" + rel[: -len("index.html")]
    return ORIGIN + "/" + rel


def last_commit_date(page: Path) -> str:
    """Date of the last commit that touched the page; today for a page with uncommitted changes (it is about to go live)."""
    dirty = subprocess.run(
        ["git", "status", "--porcelain", "--", str(page)],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.strip()
    if dirty:
        return date.today().isoformat()
    return subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", str(page)],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.strip()


def entries():
    rows = []
    for page in sorted(SITE.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        if NOINDEX.search(text):
            continue
        m = CANONICAL.search(text)
        if not m:
            raise SystemExit(f"{page.relative_to(ROOT)}: no canonical link (add one, or mark the page noindex)")
        if m.group(1) != address(page):
            continue  # a redirect page: its canonical names the new address
        rows.append((m.group(1), last_commit_date(page)))
    # the main page first, then by address
    rows.sort(key=lambda r: (r[0] != ORIGIN + "/", r[0]))
    return rows


def build() -> str:
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, mod in entries():
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{mod}</lastmod></url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    target = SITE / "sitemap.xml"
    xml = build()
    if "--check" in sys.argv:
        current = target.read_text(encoding="utf-8").replace("\r\n", "\n") if target.exists() else ""
        if current != xml:
            print("site/sitemap.xml is out of date: run python tools/build-sitemap.py")
            sys.exit(1)
        print("site/sitemap.xml is up to date")
    else:
        target.write_text(xml, encoding="utf-8", newline="\n")
        print(f"wrote {target.relative_to(ROOT)} ({xml.count('<url>')} pages)")
