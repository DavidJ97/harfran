"""Textes gradués (packs/zh/textes) -> www/textes.json + www/ess/txNN.mp3 (une voix par texte, avec le début et la fin de chaque ligne)
Texte N = les mots 1 à N x 100 de la liste de fréquence. Voix : enregistrements réels des mots (audio-cmn), sinon syllabes.
usage: python3 build_textes.py <audio-cmn 24k-abr/hsk>"""
import json, os, re, subprocess, sys
WDIR = sys.argv[1]
SYL = "node_modules/@hanzikite/pinyin-mp3/mp3"
HZ = re.compile(r"[㐀-鿿]")
TITRES = [("我喜欢你", "Je t'aime bien", "I like you"), ("爸爸的工作", "Le travail de papa", "Dad's job"), ("儿子没有回家", "Mon fils n'est pas rentré", "My son didn't come home"),
          ("女儿要结婚了", "Ma fille se marie", "My daughter is getting married"), ("狗的电影", "Le film du chien", "The dog movie"), ("翻译和哥哥", "Le traducteur et son frère", "The translator and his brother"),
          ("约会", "Le rendez-vous", "The date"), ("弟弟的秘密", "Le secret de mon petit frère", "My little brother's secret"), ("奶奶的故事", "L'histoire de grand-mère", "Grandma's story"), ("我的生日", "Mon anniversaire", "My birthday")]
top = [w for w, _ in json.load(open("www/top.json", encoding="utf-8"))["w"]]
W = {}
for x in json.load(open("www/hsk-words.json", encoding="utf-8")):
    W.setdefault(x["w"], x)


def pin(texts):
    r = subprocess.run(["node", "tools/pinyin.js"], input=json.dumps(texts), capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def seg(line, allowed):
    out, i = [], 0
    while i < len(line):
        c = line[i]
        if not HZ.match(c):
            out.append(c); i += 1; continue
        w = next((line[i:i + n] for n in (4, 3, 2, 1) if line[i:i + n] in allowed and all(HZ.match(x) for x in line[i:i + n])), None) \
            or next((line[i:i + n] for n in (4, 3, 2) if line[i:i + n] in W), c)
        out.append(w); i += len(w)
    return out


def sylfile(n):
    n = n.replace("ü", "v").replace("v", "uu")
    n = n[:-1] + "5" if n[-1] == "0" else n
    return f"{SYL}/{n}.mp3" if os.path.exists(f"{SYL}/{n}.mp3") else None


def trim(p):  # enlève les silences au début et à la fin de chaque mot enregistré, pour un débit naturel
    os.makedirs("/tmp/trim", exist_ok=True)
    q = "/tmp/trim/" + re.sub(r"[^\w.-]", "_", os.path.basename(p))
    if not os.path.exists(q):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse",
                        "-ac", "1", "-ar", "24000", "-b:a", "32k", q], check=True)
    return q


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())


subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.3", "-b:a", "32k", "/tmp/sil.mp3"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.9", "-b:a", "32k", "/tmp/sil-long.mp3"], check=True)
out = []
for k in range(1, 11):
    allowed = set(top[:k * 100])
    zh = [l for l in open(f"packs/zh/textes/texte-{k:02d}.txt", encoding="utf-8").read().split("\n") if l.strip()]
    fr = [l for l in open(f"packs/zh/textes/texte-{k:02d}.fr.txt", encoding="utf-8").read().split("\n") if l.strip()]
    fdp = f"packs/zh/textes/texte-{k:02d}.fd.txt"
    fd = [l for l in open(fdp, encoding="utf-8").read().split("\n") if l.strip()] if os.path.exists(fdp) else [""] * len(zh)
    P = pin(zh)
    lines, parts, t = [], [], 0.0
    for n, (z, f, d, p) in enumerate(zip(zh, fr, fd, P)):
        assert len(p["mark"]) == len(z), (z, len(p["mark"]))
        toks, i, lp = [], 0, []
        for w in seg(z, allowed):
            py = " ".join(p["mark"][i:i + len(w)]) if HZ.match(w[0]) else ""
            x = W.get(w, {})
            toks.append([w, py, x.get("fr", ""), x.get("en", "")])
            if not HZ.match(w[0]):
                if w in "，。？！、：；…": lp.append("/tmp/sil.mp3")
            elif os.path.exists(f"{WDIR}/cmn-{w}.mp3"):
                lp.append(trim(f"{WDIR}/cmn-{w}.mp3"))
            else:
                lp += [trim(s) for s in (sylfile(q) for q in p["num"][i:i + len(w)]) if s]
            i += len(w)
        lst = "/tmp/concat.txt"
        open(lst, "w").write("".join(f"file '{os.path.abspath(q)}'\n" for q in lp))
        lf = f"/tmp/tx{k:02d}-{n:02d}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ac", "1", "-ar", "24000", "-b:a", "32k", lf], check=True)
        d0 = dur(lf)
        lines.append({"id": f"t{k}-{n}", "zh": z, "py": " ".join(q for q, c in zip(p["mark"], z) if HZ.match(c)), "tk": toks, "fr": f, "en": "", "fd": d, "a": [round(t, 2), round(t + d0, 2)]})
        parts += [lf, "/tmp/sil-long.mp3"]; t += d0 + dur("/tmp/sil-long.mp3")
    open("/tmp/concat.txt", "w").write("".join(f"file '{q}'\n" for q in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "/tmp/concat.txt", "-ac", "1", "-ar", "24000", "-b:a", "32k", f"www/ess/tx{k:02d}.mp3"], check=True)
    real = dur(f"www/ess/tx{k:02d}.mp3"); s = real / t if t else 1  # recale les temps sur la durée réelle du fichier
    for l in lines:
        l["a"] = [round(l["a"][0] * s, 2), round(l["a"][1] * s, 2)]
    out.append({"n": k, "zh": TITRES[k - 1][0], "fr": TITRES[k - 1][1], "en": TITRES[k - 1][2], "file": f"ess/tx{k:02d}.mp3", "lines": lines})
json.dump(out, open("www/textes.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "textes ·", sum(len(x["lines"]) for x in out), "lignes ·", round(sum(os.path.getsize(f"www/ess/tx{k:02d}.mp3") for k in range(1, 11)) / 1024), "Ko de voix")
