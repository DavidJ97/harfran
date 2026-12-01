"""Build www/hsk-words.json and www/hsk-sentences.json.

Sources:
- HSK 3.0 word lists levels 1-6 : github.com/drkameleon/complete-hsk-vocabulary (MIT), wordlists/exclusive/new
- French meanings               : CFDICT (Chine-Informations.com, CC BY-SA 3.0)
- Graded sentences + tokens     : npm hsk-sentences-audio (data CC BY-SA 4.0), levels 1-6
- French sentence translations  : data/phrases-fr/*.txt (HSK 1-3, made for this project, CC BY-SA 4.0)

usage: python3 build_hsk.py <complete-hsk-vocabulary> <cfdict.u8> <hsk-sentences.json>
"""
import json, re, sys, glob, collections

HSK, CFD, SEN = sys.argv[1:4]
cf = collections.defaultdict(list)
for l in open(CFD, encoding="utf-8"):
    if l.startswith("#"):
        continue
    m = re.match(r"(\S+) (\S+) \[([^\]]+)\] /(.*)/", l.strip())
    if m:
        cf[m.group(2)].append((m.group(3).lower().replace("u:", "v"), m.group(4).split("/")))


def clean(senses):
    out = []
    for s in senses:
        s = re.sub(r"\([^)]*\)", "", s).strip(" ;,")
        if not s or s.startswith("CL:") or "|" in s or len(s) > 40 or s in out:
            continue
        out.append(s)
    return out


OVR = json.load(open("data/sens-fr.json", encoding="utf-8"))


def fr(word, num=None):
    if word in OVR:
        return OVR[word]
    cands = cf.get(word) or cf.get(word.rstrip("儿")) or []
    if num:
        exact = [c for c in cands if c[0].replace(" ", "") == num.replace(" ", "").lower().replace("ü", "v")]
        cands = exact or cands
    senses = []
    for _, s in cands:
        senses += clean(s)
    return ", ".join(dict.fromkeys(senses[:3]))


def charwise(w):
    parts = [fr(c).split(",")[0] for c in w if fr(c)]
    return " + ".join(parts)


words, seen = [], set()
for lv in range(1, 7):
    for w in json.load(open(f"{HSK}/wordlists/exclusive/new/{lv}.json", encoding="utf-8")):
        s = w["simplified"]
        if s in seen:
            continue
        seen.add(s)
        BAD = r"(surname|variant of|abbr\.|used in|old variant|see |CL:|Japanese variant)"
        f0 = next((f for f in w["forms"] if any(not re.match(BAD, m) for m in f["meanings"])), w["forms"][0])
        mean = fr(s, f0["transcriptions"]["numeric"]) or charwise(s)
        ms = [re.sub(r"\s*\([^)]*\)", "", m).strip() for m in f0["meanings"] if not re.match(BAD, m)]
        en = "; ".join([m for m in ms if m][:2]) or "; ".join(f0["meanings"][:1])
        words.append({"w": s, "p": f0["transcriptions"]["pinyin"], "n": f0["transcriptions"]["numeric"],
                      "lv": lv, "fq": w.get("frequency") or 99999, "fr": mean, "en": en})
# frequent words first inside each level
words.sort(key=lambda x: (x["lv"], x["fq"]))
for x in words:
    del x["fq"]

frs = {}
for idfile, pattern in (("data/phrases-fr/ids.json", "data/phrases-fr/0*.txt"), ("data/phrases-fr/ids-hsk4.json", "data/phrases-fr/hsk4-*.txt")):
    ids = json.load(open(idfile))
    for f in sorted(glob.glob(pattern)):
        for line in open(f, encoding="utf-8"):
            if "|" in line:
                i, t = line.rstrip("\n").split("|", 1)
                frs[ids[int(i)]] = t

sents = []
for s in json.load(open(SEN, encoding="utf-8")):
    if s["hsk_level"] > 6:
        continue
    toks = [[t["word"], t["pinyin"], fr(t["word"]) or charwise(t["word"]), t["gloss_en"]] for t in s["tokens"]]
    e = {"id": s["id"], "lv": s["hsk_level"], "t": s["topic"], "zh": s["chinese"], "py": s["pinyin"], "tk": toks}
    e["en"] = s["translation"]["en"]
    if s["id"] in frs:
        e["fr"] = frs[s["id"]]
    sents.append(e)

json.dump(words, open("www/hsk-words.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
json.dump(sents, open("www/hsk-sentences.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(words), "mots,", sum(1 for w in words if w["fr"]), "avec sens FR ;", len(sents), "phrases,", len(frs), "traduites en FR")
