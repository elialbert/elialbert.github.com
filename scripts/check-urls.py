#!/usr/bin/env python3
"""Check that every URL in a list (one per line) resolves in public/.
Resolves directly (path or path/index.html) or via _redirects. Usage: check-urls.py urls.txt"""
import sys, pathlib
from urllib.parse import urlparse, unquote
pub = pathlib.Path("public")
urls = [l.strip() for l in open(sys.argv[1]) if l.strip()]
extra = ["/feed.xml", "/robots.txt", "/favicon.ico", "/assets/images/favicon.ico", "/admin/", "/admin/config.yml", "/sitemap.xml"]
redirects = {}
rf = pub / "_redirects"
if rf.exists():
    for l in rf.read_text().splitlines():
        p = l.split()
        if len(p) >= 2 and not l.startswith("#"):
            redirects[p[0]] = p[1]
def resolve(path):
    path = unquote(path)
    rel = path.lstrip("/")
    for c in (pub / rel, pub / rel / "index.html"):
        if c.is_file():
            return "direct"
    for k in (path, path.rstrip("/") + "/"):
        if k in redirects:
            return "redirect->" + redirects[k]
    return None
bad = []
for u in [urlparse(x).path or "/" for x in urls] + extra:
    r = resolve(u)
    if r is None: bad.append(u)
    print(("OK  " if r else "MISS"), u, r or "")
print(f"\n{len(urls)+len(extra)} checked, {len(bad)} unresolved")
for b in bad: print("UNRESOLVED", b)
sys.exit(1 if bad else 0)
