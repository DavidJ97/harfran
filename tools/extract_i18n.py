"""Étape 3 : remplace tx('fr','en') par T('fr') et range l'anglais dans i18n/en.json.
La clé d'une traduction est le texte français source (convention héritée de Pandao)."""
import json, re, sys
TPL = [  # (appel d'origine, nouvel appel, clé française, anglais)
 ("tx(`Aujourd'hui ${t} · record ${D.best}`,`Today ${t} · best ${D.best}`)", "T(\"Aujourd'hui {n} · record {b}\",{n:t,b:D.best})", "Aujourd'hui {n} · record {b}", "Today {n} · best {b}"),
 ("tx(`Record ${D.best} · pas encore joué aujourd'hui`,`Best ${D.best} · not played today`)", "T(\"Record {b} · pas encore joué aujourd'hui\",{b:D.best})", "Record {b} · pas encore joué aujourd'hui", "Best {b} · not played today"),
 ("tx(`record ${D.best||0}`,`best ${D.best||0}`)", "T('record {b}',{b:D.best||0})", "record {b}", "best {b}"),
 ("tx(`${pl(sd,'séance')} de sons faite${sd>1?'s':''}. Une comptine par jour !`,`${sd} sound session${sd>1?'s':''} done. One chant a day!`)", "T('{p} de sons faite{s}. Une comptine par jour !',{p:pl(sd,'séance'),s:sd>1?'s':'',n:sd})", "{p} de sons faite{s}. Une comptine par jour !", "{n} sound session{s} done. One chant a day!"),
 ("tx(`Leçon ${d+1} sur ${n} · ${ESS.length} phrases qui reviennent tout le temps`,`Lesson ${d+1} of ${n} · ${ESS.length} phrases you'll use all the time`)", "T('Leçon {d} sur {n} · {k} phrases qui reviennent tout le temps',{d:d+1,n:n,k:ESS.length})", "Leçon {d} sur {n} · {k} phrases qui reviennent tout le temps", "Lesson {d} of {n} · {k} phrases you'll use all the time"),
 ("tx(`Phrases essentielles · Leçon ${d+1}`,`Essential phrases · Lesson ${d+1}`)", "T('Phrases essentielles · Leçon {d}',{d:d+1})", "Phrases essentielles · Leçon {d}", "Essential phrases · Lesson {d}"),
 ("tx(`Aujourd'hui ${D.today[t]} · record ${D.best||0}`,`Today ${D.today[t]} · best ${D.best||0}`)", "T(\"Aujourd'hui {n} · record {b}\",{n:D.today[t],b:D.best||0})", None, None),
 ("tx(`Record ${D.best||0}`,`Best ${D.best||0}`)", "T('Record {b}',{b:D.best||0})", "Record {b}", "Best {b}"),
 ("tx(`${dueN} à revoir`,`${dueN} due`)", "T('{n} à revoir',{n:dueN})", "{n} à revoir", "{n} due"),
 ("tx(`Série : ${S.streak.n} j`,`Streak: ${S.streak.n} d`)", "T('Série : {n} j',{n:S.streak.n})", "Série : {n} j", "Streak: {n} d"),
 ("tx(`Lecture à voix haute · ${q.i+1} / ${curRead.parts.length}`,`Reading aloud · ${q.i+1} / ${curRead.parts.length}`)", "T('Lecture à voix haute · {i} / {n}',{i:q.i+1,n:curRead.parts.length})", "Lecture à voix haute · {i} / {n}", "Reading aloud · {i} / {n}"),
 ("tx(`Récitée aujourd'hui · ${n} jour${n>1?'s':''} en tout`,`Recited today · ${n} day${n>1?'s':''} in total`)", "T(\"Récitée aujourd'hui · {n} jour{s} en tout\",{n:n,s:n>1?'s':''})", "Récitée aujourd'hui · {n} jour{s} en tout", "Recited today · {n} day{s} in total"),
 ("tx(`Récitée ${n} jour${n>1?'s':''} · à réciter aujourd'hui`,`Recited ${n} day${n>1?'s':''} · recite it today`)", "T(\"Récitée {n} jour{s} · à réciter aujourd'hui\",{n:n,s:n>1?'s':''})", "Récitée {n} jour{s} · à réciter aujourd'hui", "Recited {n} day{s} · recite it today"),
]
SQ = r"'((?:[^'\\]|\\.)*)'"; DQ = r'"((?:[^"\\]|\\.)*)"'
PAT = re.compile(r"\btx\((?:" + SQ + "|" + DQ + r"),\s*" + SQ + r"\)")
OLD = "const tx=(f,e)=>S.lang==='en'?e:f;"
NEW = ("const T=(f,v)=>{let s=S.lang==='fr'?f:(EN[f]??f);return v?s.replace(/\\{(\\w+)\\}/g,(m,k)=>v[k]??m):s};\n"
       "/* tx : paires fr/en venant des donn\u00e9es (comptes, glyphes, emprunts), \u00e0 migrer dans les packs \u00e0 l'\u00e9tape 4 */\n"
       "const tx=(f,e)=>S.lang==='en'?(e??f):T(f);")
un = lambda s: s.replace("\\'", "'").replace('\\"', '"')

def convert(src, exact):
    for old, new, k, e in TPL:
        assert old in src, old[:60]
        src = src.replace(old, new)
        if k: exact[k] = e
    conflicts = []
    def rep(m):
        fr_js = m.group(1) if m.group(1) is not None else m.group(2)
        q = "'" if m.group(1) is not None else '"'
        fr, en = un(fr_js), un(m.group(3))
        if fr in exact and exact[fr] != en: conflicts.append((fr, exact[fr], en))
        exact[fr] = en
        return f"T({q}{fr_js}{q})"
    src = PAT.sub(rep, src)
    assert OLD in src; src = src.replace(OLD, NEW)
    left = len(re.findall(r"(?<![\w.])tx\(", src)) - 1
    print("tx restants (paires de donn\u00e9es) :", left)
    return src, conflicts

if __name__ == "__main__":
    d = json.load(open("data/i18n-en.json", encoding="utf-8"))
    app, c = convert(open("app.html", encoding="utf-8").read(), d["exact"])
    open("app.html", "w", encoding="utf-8").write(app)
    w = open("www/index.html", encoding="utf-8").read()
    w, _ = convert(w, {})
    m = re.search(r"const EN=(\{.*?\});\nconst ENR", w, re.S)
    w = w[:m.start(1)] + json.dumps(d["exact"], ensure_ascii=False) + w[m.end(1):]
    open("www/index.html", "w", encoding="utf-8").write(w)
    import os; os.makedirs("i18n", exist_ok=True)
    json.dump(d, open("i18n/en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("entrées exact :", len(d["exact"]), "| conflits remplacés :", len(c))
    for x in c: print("  ", x)
