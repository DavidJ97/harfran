"""Build www/ (the app shipped to the stores and to the web preview).

Sources (all existing open projects, nothing redrawn by hand):
- radicals + French meanings : github.com/nicolas-jaussaud/chinese-radicals
- stroke data               : github.com/chanind/hanzi-writer-data (Arphic PL)
- stroke animation/quiz     : hanzi-writer (npm, MIT)
- audio                     : @hanzikite/pinyin-mp3 (npm, Unlicense)
- icons                     : lucide-static (npm, ISC)
- fonts                     : @fontsource/inter, Noto Serif SC (notofonts/noto-cjk, OFL), subset to the 214 radicals

- ancient glyphs            : github.com/changweihua/hanzi-glyphs-svg (CC0 / oracle JGW CC BY 4.0)
- etymology (EN -> FR)      : github.com/skishore/makemeahanzi dictionary.txt, translated in packs/zh/zh/etymologie-fr.json
- speech -> pinyin          : pinyin-pro (npm, MIT)

usage: python3 build.py --pack zh   (chemins des sources : packs/<code>/pack.json > sources, dans le dossier sources/)
"""
import json, os, re, shutil, subprocess, sys, unicodedata

import argparse
ap = argparse.ArgumentParser()
ap.add_argument("--pack", required=True)
ap.add_argument("--sources", default="sources")
A = ap.parse_args()
PACK = json.load(open(f"packs/{A.pack}/pack.json", encoding="utf-8"))
SRC = {k: os.path.join(A.sources, v) for k, v in PACK["sources"].items()}
RAD, HWD, HAN_OTF, HG, MMAH = (SRC[k] for k in ("radicaux", "traces", "police", "glyphes", "etymologie"))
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


INITIALS = ["zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h", "j", "q", "x", "r", "z", "c", "s", "y", "w"]


def syllable(p):
    """'zhōng' -> ('zh', 'ong', 1). ü -> v."""
    p = re.split(r"[,/ ]", p.strip().lower())[0]
    tone, base = 5, ""
    for ch in unicodedata.normalize("NFD", p):
        if ch in TONES:
            tone = TONES[ch]
        elif ch == "\u0308":
            base = base[:-1] + "v"
        else:
            base += ch
    ini = next((i for i in INITIALS if base.startswith(i)), "")
    return ini, base[len(ini):], tone


def clean_svg(path):
    svg = open(path, encoding="utf-8").read()
    svg = re.sub(r"<\?xml.*?\?>|<!--.*?-->|<!DOCTYPE.*?>", "", svg, flags=re.S)
    svg = re.sub(r'\s(width|height|enable-background|style|class|id)="[^"]*"', "", svg)
    svg = re.sub(r'fill="(?!none)[^"]*"', 'fill="currentColor"', svg)
    svg = re.sub(r'stroke="(?!none)[^"]*"', 'stroke="currentColor"', svg)
    svg = svg.replace("<svg ", '<svg fill="currentColor" ', 1)
    return re.sub(r"\s+", " ", svg).strip()


def icon(m):
    svg = open(f"node_modules/lucide-static/icons/{m.group(1)}.svg").read()
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S).strip()
    svg = re.sub(r'class="[^"]*"', 'class="i" aria-hidden="true"', svg)
    return re.sub(r"\s+", " ", svg)


for d in ("audio", "fonts"):
    shutil.rmtree(f"{OUT}/{d}", ignore_errors=True)
    os.makedirs(f"{OUT}/{d}")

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
    items.append({"c": c, "p": v["pinyin"], "f": FIX.get(c, v["name"]["fr"]).strip(), "fe": v["name"]["en"].strip(),
                  "n": len(data["strokes"]), "k": i + 1, "a": a})
# étymologie + formes anciennes
ETY_FR = json.load(open("packs/zh/zh/etymologie-fr.json"))
PICK = json.load(open("packs/zh/zh/glyphes-choisis.json"))
mm = {}
for line in open(MMAH, encoding="utf-8"):
    d = json.loads(line); mm[d["character"]] = d
glyphs = {}
for it in items:
    c = it["c"]; t = PICK["trad"].get(c, c)
    e = (mm.get(c) or mm.get(t) or {}).get("etymology") or {}
    if c in ETY_FR:
        it["e"] = ETY_FR[c]; it["et"] = e.get("type", "")
    if e.get("hint"):
        it["ee"] = e["hint"].replace("\u00a0", " ")
    it["ini"], it["fin"], it["tone"] = syllable(it["p"])
    g = {}
    for script, r in PICK["map"][c].items():
        f = r["file"]
        path = f"{HG}/glyphs/oracle/outline/{f}" if script == "oracle" and os.path.exists(f"{HG}/glyphs/oracle/outline/{f}") else f"{HG}/glyphs/{script}/{f}"
        if os.path.exists(path):
            g[script] = {"svg": clean_svg(path), "src": r["src"]}
    if g:
        glyphs[c] = g
        it["g"] = 1
json.dump(glyphs, open(f"{OUT}/glyphs.json", "w"), ensure_ascii=False, separators=(",", ":"))
shutil.copy(f"{HG}/THIRD_PARTY_NOTICES.md", f"{OUT}/glyphs-NOTICES.md") if os.path.exists(f"{HG}/THIRD_PARTY_NOTICES.md") else None

items.sort(key=lambda x: (x["n"], x["k"]))   # simple -> difficile

for w in (400, 500, 600, 700):
    shutil.copy(f"node_modules/@fontsource/inter/files/inter-latin-{w}-normal.woff2", f"{OUT}/fonts/inter-{w}.woff2")
text = "".join(rad.keys()) + "字"
subprocess.run(["pyftsubset", HAN_OTF, f"--text={text}", "--flavor=woff2",
                f"--output-file={OUT}/fonts/han.woff2", "--layout-features=*"], check=True)

os.makedirs(f"{OUT}/lib", exist_ok=True)
shutil.rmtree(f"{OUT}/lib/ionic", ignore_errors=True)  # Ionic (MIT) : composants d'interface natifs
import subprocess
subprocess.run(["npx", "esbuild", "tools/ionic-entry.js", "--bundle", "--minify", "--format=iife", f"--outfile={OUT}/lib/ionic/ionic.js", "--log-level=error"], check=True)  # seulement les composants utilisés, en un fichier
os.makedirs(f"{OUT}/lib/ionic/css/palettes", exist_ok=True)
shutil.copy("node_modules/@ionic/core/css/ionic.bundle.css", f"{OUT}/lib/ionic/css/ionic.bundle.css")
shutil.copy("node_modules/@ionic/core/css/palettes/dark.class.css", f"{OUT}/lib/ionic/css/palettes/dark.class.css")
shutil.copy("node_modules/chart.js/dist/chart.umd.js", f"{OUT}/lib/chart.umd.js")
shutil.copy("node_modules/@supabase/supabase-js/dist/umd/supabase.js", f"{OUT}/lib/supabase.js")
if not os.path.exists(f"{OUT}/config.js"):
    open(f"{OUT}/config.js", "w").write('/* Remplis ces deux valeurs avec celles de ton projet Supabase (Project Settings > API) pour activer les comptes en ligne. */\nwindow.PANDAO_CFG = { supabaseUrl: "", supabaseKey: "" };\n')
# index.html ne contient que le moteur : les données du pack et les traductions sont dans des fichiers à part
open(f"{OUT}/lib/pack-lib.js", "w").write("\n".join(open(f).read() for f in PACK.get("lib", [])))
open(f"{OUT}/pack.js", "w").write("const ITEMS=" + json.dumps(items, ensure_ascii=False) + ";\nconst STROKES="
                                  + json.dumps(strokes, ensure_ascii=False, separators=(",", ":")) + ";\n")
I18N = json.load(open("i18n/en.json", encoding="utf-8"))
open(f"{OUT}/i18n.js", "w").write("const EN=" + json.dumps(I18N["exact"], ensure_ascii=False) + ";\nconst ENR="
                                  + json.dumps(I18N["regex"], ensure_ascii=False) + ".map(([a,b])=>[new RegExp('^'+a+'$'),b]);\n")
out = re.sub(r"\{\{i:([a-z0-9-]+)\}\}", icon, open("app.html").read())
open(f"{OUT}/index.html", "w").write(out)
print(len(glyphs), "clés avec formes anciennes ·", sum(1 for i in items if i.get("e")), "étymologies ·", round(os.path.getsize(f"{OUT}/glyphs.json")/1024), "Ko de glyphes")
print(len(items), "clés · audio manquant (voix de synthèse) :", "".join(missing_audio) or "aucun")
