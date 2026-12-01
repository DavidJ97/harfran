"""Assemble a single self-contained index.html from:
- radicals list + FR meanings: github.com/nicolas-jaussaud/chinese-radicals
- stroke data: github.com/chanind/hanzi-writer-data
- animation/tracing: hanzi-writer (npm)
"""
import json, sys

RAD, HWD = sys.argv[1], sys.argv[2]
rad = json.load(open(RAD))
FIX = {"斗": "louche", "车": "charrette", "彐": "tête de cochon", "龠": "flûte",
       "辛": "piquant, amer", "无": "rien, sans", "豸": "chat, blaireau"}

items = []
strokes = {}
for i, (c, v) in enumerate(rad.items()):
    data = json.load(open(f"{HWD}/{c}.json"))
    strokes[c] = data
    items.append({"c": c, "p": v["pinyin"], "f": FIX.get(c, v["name"]["fr"]).strip(),
                  "e": v["name"]["en"], "n": len(data["strokes"]), "k": i + 1})
# simple -> hard: stroke count, then Kangxi order
items.sort(key=lambda x: (x["n"], x["k"]))

lib = open("node_modules/hanzi-writer/dist/hanzi-writer.min.js").read()
tpl = open("app.html").read()
out = (tpl.replace("/*LIB*/", lib)
          .replace("/*ITEMS*/", json.dumps(items, ensure_ascii=False))
          .replace("/*STROKES*/", json.dumps(strokes, ensure_ascii=False, separators=(",", ":"))))
open("index.html", "w").write(out)
print(len(items), "radicaux,", round(len(out) / 1024), "Ko")
