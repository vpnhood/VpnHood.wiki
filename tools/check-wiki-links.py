#!/usr/bin/env python3
"""Validate internal GitHub-wiki links in this flat .md wiki repo.

Checks extensionless wiki slug links (e.g. [text](Some-Page)) and local
asset/image paths against the files that actually exist. External http(s)
links are skipped on purpose -- use a dedicated URL checker (e.g. lychee)
for those.

Usage:
    python tools/check-wiki-links.py [WIKI_ROOT]

WIKI_ROOT defaults to the repository root (parent of this script's folder).
Exits 0 when all internal links resolve, 1 when any issue is found.
"""
import os, re, sys, glob, urllib.parse

# Default root = repo root (one level up from tools/), so it works from anywhere.
default_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
root = sys.argv[1] if len(sys.argv) > 1 else default_root
md_files = [f for f in glob.glob(os.path.join(root, "*.md"))]

# Map of existing page slugs (filename without .md). GitHub wiki treats space==hyphen.
def norm(slug):
    return urllib.parse.unquote(slug).replace(" ", "-")

pages = {}          # exact slug -> filename
pages_ci = {}       # lowercased slug -> filename
for f in md_files:
    slug = os.path.splitext(os.path.basename(f))[0]
    pages[norm(slug)] = os.path.basename(f)
    pages_ci[norm(slug).lower()] = os.path.basename(f)

# Existing asset files (images/ etc.) relative to root
assets = set()
for dirpath, _, files in os.walk(root):
    if os.sep + ".git" in dirpath:
        continue
    for fn in files:
        rel = os.path.relpath(os.path.join(dirpath, fn), root).replace("\\", "/")
        assets.add(rel)

# Match (...) link targets, allowing one level of balanced parens inside
# (GitHub wiki slugs like "Page-(SOCKS-HTTP-Bridge)" contain parens).
link_re = re.compile(r'(!?)\[[^\]]*\]\(((?:[^()]|\([^()]*\))*)\)')
issues = []

for f in sorted(md_files):
    with open(f, encoding="utf-8") as fh:
        for ln, line in enumerate(fh, 1):
            for is_img, target in link_re.findall(line):
                t = target.strip().split(" ")[0]          # drop optional "title"
                t = t.split("#")[0]                        # drop anchor
                if not t:
                    continue
                low = t.lower()
                if low.startswith(("http://", "https://", "mailto:", "tel:", "ftp:")):
                    continue                               # external -> use lychee
                rel = norm(t)
                if is_img or "/" in t or t.endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf")):
                    # asset / path reference
                    if rel not in assets and rel.lstrip("./") not in assets:
                        issues.append((os.path.basename(f), ln, t, "missing asset/path"))
                    continue
                # internal wiki slug
                if rel in pages:
                    continue
                if rel.lower() in pages_ci:
                    issues.append((os.path.basename(f), ln, t,
                                   f"case mismatch -> {pages_ci[rel.lower()][:-3]}"))
                else:
                    issues.append((os.path.basename(f), ln, t, "no matching page"))

if not issues:
    print("OK: no broken internal links found.")
    sys.exit(0)

print(f"Found {len(issues)} internal link issue(s):\n")
for fn, ln, t, why in issues:
    print(f"  {fn}:{ln}  [{t}]  -> {why}")
sys.exit(1)
