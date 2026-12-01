"""La vraie langue parlée : data/langue-vraie.json -> www/vrai.json + www/ess/vrai.mp3 (une seule voix, avec le début et la fin de chaque mot)
usage: python3 build_vrai.py <audio-cmn 24k-abr/hsk>"""
import json, os, re, subprocess, sys
WDIR = sys.argv[1]
SYL = "node_modules/@hanzikite/pinyin-mp3/mp3"


def sylfile(n):
    n = n.replace("ü", "v").replace("v", "uu")
    n = n[:-1] + "5" if n[-1] == "0" else n
    return f"{SYL}/{n}.mp3" if os.path.exists(f"{SYL}/{n}.mp3") else None


def trim(p):
    os.makedirs("/tmp/trim", exist_ok=True)
    q = "/tmp/trim/" + re.sub(r"[^\w.-]", "_", os.path.basename(p))
    if not os.path.exists(q):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse",
                        "-ac", "1", "-ar", "24000", "-b:a", "32k", q], check=True)
    return q


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())


D = json.load(open("data/langue-vraie.json", encoding="utf-8"))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.6", "-b:a", "32k", "/tmp/sil-v.mp3"], check=True)
parts, t = [], 0.0
for it in D["items"]:
    whole = f"{WDIR}/cmn-{it['zh']}.mp3"
    ps = [trim(whole)] if os.path.exists(whole) else [trim(s) for s in (sylfile(n) for n in it["n"].split()) if s]
    if not ps:  # pas d'enregistrement pour ce son (ex. 嗯) : pas de voix
        it["a"] = None; continue
    open("/tmp/concat.txt", "w").write("".join(f"file '{q}'\n" for q in ps))
    f = "/tmp/v-" + str(len(parts)) + ".mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "/tmp/concat.txt", "-ac", "1", "-ar", "24000", "-b:a", "32k", f], check=True)
    d = dur(f); it["a"] = [round(t, 2), round(t + d, 2)]; t += d + dur("/tmp/sil-v.mp3"); parts += [f, "/tmp/sil-v.mp3"]
open("/tmp/concat.txt", "w").write("".join(f"file '{q}'\n" for q in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "/tmp/concat.txt", "-ac", "1", "-ar", "24000", "-b:a", "32k", "www/ess/vrai.mp3"], check=True)
s = dur("www/ess/vrai.mp3") / t
for it in D["items"]:
    if it["a"]: it["a"] = [round(it["a"][0] * s, 2), round(it["a"][1] * s, 2)]
json.dump({"intro": D["intro"], "items": D["items"], "file": "ess/vrai.mp3"}, open("www/vrai.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(D["items"]), "mots ·", round(t), "s de voix")
