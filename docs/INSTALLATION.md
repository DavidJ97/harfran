# Installation et build — Harfran

## 1. Outils

| Outil | Version | Pourquoi |
| --- | --- | --- |
| Node.js | **24 minimum** (exigé par `npx cap sync`, Capacitor 9) | Dépendances, Capacitor |
| Python | 3.11 ou plus (testé en 3.13) | `build.py`, `build_*.py`, `tools/` |
| Git | récent | Un commit par changement |
| Xcode | dernière version (Mac obligatoire) | Build iOS, TestFlight |
| Android Studio | dernière version, JDK 21 | Build Android (`.aab`) |
| Compte Supabase | gratuit au départ | Comptes et synchronisation |

## 2. Récupérer le projet

```bash
git clone https://github.com/DavidJ97/harfran.git
cd harfran
npm install
```

## 3. Configuration

`app.html` lit `window.PANDAO_CFG` (à renommer `HARFRAN_CFG` à l'étape 5) :

```js
window.PANDAO_CFG = { supabaseUrl: "https://<projet>.supabase.co", supabaseKey: "<clé anon>" };
```

- Sans cette configuration, l'app fonctionne **hors ligne, sans compte**.
- La clé **anon** est publique par nature ; la sécurité repose sur la RLS (`supabase/schema.sql`).
- La clé **service_role** ne va **jamais** dans le repo ni dans l'app.

Base de données : coller `supabase/schema.sql` dans Supabase > SQL Editor > Run.

## 4. Construire `www/`

Aujourd'hui (Pandao, en attendant l'étape 5) :

```bash
python3 build.py <chinese-radicals.json> <hanzi-writer-data/data> <NotoSerifSC-Medium.otf> <hanzi-glyphs-svg> <makemeahanzi/dictionary.txt>
```

Après l'étape 5 :

```bash
python3 build.py --pack qc     # Harfran
python3 build.py --pack zh     # Pandao, doit être identique à l'actuel (test de non-régression)
```

Les sources externes (listes de fréquence, ipa-dict, Lexique, Tatoeba, Common Voice) sont téléchargées dans `sources/` (ignoré par Git) ; leur lien et leur licence sont dans `pack.json > credits`.

## 5. Vérifier

```bash
python3 tools/check_texte.py packs/qc/textes/texte-01.txt 100   # ≥ 95 % de mots connus
node -e "new Function(require('fs').readFileSync('www/index.html','utf8').match(/<script>([\s\S]*?)<\/script>/g).join(''))"   # syntaxe
```

`tools/check_texte.py` découpe aujourd'hui le chinois caractère par caractère ; il faut lui ajouter un découpage en mots pour le français (étape 9).

## 6. Tester

| Où | Commande |
| --- | --- |
| Navigateur | `npx serve www` puis http://localhost:3000 |
| En ligne | https://davidj97.github.io/harfran/www/ (GitHub Pages, branche `main`, dossier racine) |
| iPhone | `npx cap sync && npx cap open ios` → Run |
| Android | `npx cap sync && npx cap open android` → Run |

Le micro ne fonctionne que sur un vrai appareil (ou Chrome sur ordinateur).

## 7. Publier

Étapes App Store et Google Play : `STORE.md` (à mettre à jour pour Harfran : identifiant `com.spiralia.harfran`, nom « Harfran – Français du Québec »).

## 8. Règles

- Un commit par changement, poussé sur `main`.
- Après chaque changement : vérifier la version en ligne.
- Ne pas toucher au repo `DavidJ97/pandao`.
