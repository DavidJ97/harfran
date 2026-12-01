"""Les essentiels : les mots les plus utilisés et les phrases qui n'utilisent qu'eux.
Fréquences : hermitdave/FrequencyWords (sous-titres OpenSubtitles 2018, contenu CC BY-SA 4.0), copié dans data/freq/.
Sortie : www/top.json = {"w": [[mot, part de la langue courante], ...], "s": [id de phrase, ...]}"""
import json, re

HZ = re.compile(r"^[㐀-鿿]+$")
freq = []
for line in open("data/freq/zh_cn_50k.txt", encoding="utf-8"):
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

json.dump({"w": top, "s": ids}, open("www/top.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(top), "mots fréquents · couvrent", round(sum(s for _, s in top) * 100), "% des mots d'un dialogue ·", len(ids), "phrases · pire rang", sents[499][0])
