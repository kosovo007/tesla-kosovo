from html.parser import HTMLParser
from pathlib import Path
import re

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.inline_scripts = []
        self.current_script = None
        self.script_has_src = False
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "script":
            self.script_has_src = "src" in attrs
            self.current_script = "" if not self.script_has_src else None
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
assert len(parser.inline_scripts) >= 1, "No inline application script found"
assert "TESLA KOSOVO" not in html.upper(), "Old project name remains in index.html"
assert '<title>Escale — Portail pour navigateur embarqué</title>' in html
for required in ('data-cat="home"', 'data-cat="audio"', 'data-cat="media"', 'data-cat="tools"', 'data-cat="finance"', 'id="driveModeBtn"', 'id="audioDock"', 'id="matchPanel"'):
    assert required in html, f"Missing required element: {required}"
Path("/tmp/escale-app.js").write_text(parser.inline_scripts[-1], encoding="utf-8")
print(f"HTML checks passed; {len(parser.ids)} ids; inline application script extracted.")
