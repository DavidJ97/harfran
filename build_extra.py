"""Build sounds & tones, essential phrases and gift words.

- www/syl/*.mp3        : syllable recordings for chants and tone drills (@hanzikite/pinyin-mp3, Unlicense)
- www/ess/*.mp3        : voice for added phrases / gift words, assembled from word recordings
                         (audio-cmn, CC BY-SA) or, if missing, from syllable recordings
- www/essentiels.json  : essential phrases (packs/zh/zh/essentiels.json + corpus sentences)
- www/cadeaux.json     : gift words (packs/zh/zh/mots-cadeaux.json)

usage: python3 build_extra.py <audio-cmn 24k-abr/hsk dir>
"""
import json, os, shutil, subprocess, sys, glob

WDIR = sys.argv[1]
SYL = "node_modules/@hanzikite/pinyin-mp3/mp3"
for d in ("www/syl", "www/ess"):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)


def pin(texts):
    r = subprocess.run(["node", "tools/pinyin.js"], input=json.dumps(texts), capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def sylfile(n):
    n = n.replace("ü", "v").replace("v", "uu")
    if n[-1] == "0":
        n = n[:-1] + "5"
    return f"{SYL}/{n}.mp3" if os.path.exists(f"{SYL}/{n}.mp3") else None


# chants and drills
CH = ("ma1 ma2 ma3 ma4 ma5 a1 a2 a3 a4 yi1 yi2 yi3 yi4 wu1 wu2 wu3 wu4 bo1 po1 mo1 fo1 de1 te1 ne1 le1 ge1 ke1 he1 ji1 qi1 xi1 "
      "zhi1 chi1 shi1 ri4 zi1 ci1 si1 yu1 o1 e1 ai1 ei1 wei1 ao1 ou1 you1 ye1 yue1 er2 an1 en1 yin1 wen1 yun1 ang1 eng1 ying1 hong1 "
      "er4 san1 si4 liu4 ba1 jiu3 shi2 qi2 man4 ").split()
DRILL = [f"{b}{t}" for b in "ma ba da yi wu fa tang shi mai bao li hua".split() for t in "1234"]
for s in sorted(set(CH + DRILL)):
    f = sylfile(s)
    if f:
        shutil.copy(f, f"www/syl/{s}.mp3")


def assemble(name, words, nums):
    parts = []
    k = 0
    for w in words:
        p = f"{WDIR}/cmn-{w}.mp3"
        if os.path.exists(p):
            parts.append(p)
        else:
            parts += [x for x in (sylfile(n) for n in nums[k:k + len(w)]) if x]
        k += len(w)
    if not parts:
        return None
    lst = "/tmp/concat.txt"
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{os.path.abspath(p)}'\n")
    out = f"www/ess/{name}.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                    "-ac", "1", "-ar", "24000", "-b:a", "32k", out], check=True)
    return f"ess/{name}.mp3"


E = json.load(open("packs/zh/zh/essentiels.json", encoding="utf-8"))
ids = json.load(open("packs/zh/zh/phrases-fr/ids.json"))
sents = {s["id"]: s for s in json.load(open("www/hsk-sentences.json", encoding="utf-8"))}
custom = [it for it in E["items"] if "zh" in it]
P = pin([it["zh"] for it in custom])
items = []
ci = 0
for n, it in enumerate(E["items"]):
    if "i" in it:
        s = sents[ids[it["i"]]]
        items.append({"id": s["id"], "cat": it["cat"], "zh": s["zh"], "py": s["py"], "tk": s["tk"], "fr": s.get("fr", ""), "en": s["en"], "fd": it["fd"], "rec": s["id"]})
    else:
        p = P[ci]; ci += 1
        words = it["tk"].split("|")
        tk, k = [], 0
        hz = [c for c in it["zh"] if "㐀" <= c <= "鿿"]
        for w in words:
            tk.append([w, " ".join(p["mark"][k:k + len(w)]), "", ""]); k += len(w)
        a = assemble(f"e{n:03d}", words, p["num"])
        items.append({"id": f"e{n:03d}", "cat": it["cat"], "zh": it["zh"], "py": " ".join(p["mark"][:len(hz)]), "tk": tk, "fr": it["fr"], "en": it["en"], "fd": it["fd"], "file": a})
json.dump({"cats": E["cats"], "items": items}, open("www/essentiels.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

G = json.load(open("packs/zh/zh/mots-cadeaux.json", encoding="utf-8"))
allw = G["emprunts"] + G["images"]
GP = pin([g["w"] for g in allw])
for n, (g, p) in enumerate(zip(allw, GP)):
    g["py"] = " ".join(p["mark"])
    whole = os.path.exists(f"{WDIR}/cmn-{g['w']}.mp3")
    g["file"] = assemble(f"g{n:03d}", [g["w"]] if whole else list(g["w"]), p["num"])
json.dump({"emprunts": G["emprunts"], "images": G["images"]}, open("www/cadeaux.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
# Mon histoire : la conversation à réciter chaque jour (packs/zh/histoire.json)
PUN = set("，。？！、,.?!")
SIL = "/tmp/silence.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.35", "-b:a", "32k", SIL], check=True)


def say_line(name, words, nums):
    parts, k = [], 0
    for w in words:
        if w in PUN:
            parts.append(SIL)
        elif os.path.exists(f"{WDIR}/cmn-{w}.mp3"):
            parts.append(f"{WDIR}/cmn-{w}.mp3")
        else:
            parts += [x for x in (sylfile(n) for n in nums[k:k + len(w)]) if x]
        k += len(w)
    lst = "/tmp/concat.txt"
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ac", "1", "-ar", "24000", "-b:a", "32k", f"www/ess/{name}.mp3"], check=True)
    return f"ess/{name}.mp3"


def story_line(name, it, p):
    words, tk, k = it["tk"].split("|"), [], 0
    for w in words:
        py = [] if w in PUN else p["mark"][k:k + len(w)]
        if w.endswith("儿") and len(w) > 1 and py:  # 一点儿 = yìdiǎnr
            py = py[:-2] + [py[-2] + "r"]
        tk.append([w, " ".join(py), "", ""]); k += len(w)
    return {"id": name, "zh": it["zh"], "py": " ".join(t[1] for t in tk if t[1]), "tk": tk, "fr": it["fr"], "en": it["en"], "fd": it["fd"],
            "file": say_line(name, words, p["num"])}


H = json.load(open("packs/zh/histoire.json", encoding="utf-8"))
lines = [x[r] for x in H for r in ("q", "a") if x[r]]
HP = iter(pin([l["zh"] for l in lines]))
story = []
for n, x in enumerate(H):
    story.append({r: story_line(f"h{n:02d}{r}", x[r], next(HP)) if x[r] else None for r in ("q", "a")})
json.dump(story, open("www/histoire.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

print(len(glob.glob("www/syl/*.mp3")), "syllabes ;", len(items), "phrases essentielles ;", len(allw), "mots cadeaux ;", len(glob.glob("www/ess/*.mp3")), "voix assemblées")
