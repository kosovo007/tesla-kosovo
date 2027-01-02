from html.parser import HTMLParser
from pathlib import Path
import re

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.inline_scripts = []
        self.current_script = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "script":
            self.current_script = "" if "src" not in attrs else None
    def handle_data(self, data):
        if self.current_script is not None:
            self.current_script += data
    def handle_endtag(self, tag):
        if tag == "script" and self.current_script is not None:
            self.inline_scripts.append(self.current_script)
            self.current_script = None

html = Path("index.html").read_text(encoding="utf-8")
parser = SiteParser()
parser.feed(html)
duplicates = sorted({item for item in parser.ids if parser.ids.count(item) > 1})
assert not duplicates, f"Duplicate HTML ids: {duplicates}"
assert parser.inline_scripts, "No inline application script found"
assert "TESLA KOSOVO" not in html.upper(), "Old project name remains in index.html"
assert '<title>Escale — Portail pour navigateur embarqué</title>' in html

for required in (
    'data-cat="home"', 'data-cat="audio"', 'data-cat="media"', 'data-cat="games"',
    'data-cat="tools"', 'data-cat="finance"', 'id="driveModeBtn"',
    'id="audioDock"', 'id="matchPanel"', 'id="fullscreenBtn"',
    'id="resumeBtn"', 'id="newsPanel"',
):
    assert required in html, f"Missing required element: {required}"

for url in (
    "https://www.rts.ch/info/",
    "https://www.rts.ch/sport/",
    "https://www.rts.ch/info/economie/",
):
    assert url in html, f"Missing direct editorial link: {url}"

assert "./data/news.json" not in html, "RTS RSS digest must not be fetched or republished"
assert "fetch_news.py" not in html, "Private-use RSS collector must not be referenced"
assert "requestFullscreen()" in html, "Fullscreen action is missing"
assert 'localStorage.setItem("escale_resume"' in html, "Resume persistence is missing"
assert 'if(driveMode)' in html, "Fullscreen must be blocked in Drive mode"
assert "Calendrier momentanément indisponible" in html, "Match API failure message is missing"
assert 'pause:"games"' in html, "Legacy pause-category browser games must appear in the Games tab"
assert 'const now=new Date();' in html and 'now.getFullYear()' in html, "Match calendar must use the browser's local date, not UTC"
assert 'new Date().toISOString().slice(0,10)' not in html, "UTC date conversion can shift match day near midnight"
assert 'if(!list.length){grid.innerHTML=' in html, "Empty searches must replace stale shortcut cards"
assert 'class="match-filter-controls"' in html, "Match filter controls must use responsive layout"
assert 'id="matchStatus" aria-live="polite"' in html, "Match updates must be announced accessibly"

Path("/tmp/escale-app.js").write_text(parser.inline_scripts[-1], encoding="utf-8")
print(f"HTML and feature checks passed; {len(parser.ids)} ids; inline application script extracted.")
