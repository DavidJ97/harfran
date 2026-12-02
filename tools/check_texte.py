"""Vérifie un texte gradué : découpe en mots et compte ceux qui sont hors des N premiers mots fréquents.
usage: python3 tools/check_texte.py packs/zh/textes/texte-01.txt 100"""
import json, re, sys
top = [w for w, _ in json.load(open("www/top.json", encoding="utf-8"))["w"]]
N = int(sys.argv[2]); allowed = set(top[:N])
dic = {x["w"] for x in json.load(open("www/hsk-words.json", encoding="utf-8"))} | set(top)
txt = open(sys.argv[1], encoding="utf-8").read()
toks = []
for run in re.findall(r"[㐀-鿿]+", txt):
    i = 0
    while i < len(run):
        # on découpe d'abord avec les mots autorisés, puis avec le dictionnaire
        w = next((run[i:i+n] for n in (4, 3, 2, 1) if run[i:i+n] in allowed), None) or next((run[i:i+n] for n in (4, 3, 2) if run[i:i+n] in dic), run[i])
        toks.append(w); i += len(w)
out = [w for w in toks if w not in allowed]
used = allowed & set(toks)
print(f"{len(toks)} mots · {100*(len(toks)-len(out))/len(toks):.1f} % dans les {N} premiers · {len(used)}/{N} mots de la liste utilisés")
print("hors liste :", " ".join(out) or "aucun")
print("pas encore utilisés :", " ".join(w for w in top[:N] if w not in used) or "aucun")
