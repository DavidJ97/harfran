# Pandao — apprendre le mandarin (HSK 1-6 + 214 clés)

Jeu web pour apprendre les 214 clés (radicaux Kangxi), du plus simple (1 trait) au plus dur (17 traits).

- Données des clés + sens en français : [nicolas-jaussaud/chinese-radicals](https://github.com/nicolas-jaussaud/chinese-radicals)
- Ordre des traits + animation/tracé : [chanind/hanzi-writer](https://github.com/chanind/hanzi-writer) et [hanzi-writer-data](https://github.com/chanind/hanzi-writer-data)

Fonctionnalités : parcours de 54 leçons, écriture au doigt, audio réel, révisions espacées, série quotidienne avec protections, objectif du jour, rappels, contrôle parental, 100 % hors ligne.

Build web : `npm i && python3 build.py <chinese-radicals.json> <hanzi-writer-data/data> <NotoSerifSC-Medium.otf>` → `www/`.
Apps natives (Capacitor) : voir `STORE.md`.

- `python3 build_fil.py <hanzi-glyphs-svg>` : le fil du temps (`data/fil-du-temps.json` → `www/fil.json`).
- `python3 build_top.py <cfdict.u8>` : les essentiels (`www/top.json`). Fréquences : [hermitdave/FrequencyWords](https://github.com/hermitdave/FrequencyWords), sous-titres OpenSubtitles 2018, contenu CC BY-SA 4.0.
  Caractères de base : liste officielle HSK 3.0 niveaux 1 et 2 ([ivankra/hsk30](https://github.com/ivankra/hsk30), MIT, copiée dans `data/hsk30/`).
- `python3 build_textes.py <audio-cmn 24k-abr/hsk>` : les 10 textes gradués (`data/textes/` → `www/textes.json`, `www/ess/txNN.mp3`). Vérifier un texte : `python3 tools/check_texte.py data/textes/texte-02.txt 200`.
- `python3 build_vrai.py <audio-cmn 24k-abr/hsk>` : la vraie langue, interjections et gros mots avec leur origine (`data/langue-vraie.json` → `www/vrai.json`, `www/ess/vrai.mp3`).
