# Plan — Harfran

Plan complet et argumenté : https://claude.ai/artifact/4RBzvmfncyWHLKDQf4cy9R
Cahier des charges (exigences, lots de travail, recette) : https://claude.ai/artifact/4VYVy559Zt5NBepw6PhDpd

## Phase 1 — séparer le moteur et le contenu (≈ 12 jours)
| # | Étape | Terminé quand | État |
| --- | --- | --- | --- |
| 1 | Créer le repo (copie de Pandao, nom, `com.spiralia.harfran`) | Repo en ligne | ✅ |
| 2 | Repérer le code chinois | `docs/inventaire.md` | ✅ |
| 3 | Libellés `tx('fr','en')` → `T('fr')` + `i18n/en.json` (166 appels, 430 entrées) | Plus de paire fr/en en dur ; 4 paires de données restent pour l'étape 4 | ✅ |
| 4 | Format de pack ; `data/` → `packs/zh/` ; `tx` supprimé | Tout le chinois dans `packs/zh/` (+ `pack.json`) ; scripts de build à jour | ✅ |
| 5 | `build.py --pack` ; chargement du pack au démarrage | Rien de collé dans `index.html` (965 → 202 Ko) ; équivalence vérifiée octet par octet ; 5 onglets sans erreur dans Chrome | ✅ |
| 6 | Isoler le chinois dans `modules/zh.*` | Mécanisme en place ; CSS (police Han, tons) + JS auto-contenu (évolution, tracés) sortis ; cœur entrelacé (HSK/`MSTEP`, tons, prononciation) reporté à l'étape 9 | 🟡 |
| 7 | Micro et voix lus dans `pack.json` | Code fait : voix et micro lus dans `PACK` (exposé par build.py) ; vérifié pour `zh`. Reste la validation « phrase française » sur appareil, avec le pack `qc` | 🟡 |
| 8 | Vérifier Pandao (`--pack zh`) | Liste de contrôle cochée | ⬜ |
| 9 | Pack `qc` minimal : 600 mots, API standard/québécois, texte 1, Mon histoire | **En cours** : `pack.json` + `mots.json` faits ; `build.py --pack qc` (chemin latin) **produit une app qui démarre en français, voix fr-CA, sans erreur**. Reste : marque pilotée par le pack (nom/slogan/mascotte), données françaises (top, texte, histoire), sens/glose | 🟡 |

## Version minimale à tester (après phase 1)
Pack `qc` pour francophones : 600 mots, 3 textes, API, Mon histoire, série au micro → 10 à 20 testeurs pendant 2 semaines. Critère : ils reviennent d'eux-mêmes chaque jour.

Le build envoyé aux stores se fait avec `python3 build.py --pack <code> --protege` (moteur brouillé + filigrane ; voir `docs/DECISIONS.md` D-15 et `docs/SECURITE.md` §8). Le développement et le preview en ligne restent sur la version lisible.

## Phases suivantes
| Phase | Contenu | Durée |
| --- | --- | --- |
| 2 | Comprendre le québécois (accent, contractions, 300 mots d'ici, sacres et leur pourquoi), Vivre au Québec (culture), 10 textes, Armand 3D, choix de langue, masquer les sacres → **lancement** | 3–4 sem. |
| 3 | Pack anglais, test de placement 5 min, ligues, défis entre amis, Lyne | 3 sem. |
| 4 | Pack espagnol | 2–3 sem. |
| 5 | Packs arabe (RTL) et chinois | 4–6 sem. |
| 5b | Packs pendjabi, hindi, ourdou (RTL) | 4–6 sem. |
| 3+ | Jeux de plateformes pour la grammaire (Lyne court ; erreurs fréquentes → mécaniques : verbe + infinitif, ne…pas, genre, ordre des pronoms, à/au/en), 3D low-poly style PS1 (réf. rythme Crash 3) : three-game-engine (Three.js + Rapier, MIT), réf. crash-bandicoot-godot (MIT), modèles Lyne/Armand + Mixamo ; 1 niveau de 2–3 min d'abord | — |
| 6 | Persan, portugais, tagalog, gujarati, bengali, tamoul — selon la demande | — |

## Jeux et modes d'apprentissage
Catalogue des erreurs et des mécaniques : https://claude.ai/artifact/FCuhC2kAcAiufPcJ6enmcF
- Une règle = un jeu (couloir 3D, plateforme 2D, blocs, alignement, serpent, labyrinthe, tranchage, karts, rythme, tower defense, enquête, aventure, vie simulée, collection, évasion).
- 4 moteurs seulement : plateforme (three-game-engine, Phaser), blocs et grille (Phaser), rythme (Phaser + Web Audio), dialogue (Ink). Un jeu par moteur d'abord.
- 10 modes par règle : sentir, comprendre, voir, entendre, dire, écrire, corriger, expliquer, raconter, revoir.

## Subventions (via OBNL ou organisme partenaire)
Programme de soutien à la francisation (MIFI) · Programme pour la valorisation et la vitalité de la langue française (ministère de la Langue française) · PASI (MIFI) · Le français, au cœur de nos ambitions (OQLF) · aide aux entreprises de Francisation Québec (jusqu'à 1 200 $/travailleur). Vérifier les programmes en vigueur avant chaque demande.

## Risques
Reconnaissance vocale des accents (tester `fr-CA` sur vrais téléphones) · erreurs de contenu (relecture native) · Pandao cassé (repo séparé + test `zh`) · taille de l'app (un pack chargé à la fois) · sacres (réglage, contexte, classification d'âge) · licences CC BY-SA (crédits).
