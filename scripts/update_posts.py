"""Refresh the latest routerjockey.com posts block in README.md from the RSS feed."""
import re
from html import escape
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://routerjockey.com/index.xml"
COUNT = 5
START, END = "<!-- posts:start -->", "<!-- posts:end -->"

req = urllib.request.Request(FEED, headers={"User-Agent": "profile-readme-updater"})
with urllib.request.urlopen(req, timeout=30) as r:
    root = ET.fromstring(r.read())

lines = []
for item in root.iter("item"):
    title = (item.findtext("title") or "").strip()
    if len(title) > 62:
        title = title[:61].rsplit(" ", 1)[0].rstrip(",:;") + "\u2026"
    link = (item.findtext("guid") or item.findtext("link") or "").strip()
    date = parsedate_to_datetime(item.findtext("pubDate")).strftime("%b %d")
    if title and link.startswith("https://routerjockey.com/"):
        lines.append(f'*{date}: %BLOG-5-POST: <a href="{escape(link)}">{escape(title, quote=False)}</a>')
    if len(lines) == COUNT:
        break

if not lines:
    raise SystemExit("no posts parsed; leaving README untouched")

readme = open("README.md", encoding="utf-8").read()
block = f"{START}\n<pre>\n<b>tonhe# show logging</b>\n" + "\n".join(lines) + f"\n</pre>\n{END}"
new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
if new != readme:
    open("README.md", "w", encoding="utf-8").write(new)
    print("README updated")
else:
    print("no change")
