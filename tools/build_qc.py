"""Premier jet du pack qc : mots.json (fréquence + API standard et québécoise).
Sources : FrequencyWords fr_50k (CC BY-SA 4.0), ipa-dict fr_FR + fr_QC (MIT).
sens (traductions), g (franc-darin), cat (catégorie), qc (équivalent québécois) : à ajouter
par la traduction pro + relecture native (voir docs/DECISIONS.md D-10).
usage: python3 tools/build_qc.py [N]  (N mots, défaut 600)
"""
import json, re, sys, unicodedata

N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
WORD = re.compile(r"^[a-zàâäéèêëîïôöùûüÿçœæ'’-]+$")

def ipa(path):
    d = {}
    for line in open(path, encoding="utf-8"):
        w, _, trans = line.partition("\t")
        if not trans.strip():
            continue
        first = trans.split(",")[0].strip().strip("/").strip()
        d[w.strip()] = first
    return d

FR = ipa("sources/ipa-dict/data/fr_FR.txt")
QC = ipa("sources/ipa-dict/data/fr_QC.txt")

def slug(w):
    s = unicodedata.normalize("NFD", w.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", s) or "x"

out, ids, rang = [], set(), 0
for line in open("sources/fr_50k.txt", encoding="utf-8"):
    w = line.split(" ")[0].strip()
    if not WORD.match(w) or w not in FR:
        continue
    i, base, k = slug(w), slug(w), 2
    while i in ids:
        i = f"{base}{k}"; k += 1
    ids.add(i); rang += 1
    e = {"id": i, "mot": w, "rang": rang, "api": FR[w]}
    if w in QC and QC[w] != FR[w]:
        e["api_qc"] = QC[w]
    out.append(e)
    if rang >= N:
        break

data = {"_": "Premier jet : fréquence (fr_50k) + API standard (api) et québécoise (api_qc). "
             "sens, g (franc-darin), cat, qc : à remplir par traduction pro + relecture native.",
        "mots": out}
json.dump(data, open("packs/qc/mots.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} mots · {sum('api_qc' in m for m in out)} avec une prononciation québécoise distincte")
