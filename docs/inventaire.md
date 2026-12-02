# Inventaire : ce qui est propre au chinois dans app.html

Étape 2 de la phase 1. But : savoir exactement quoi sortir du moteur avant de toucher au code.
Fichier analysé : `app.html` (1 548 lignes), copie de Pandao `dd499ee`.

## Les blocs de code

| Lignes | Bloc | Verdict |
| --- | --- | --- |
| 1–310 (CSS) | Police Han / Noto Serif SC, couleurs des tons, styles `.zh`, `.hz`, `.py` | Sortir dans `modules/zh.css` |
| 345–374 (HTML) | Accueil : « 600 » en caractères, « Sons et tons », comptines pinyin, HSK 1 à 6, 214 clés | Rendre ces tuiles pilotées par le pack |
| 512 | `const STROKES=/*STROKES*/` (tracés hanzi-writer) | Module `zh` |
| 526 | Clé de sauvegarde `cles214.v1` | Devient `harfran.v1` |
| 582–583 | Synthèse vocale réglée en `zh-CN` | Lire la langue dans `pack.json` |
| 684–695 | Évolution de l'écriture (glyphes anciens) | Module `zh` |
| 696–761 | Prononciation : reconnaissance vocale `zh-CN` + analyse pinyin et tons | Garder le micro, sortir l'analyse des tons |
| 762–901 | HSK 1-6 : mots, phrases, écoute, production | Moteur réutilisable, données HSK → pack |
| 902–921 | Langue d'interface (fr/en) | Moteur ; à brancher sur `i18n.json` |
| 922–1025 | Couleurs des tons, sons et comptines, franc-darin, mots cadeaux | Franc-darin et cadeaux : moteur ; tons et comptines : module `zh` |
| 1026–1205 | Les essentiels : mots et phrases les plus utilisés | Moteur, données → pack |
| 1206–1333 | Comptes (Supabase ou appareil) | Moteur, inchangé |
| 1334–1367 | Le fil du temps | Moteur, données → pack |
| 1368–1415 | Défi des 600 | Moteur ; libellé « caractère » → « mot » selon le pack |
| 1416–1443 | Textes gradués | Moteur ; découpage en mots selon la langue |
| 1444–1459 | La vraie langue | Moteur, données → pack |
| 1460–1490 | Aujourd'hui | Moteur, inchangé |
| 1491–1548 | Mon histoire | Moteur, données → pack |

## Les fichiers de données chargés (fetch)

Tous deviennent des fichiers du pack (`packs/<code>/`) :
`audio-index.json`, `cadeaux.json`, `essentiels.json`, `fil.json`, `histoire.json`, `textes.json`, `top.json`, `vrai.json`, `pics-index.json`, dossiers `rec/`, `pics/`.

Propres au chinois (pack `zh` seulement) : `glyphs.json`, `hsk-words.json`, `hsk-sentences.json`, dossier `syl/`.

## Les textes d'interface

111 appels `tx('français','anglais')` écrits en dur. À sortir dans `i18n.json` (étape 3).

## Les crédits (lignes 473–478)

Spécifiques au chinois : à déplacer dans le pack `zh`. Chaque pack aura ses propres crédits.
