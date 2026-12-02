"""Give every word an image: Fluent Emoji (MIT) and Lucide (ISC) SVGs, combined when needed.

Order: 1) hand-made map (packs/zh/zh/icones-mots.json) for grammar/abstract words,
2) direct match of the English meaning with an emoji name / keyword (or a Lucide icon),
3) for compound words, the images of each character side by side (火车 = fire + car).
Output: www/pics/pNN.json packs (svg strings) + an "i" field on each word of www/hsk-words.json.

usage: python3 build_pics.py <fluentui-emoji/assets>
"""
import json, os, re, subprocess, sys, glob

FL = sys.argv[1]
LU = "node_modules/lucide-static/icons"
OUT = "www/pics"
STOP = {"to", "be", "a", "an", "the", "of", "one", "sb", "sth", "used", "for", "in", "on", "and", "or", "with", "up", "out", "do", "have", "get", "go", "make", "it"}

fluent = {}   # name(lower) -> svg path
fkey = {}     # keyword -> [names]
for d in os.listdir(FL):
    meta = f"{FL}/{d}/metadata.json"
    if not os.path.exists(meta):
        continue
    m = json.load(open(meta))
    svg = (glob.glob(f"{FL}/{d}/Color/*.svg") or glob.glob(f"{FL}/{d}/Default/Color/*.svg") or [None])[0]
    if not svg or m.get("group") in ("Flags", "Symbols") and "flag" in d.lower():
        continue
    name = d.lower()
    fluent[name] = svg
    for k in [m.get("cldr", "")] + m.get("keywords", []):
        fkey.setdefault(k.lower(), []).append(name)
ltags = json.load(open("node_modules/lucide-static/tags.json"))
lkey = {}
for n, tags in ltags.items():
    for t in [n.replace("-", " ")] + tags:
        lkey.setdefault(t.lower(), []).append(n)

MAN = {k: v for k, v in json.load(open("packs/zh/zh/icones-mots.json", encoding="utf-8")).items() if not k.startswith("_")}


def terms(en):
    out = []
    for part in re.split(r"[;,/]", en or ""):
        p = re.sub(r"\([^)]*\)", "", part).strip().lower()
        p = re.sub(r"^(to|a|an|the)\s+", "", p)
        if p and len(p) >= 3 and p not in STOP:
            out.append(p)
    return out[:4]


def best_fluent(t, strict=False):
    if t in fluent:
        return t, 2
    ends = [n for n in fluent if n.endswith(" " + t)]
    if ends:
        return sorted(ends, key=len)[0], 2
    if not strict and t in fkey and len(fkey[t]) <= 6:
        return sorted(fkey[t], key=len)[0], 1
    return None, 0


def direct(en, strict=False):
    for t in terms(en):
        b, conf = best_fluent(t, strict)
        if b:
            return ["f:" + b], conf
    for t in terms(en):
        if t.replace(" ", "-") in ltags:
            return ["l:" + t.replace(" ", "-")], 2
    return None, 0


words = json.load(open("www/hsk-words.json", encoding="utf-8"))
gifts = json.load(open("packs/zh/zh/mots-cadeaux.json", encoding="utf-8"))
by = {w["w"]: w for w in words}
icons, conf = {}, {}
def man(w):
    return [x.lower() if x.startswith("f:") else x for x in MAN[w]]
for w in words:
    if w["w"] in MAN:
        icons[w["w"]], conf[w["w"]] = man(w["w"]), 3
    else:
        icons[w["w"]], conf[w["w"]] = direct(w.get("en", ""))
extra = {g["w"]: g["en"] for g in gifts["emprunts"] + gifts["images"]}
for w, en in extra.items():
    if w not in icons or not icons[w]:
        icons[w], conf[w] = (man(w), 3) if w in MAN else direct(en)
for w in MAN:
    if w not in icons:
        icons[w], conf[w] = man(w), 3
# compounds: one image per character
for w in list(icons):
    if not icons[w] and len(w) > 1:
        parts = [icons[c] if conf.get(c, 0) >= 2 else None for c in w]
        if all(parts):
            icons[w] = [p[0] for p in parts][:3]
# chars of compounds that are not themselves words
for w, ic in list(icons.items()):
    pass

used = sorted({i for v in icons.values() if v for i in v})
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(f"{OUT}/*.json"):
    os.remove(f)


def svg_of(ref):
    kind, name = ref.split(":", 1)
    if kind == "f":
        if name not in fluent:
            return None
        s = open(fluent[name]).read()
    else:
        p = f"{LU}/{name}.svg"
        if not os.path.exists(p):
            return None
        s = open(p).read()
        s = re.sub(r'class="[^"]*"', 'class="lu"', s)
        s = re.sub(r"\s(width|height)=\"\d+\"", "", s)
    s = re.sub(r"<!--.*?-->|<\?xml.*?\?>", "", s, flags=re.S)
    return re.sub(r">\s+<", "><", s).strip()


svgs = {}
for r in used:
    s = svg_of(r)
    if s:
        svgs[r] = s
# minify Fluent svgs with svgo (installed from npm)
tmp = "/tmp/svgo_in"; os.makedirs(tmp, exist_ok=True)
for f in glob.glob(f"{tmp}/*"):
    os.remove(f)
names = {}
for i, (r, s) in enumerate(svgs.items()):
    names[i] = r
    open(f"{tmp}/{i}.svg", "w").write(s)
subprocess.run(["npx", "svgo", "-q", "-f", tmp, "--multipass"], check=True)
for i, r in names.items():
    svgs[r] = open(f"{tmp}/{i}.svg").read()

packs, cur, size, pidx = [], {}, 0, {}
for r, s in svgs.items():
    if size + len(s) > 700_000 and cur:
        packs.append(cur); cur, size = {}, 0
    cur[r] = s; size += len(s); pidx[r] = len(packs)
packs.append(cur)
for n, p in enumerate(packs):
    json.dump(p, open(f"{OUT}/p{n:02d}.json", "w"), separators=(",", ":"))
index = {"pack": pidx, "word": {w: [r for r in v if r in svgs] for w, v in icons.items() if v and any(r in svgs for r in v)}}
json.dump(index, open("www/pics-index.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
cov = sum(1 for w in words if w["w"] in index["word"])
print(f"{cov}/{len(words)} mots illustrés, {len(svgs)} images, {len(packs)} paquets, "
      f"{sum(os.path.getsize(f) for f in glob.glob(OUT+'/*.json'))//1024} Ko")
