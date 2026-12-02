"""Les essentiels : les mots les plus utilisés et les phrases qui n'utilisent qu'eux.
Fréquences : hermitdave/FrequencyWords (sous-titres OpenSubtitles 2018, contenu CC BY-SA 4.0), copié dans packs/zh/freq/.
Sortie : www/top.json = {"w": [[mot, part de la langue courante], ...], "s": [id de phrase, ...]}"""
import json, re, sys

HZ = re.compile(r"^[㐀-鿿]+$")
freq = []
for line in open("packs/zh/freq/zh_cn_50k.txt", encoding="utf-8"):
    w, n = line.split()
    if HZ.match(w):
        freq.append((w, int(n)))
total = sum(n for _, n in freq)
rank = {w: i for i, (w, _) in enumerate(freq)}

words = {x["w"] for x in json.load(open("www/hsk-words.json", encoding="utf-8"))}
top = [[w, round(n / total, 6)] for w, n in freq if w in words][:1000]

sents, seen = [], set()
for s in json.load(open("www/hsk-sentences.json", encoding="utf-8")):
    toks = [t[0] for t in s["tk"] if HZ.match(t[0])]
    if not s.get("fr") or len(toks) < 2 or len(s["zh"]) > 14 or s["zh"] in seen:
        continue
    seen.add(s["zh"])
    sents.append((max(rank.get(t, 10 ** 6) for t in toks), len(s["zh"]), s["id"]))
sents.sort()
ids = [i for _, _, i in sents[:500]]

# les 600 caractères de base : liste officielle HSK 3.0 niveaux 1 et 2 (ivankra/hsk30, MIT), triés par fréquence à l'oral
import csv, collections
CF = {}
for line in open(sys.argv[1], encoding="utf-8"):  # CFDICT : sens français des caractères seuls
    m = re.match(r"^\S+ (\S) \[([^\]]+)\] /(.+)/", line)
    if m and m.group(1) not in CF:
        CF[m.group(1)] = [d for d in m.group(3).split("/") if d and not d.startswith(("CL:", "nom de famille", "variante"))]
CC = collections.Counter()
for w, n in freq:
    for c in w:
        CC[c] += n
ctot = sum(CC.values())
W = {x["w"]: x for x in json.load(open("www/hsk-words.json", encoding="utf-8"))}
hz = []
for r in csv.DictReader(open("packs/zh/zh/hsk30/hsk30-chars.csv", encoding="utf-8")):
    if r["Level"] not in ("1", "2"):
        continue
    c = r["Hanzi"]
    ex = [w for w in r["Examples"].split() if w != c and w in W][:4]
    fr = W[c]["fr"] if c in W else ", ".join(CF.get(c, [])[:2])
    en = W[c]["en"] if c in W else ""
    hz.append([c, round(CC[c] / ctot, 6), fr, en, ex])
hz.sort(key=lambda x: -x[1])

json.dump({"w": top, "s": ids, "h": hz}, open("www/top.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(hz), "caractères de base · couvrent", round(sum(x[1] for x in hz) * 100), "% des caractères d'un dialogue")
print(len(top), "mots fréquents · couvrent", round(sum(s for _, s in top) * 100), "% des mots d'un dialogue ·", len(ids), "phrases · pire rang", sents[499][0])
