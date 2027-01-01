#!/usr/bin/env python3
"""Fetch a small personal-use RTS RSS digest. Titles, dates and links only."""
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

FEEDS = {
    "Actu": "https://www.rts.ch/info/?format=rss/news",
}
SPORT = re.compile(r"football|sport|match|équipe|tennis|hockey|ski|formule 1|f1|olymp", re.I)
ECONOMY = re.compile(r"économie|économique|bourse|marché|banque|entreprise|inflation|emploi|finance", re.I)

def text(node, path):
    item = node.find(path)
    return (item.text or "").strip() if item is not None else ""

def main():
    req = urllib.request.Request(FEEDS["Actu"], headers={"User-Agent": "EscalePersonalRSS/1.0"})
    with urllib.request.urlopen(req, timeout=20) as response:
        root = ET.fromstring(response.read())
    channel = root.find("channel")
    items = channel.findall("item") if channel is not None else []
    output = {"updated_at": datetime.now(timezone.utc).isoformat(), "source": "RTS", "terms": "Flux RTS indiqué pour usage privé", "categories": {"Actu": [], "Éco": [], "Sport": []}}
    for item in items:
        title, link = text(item, "title"), text(item, "link")
        if not title or not link.startswith("https://"):
            continue
        record = {"title": title, "url": link, "published": text(item, "pubDate"), "source": "RTS"}
        output["categories"]["Actu"].append(record)
        if SPORT.search(title):
            output["categories"]["Sport"].append(record)
        if ECONOMY.search(title):
            output["categories"]["Éco"].append(record)
    for key in output["categories"]:
        output["categories"][key] = output["categories"][key][:5]
    Path("data").mkdir(exist_ok=True)
    Path("data/news.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
