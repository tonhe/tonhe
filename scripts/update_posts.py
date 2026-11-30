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
    if len(title) > 60:
        title = title[:57].rsplit(" ", 1)[0].rstrip(",:;") + "..."
    link = (item.findtext("guid") or item.findtext("link") or "").strip()
    d = parsedate_to_datetime(item.findtext("pubDate"))
    date = f"{d:%b} {d.day:>2} {d:%H:%M:%S}.000"
    if title and link.startswith("https://routerjockey.com/"):
        lines.append(f'*{date}: %BLOG-5-POST: <a href="{escape(link)}">{escape(title, quote=False)}</a>')
    if len(lines) == COUNT:
        break

if not lines:
    raise SystemExit("no posts parsed; leaving README untouched")

from datetime import date as _d
date_now = _d.today()
readme = open("README.md", encoding="utf-8").read()
block = f"{START}\n<pre>\n<b>tonhe#show logging</b>\nLog Buffer (8192 bytes):\n\n" + "\n".join(lines) + f"\n</pre>\n{END}"
new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
new = re.sub(r"tonhe uptime is \d+ years", f"tonhe uptime is {date_now.year - 1999} years", new)
if new != readme:
    open("README.md", "w", encoding="utf-8").write(new)
    print("README updated")
else:
    print("no change")
