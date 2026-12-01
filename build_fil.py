"""Fil du temps : data/fil-du-temps.json -> www/fil.json
- découpe les textes chinois en mots (mots du HSK, sinon caractère par caractère) avec pinyin-pro
- ajoute à chaque caractère témoin ses formes anciennes (os, bronze, sceau, lishu, cursive) tirées de hanzi-glyphs-svg
usage: python3 build_fil.py <hanzi-glyphs-svg>"""
import json, subprocess, sys, re, os


def clean_svg(path):  # même nettoyage que build.py
    svg = open(path, encoding="utf-8").read()
    svg = re.sub(r"<\?xml.*?\?>|<!--.*?-->|<!DOCTYPE.*?>", "", svg, flags=re.S)
    svg = re.sub(r'\s(width|height|enable-background|style|class|id)="[^"]*"', "", svg)
    svg = re.sub(r'fill="(?!none)[^"]*"', 'fill="currentColor"', svg)
    svg = re.sub(r'stroke="(?!none)[^"]*"', 'stroke="currentColor"', svg)
    svg = svg.replace("<svg ", '<svg fill="currentColor" ', 1)
    return re.sub(r"\s+", " ", svg).strip()

HG = sys.argv[1]
CH = json.load(open("data/fil-du-temps.json", encoding="utf-8"))
WORDS, BYPY = {}, {}
for x in json.load(open("www/hsk-words.json", encoding="utf-8")):
    WORDS.setdefault(x["w"], x); BYPY[(x["w"], x["p"].replace(" ", ""))] = x
HZ = re.compile(r"[㐀-鿿]")


def pinyin(texts):
    r = subprocess.run(["node", "tools/pinyin.js"], input=json.dumps(texts), capture_output=True, text=True, check=True)
    return [x["mark"] for x in json.loads(r.stdout)]


def tokens(zh, marks):
    assert len(marks) == len(zh), (zh, marks)  # pinyin-pro rend un élément par caractère, ponctuation comprise
    out, i = [], 0
    while i < len(zh):
        c = zh[i]
        if not HZ.match(c):
            out.append([c, "", "", ""]); i += 1; continue
        w = next((zh[i:i + n] for n in (4, 3, 2, 1) if zh[i:i + n] in WORDS and all(HZ.match(x) for x in zh[i:i + n])), c)
        py = " ".join(marks[i:i + len(w)])
        d = BYPY.get((w, py.replace(" ", ""))) or WORDS.get(w, {})
        out.append([w, py, d.get("fr", ""), d.get("en", "")])
        i += len(w)
    return out


# formes anciennes : premier fichier de chaque écriture pour le caractère (ou sa forme traditionnelle)
PROV = {}
for script in ("oracle", "bronze", "seal", "clerical", "caoshu"):
    for line in open(f"{HG}/glyphs/provenance/{script}.jsonl", encoding="utf-8"):
        d = json.loads(line)
        PROV.setdefault((script, d["modern_char"]), []).append(d)


def forms(c, t, cursive):
    g = {}
    for script in ("oracle", "bronze", "seal", "clerical") + (("caoshu",) if cursive else ()):
        rows = PROV.get((script, t)) or PROV.get((script, c)) or []
        rows = sorted(rows, key=lambda d: d.get("layer") != "outline")
        for d in rows:
            p = f"{HG}/{d['path']}"
            if script == "oracle" and os.path.exists(f"{HG}/glyphs/oracle/outline/{os.path.basename(p)}"):
                p = f"{HG}/glyphs/oracle/outline/{os.path.basename(p)}"
            if os.path.exists(p):
                g[script] = clean_svg(p); break
    return g


texts = ["".join(ch["zh"]) for ch in CH]
for ch, zh, marks in zip(CH, texts, pinyin(texts)):
    ch["s"] = {"id": "fil-" + ch["id"], "zh": zh, "py": " ".join(m for m, c in zip(marks, zh) if HZ.match(c)), "tk": tokens(zh, marks),
               "fr": " ".join(ch["tr"]["fr"]), "en": " ".join(ch["tr"]["en"])}
    del ch["zh"], ch["tr"]
    for w in ch["wit"]:
        w["g"] = forms(w["c"], w.get("t", w["c"]), ch.get("cursive"))
        w["py"] = pinyin([w["c"]])[0][0]

json.dump(CH, open("www/fil.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(CH), "chapitres ·", sum(len(w["g"]) for ch in CH for w in ch["wit"]), "formes anciennes ·", round(os.path.getsize("www/fil.json") / 1024), "Ko")
