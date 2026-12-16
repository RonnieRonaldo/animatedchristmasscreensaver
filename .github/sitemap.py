from pathlib import Path
from subprocess import check_output
from xml.sax.saxutils import escape
import re

base = "https://animatedchristmasscreensaver.com/"
pages = ("animated-christmas-screensaver", "christmas-screensaver-for-tv", "christmas-window-screensaver")
lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for slug in pages:
    path = Path("public", slug + ".html")
    if not path.exists():
        continue
    html = path.read_text(encoding="utf-8")
    if re.search(r'<meta[^>]*noindex', html, re.I):
        continue
    url = base + slug
    if f'rel="canonical" href="{url}"' not in html:
        raise ValueError(f"Check canonical on {path}")
    date = check_output(["git", "log", "-1", "--format=%cs", "--", str(path)], text=True).strip()
    if not date:
        raise ValueError(path)
    lines.append(f"  <url><loc>{escape(url)}</loc><lastmod>{date}</lastmod></url>")
if len(lines) == 2:
    raise ValueError("No public pages found")
Path("public/sitemap.xml").write_text("\n".join(lines + ["</urlset>"]) + "\n", encoding="utf-8")
