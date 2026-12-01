"""Pack real recordings into a few files the app can load (offline, and in the web preview).

Sources:
- sentences : github.com/no7z/hsk-sentences-audio dist/audio (CC BY-SA 4.0), re-encoded mono 32 kb/s
- words     : github.com/hugolpz/audio-cmn 24k-abr/hsk (Yue Tan / Shtooka, CC BY-SA)

usage: python3 build_audio.py <dir of sentence mp3> <dir of word mp3 (cmn-WORD.mp3)>
"""
import json, os, sys

SDIR, WDIR = sys.argv[1:3]
OUT = "www/rec"
LIMIT = 1_500_000
words = json.load(open("www/hsk-words.json", encoding="utf-8"))
sents = json.load(open("www/hsk-sentences.json", encoding="utf-8"))
index = {"s": {}, "w": {}}


def pack(prefix, items, key):
    n, buf = 0, bytearray()
    def flush():
        nonlocal n, buf
        if buf:
            open(f"{OUT}/{prefix}{n:02d}.mp3", "wb").write(buf)
            n += 1; buf = bytearray()
    for k, path in items:
        data = open(path, "rb").read()
        if len(buf) + len(data) > LIMIT:
            flush()
        index[key][k] = [n, len(buf), len(data)]
        buf += data
    flush()
    return n


for f in os.listdir(OUT):
    if f.endswith((".bin", ".mp3")):
        os.remove(f"{OUT}/{f}")
si = [(s["id"], f"{SDIR}/{s['id']}.mp3") for s in sents if os.path.exists(f"{SDIR}/{s['id']}.mp3")]
wi = [(w["w"], f"{WDIR}/cmn-{w['w']}.mp3") for w in words if os.path.exists(f"{WDIR}/cmn-{w['w']}.mp3")]
ns, nw = pack("s", si, "s"), pack("w", wi, "w")
json.dump(index, open("www/audio-index.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"{len(si)} phrases en {ns} paquets, {len(wi)} mots en {nw} paquets")
