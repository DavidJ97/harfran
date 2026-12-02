# Modèle de données — Harfran

Ce document fixe la forme des données. Tout nouveau fichier ou toute nouvelle table suit ce document ; un changement de forme passe d'abord par `docs/DECISIONS.md`.

## 1. Vue d'ensemble

| Où | Quoi | Qui écrit | Qui lit |
| --- | --- | --- | --- |
| `packs/<code>/` (repo) | Contenu d'une langue : mots, textes, histoire, culture, jeux, audio | Équipe contenu, `build_*.py` | `build.py --pack`, puis l'app |
| `i18n/<langue>.json` (repo) | Libellés d'interface traduits | `tools/extract_i18n.py`, traducteurs | `T()` |
| `S` (appareil) | Progression de l'utilisateur | L'app | L'app |
| Supabase `progress` | Copie de `S` pour les comptes connectés | L'app (RLS : seulement soi) | L'app |
| Supabase `signalements` (phase 2) | Fautes signalées par les utilisateurs | L'app | Équipe contenu |

Règle : **le moteur ne contient aucun contenu de langue**. Tout ce qui dépend de la langue apprise est dans `packs/<code>/` ; tout ce qui dépend de la langue de l'utilisateur est dans `i18n/` ou dans les champs traduits des packs.

## 2. Pack de langue : `packs/<code>/`

```
packs/<code>/
  pack.json        identité du pack, voix, micro, écriture, modules, crédits
  mots.json        liste de fréquence (le défi des 600 en est le début)
  textes/          10 textes gradués + traductions + franc-darin
  histoire.json    Mon histoire (dialogues de la vie réelle)
  vrai.json        vraie langue : interjections, familier, sacres (niveaux)
  fil.json         fil du temps (pourquoi la langue est ainsi)
  pieges.json      erreurs fréquentes → explication (lien avec le catalogue)
  culture.json     Vivre au Québec (pack qc) / culture du pays
  jeux/            un fichier par jeu : règle, niveaux, phrases
  audio/           enregistrements (Common Voice, voix natives)
```

### 2.1 `pack.json`

```json
{
  "code": "qc",
  "nom": "Français du Québec",
  "langue": "fr-CA",
  "micro": "fr-CA",
  "voix": "fr-CA",
  "ecriture": "latin",
  "sens": "ltr",
  "api": true,
  "modules": [],
  "interface": ["en", "es", "ar", "zh", "pa", "hi", "ur"],
  "credits": [
    {"nom": "FrequencyWords fr_50k", "lien": "https://github.com/hermitdave/FrequencyWords", "licence": "CC BY-SA 4.0"}
  ]
}
```

| Champ | Obligatoire | Rôle |
| --- | --- | --- |
| `code` | oui | Nom du dossier et du build (`--pack qc`) |
| `langue`, `micro`, `voix` | oui | BCP-47 ; lus par la reconnaissance vocale et la synthèse (`fr-CA` pour le français) |
| `ecriture` | oui | `latin`, `han`, `arabe`, `gurmukhi`, `devanagari`… : choisit la police Noto |
| `sens` | oui | `ltr` ou `rtl` (arabe, ourdou) |
| `api` | non | Affiche l'alphabet phonétique (standard et québécois) |
| `modules` | non | Code propre à la langue, chargé seulement ici : `["zh"]` → `modules/zh.js` |
| `interface` | oui | Langues de l'utilisateur couvertes par les traductions du pack |
| `credits` | oui | Chaque source affichée dans l'écran Crédits |

Pandao : `{"code":"zh","langue":"zh-CN","micro":"zh-CN","voix":"zh-CN","ecriture":"han","sens":"ltr","modules":["zh"]}`.

`build.py` expose `code`, `langue`, `voix`, `micro`, `sens`, `api` à l'app dans un objet global `PACK` (fichier `www/pack.js`). Le moteur lit `PACK.voix` (synthèse) et `PACK.micro` (reconnaissance) — plus aucun code de langue figé.

### 2.2 `mots.json`

Tableau trié par rang de fréquence. Un objet par mot (valeurs d'exemple ; l'affrication québécoise de /t/ devant /i/ est notée dans `api_qc`).

```json
[
  {"id": "petit", "mot": "petit", "rang": 120, "cat": "adj",
   "api": "pəti", "api_qc": "pət͡si",
   "sens": {"en": "small", "es": "pequeño"},
   "g": {"en": "small"},
   "qc": null, "niv": 0}
]
```

| Champ | Rôle |
| --- | --- |
| `id` | Stable, sans accent ; sert de clé dans la progression (`S.mots[id]`) ; ne change jamais |
| `rang` | Rang dans `fr_50k` (FrequencyWords), corrigé avec Lexique 3 |
| `cat` | Catégorie (n, v, adj, adv, pro, prep, conj, int) |
| `api`, `api_qc` | API standard (ipa-dict fr_FR) et québécoise (ipa-dict fr_QC, dohliam/qc-ipa) |
| `sens` | Sens par langue d'interface |
| `g` | Glose franc-darin à l'envers : un mot court dans l'ordre de la langue de l'utilisateur |
| `qc` | Équivalent québécois courant si différent (`char` pour `voiture`) |
| `niv` | Registre : 0 neutre, 1 familier, 2 grossier, 3 très grossier (comme `vrai.json`) |

### 2.3 `textes/`

| Fichier | Contenu |
| --- | --- |
| `texte-01.txt` | Texte dans la langue apprise |
| `texte-01.<langue>.txt` | Traduction (`texte-01.en.txt`, `texte-01.es.txt`…) |
| `texte-01.fd.<langue>.txt` | Franc-darin : texte mot à mot dans l'ordre de la langue apprise |
| `texte-01.mp3` | Lecture par une voix native |

Contrainte : chaque texte passe `tools/check_texte.py` avec ≥ 95 % de mots dans la liste déjà apprise à ce palier (100, 200… 600 mots).

### 2.4 Autres fichiers du pack

Forme reprise de Pandao, champs traduits sous la forme `{"fr": "...", "en": "..."}` :

| Fichier | Forme | Origine Pandao |
| --- | --- | --- |
| `histoire.json` | `[{q:{txt,tk,<langues>,fd}, a:{...}}]` (`tk` = mots séparés par `|`) | `data/mon-histoire.json` |
| `vrai.json` | `{intro, i:[...], v:[{mot, lvl, pourquoi}]}` | `data/langue-vraie.json` |
| `fil.json` | `[{id, era, title, who, ...}]` | `data/fil-du-temps.json` |
| `pieges.json` | `[{id, faux, juste, regle, pourquoi, jeu}]` ; `id` = numéro du catalogue | nouveau |
| `culture.json` | `[{id, theme, titre, fait, usage, sources}]` ; faits et usages, sans prise de parti | nouveau |
| `accent.json` | `[{id, mot, regle, api_ref, api_qc, diff, explique, audio_ref, audio_qc, ancres}]` ; contrastes d'accent (voir `docs/ACCENT.md`) | nouveau (pack qc) |
| `jeux/<jeu>.json` | `{regle, moteur, niveaux:[{phrases:[{bon, pieges}]}]}` | nouveau |

### 2.5 Migration de `data/` (étape 4, faite)

`packs/zh/` garde la forme des fichiers de Pandao (ex. `mots.json` est un objet indexé par caractère) : le test de non-régression exige un Pandao identique. Le pack `qc` suit la forme décrite plus haut.

| Aujourd'hui | Demain |
| --- | --- |
| `data/mots-frequents.json`, `data/freq/` | `packs/zh/mots.json` |
| `data/textes/` | `packs/zh/textes/` |
| `data/mon-histoire.json` | `packs/zh/histoire.json` |
| `data/langue-vraie.json` | `packs/zh/vrai.json` |
| `data/fil-du-temps.json` | `packs/zh/fil.json` |
| `data/essentiels.json`, `mots-cadeaux.json`, `icones-mots.json`, `sens-fr.json`, `etymologie-fr.json`, `glyphes-choisis.json`, `hsk30/`, `phrases-fr/` | `packs/zh/zh/` (module chinois) |
| Paires `tx(fr,en)` dans le code (erreurs de compte, écritures anciennes, emprunts, fil du temps) | `T()` + `i18n/en.json` (ce sont des libellés d'interface) |

## 3. Progression sur l'appareil : `S`

Un seul objet JSON, enregistré par Capacitor Preferences (localStorage sur le web).

| Clé | Contenu |
| --- | --- |
| `lang` | Langue d'interface de l'utilisateur |
| `pack` | Pack actif (`qc`) |
| `mots` | `{id: {n, ok, vu, suiv}}` : essais, réussites, dernière vue, prochaine révision |
| `serie` | Jours consécutifs, dernier jour, gels |
| `textes` | Textes lus et compris |
| `defi` | Avancement du défi des 600 |
| `reglages` | Rappels, thème, sacres masqués, son |

Règles :
- **Chaque pack a sa progression** : `S.packs[code]`, pour qu'un utilisateur puisse apprendre deux langues.
- **Les clés de stockage commencent par `harfran.`** (aujourd'hui `pandao.theme` : à renommer à l'étape 4).
- **Pas de donnée personnelle dans `S`** : ni nom, ni courriel, ni audio.

## 4. Supabase

### 4.1 `progress` (existe, `supabase/schema.sql`)

| Colonne | Type | Note |
| --- | --- | --- |
| `user_id` | uuid, clé primaire → `auth.users` | Suppression en cascade |
| `data` | jsonb | Copie de `S` |
| `updated_at` | timestamptz | Le plus récent gagne |

RLS : chacun lit et écrit **seulement sa ligne**. `delete_user()` supprime le compte depuis l'app (exigé par Apple et Google).

### 4.2 `signalements` (phase 2)

| Colonne | Type | Note |
| --- | --- | --- |
| `id` | bigint identity | |
| `user_id` | uuid, nullable | Null si anonyme |
| `pack`, `ref` | text | Ex. `qc`, `textes/texte-03:12` |
| `type` | text | `faute`, `traduction`, `audio`, `culture` |
| `message` | text, ≤ 500 car. | |
| `statut` | text | `nouveau` → `vu` → `corrige` / `rejete` |
| `created_at` | timestamptz | |

RLS : insertion par tout utilisateur connecté, avec une limite de 20 par jour ; lecture réservée au rôle `contenu`.

### 4.3 Plus tard (lots B2B)

`organisations` (nom, type, nb de places) et `licences` (organisation, utilisateur, fin) : seulement quand le premier organisme signe. Les abonnements individuels passent par Apple et Google ; **aucune donnée de carte n'est enregistrée chez nous**.
