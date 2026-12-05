"""Inline sample.json into src.html -> piggy.html (opens straight from disk)."""
import json
src = open("web/src.html").read()
data = json.dumps(json.load(open("data/sample.json"))).replace("</", "<\\/")
open("web/index.html", "w").write(src.replace("__SAMPLE__", data))
print("built web/index.html")
