"""Build www/ (the app shipped to the stores and to the web preview).

Sources (all existing open projects, nothing redrawn by hand):
- radicals + French meanings : github.com/nicolas-jaussaud/chinese-radicals
- stroke data               : github.com/chanind/hanzi-writer-data (Arphic PL)
- stroke animation/quiz     : hanzi-writer (npm, MIT)
- audio                     : @hanzikite/pinyin-mp3 (npm, Unlicense)
- icons                     : lucide-static (npm, ISC)
- fonts                     : @fontsource/inter, Noto Serif SC (notofonts/noto-cjk, OFL), subset to the 214 radicals

usage: python3 build.py <chinese-radicals.json> <hanzi-writer-data/data> <NotoSerifSC-Medium.otf>
"""
import json, os, re, shutil, subprocess, sys, unicodedata

RAD, HWD, HAN_OTF = sys.argv[1:4]
OUT = "www"
AUDIO = "node_modules/@hanzikite/pinyin-mp3/mp3"
FIX = {"斗": "louche", "车": "charrette", "彐": "tête de cochon", "龠": "flûte",
       "辛": "piquant, amer", "无": "rien, sans", "豸": "chat, blaireau"}
TONES = {"̄": 1, "́": 2, "̌": 3, "̀": 4}


def audio_name(p):
    p = re.split(r"[,/ ]", p.strip().lower())[0]
    tone, base = 5, ""
    for ch in unicodedata.normalize("NFD", p):
        if ch in TONES:
            tone = TONES[ch]
        elif ch == "̈":
            base += "u"          # ü -> uu (naming used by the audio set)
        else:
            base += ch
    name = f"{base}{tone}"
    return name if os.path.exists(f"{AUDIO}/{name}.mp3") else None


def icon(m):
    svg = open(f"node_modules/lucide-static/icons/{m.group(1)}.svg").read()
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S).strip()
    svg = re.sub(r'class="[^"]*"', 'class="i" aria-hidden="true"', svg)
    return re.sub(r"\s+", " ", svg)


shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(f"{OUT}/audio"); os.makedirs(f"{OUT}/fonts")

rad = json.load(open(RAD))
items, strokes, missing_audio = [], {}, []
for i, (c, v) in enumerate(rad.items()):
    data = json.load(open(f"{HWD}/{c}.json"))
    strokes[c] = data
    a = audio_name(v["pinyin"])
    if a:
        shutil.copy(f"{AUDIO}/{a}.mp3", f"{OUT}/audio/{a}.mp3")
    else:
        missing_audio.append(c)
    items.append({"c": c, "p": v["pinyin"], "f": FIX.get(c, v["name"]["fr"]).strip(),
                  "n": len(data["strokes"]), "k": i + 1, "a": a})
items.sort(key=lambda x: (x["n"], x["k"]))   # simple -> difficile

for w in (400, 500, 600, 700):
    shutil.copy(f"node_modules/@fontsource/inter/files/inter-latin-{w}-normal.woff2", f"{OUT}/fonts/inter-{w}.woff2")
text = "".join(rad.keys()) + "字"
subprocess.run(["pyftsubset", HAN_OTF, f"--text={text}", "--flavor=woff2",
                f"--output-file={OUT}/fonts/han.woff2", "--layout-features=*"], check=True)

lib = open("node_modules/hanzi-writer/dist/hanzi-writer.min.js").read()
tpl = re.sub(r"\{\{i:([a-z0-9-]+)\}\}", icon, open("app.html").read())
out = (tpl.replace("/*LIB*/", lib)
          .replace("/*ITEMS*/", json.dumps(items, ensure_ascii=False))
          .replace("/*STROKES*/", json.dumps(strokes, ensure_ascii=False, separators=(",", ":"))))
open(f"{OUT}/index.html", "w").write(out)
print(len(items), "clés · audio manquant (voix de synthèse) :", "".join(missing_audio) or "aucun")
