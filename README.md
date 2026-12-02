# Harfran — Français du Québec

App mobile pour apprendre le français du Québec, pour les personnes immigrantes et celles qui préparent leur arrivée.
Mascottes : **Armand le harfang** (le sage : pourquoi, culture, histoire) et **Lyne le lynx** (la coach : série, micro, défis).

- Version en ligne : https://davidj97.github.io/harfran/www/
- Plan complet : https://claude.ai/artifact/4RBzvmfncyWHLKDQf4cy9R
- Cahier des charges : https://claude.ai/artifact/4VYVy559Zt5NBepw6PhDpd
- Moteur d'origine : [DavidJ97/pandao](https://github.com/DavidJ97/pandao) (mandarin)

## En une phrase
Un moteur commun (repris de Pandao) + un pack de contenu par langue de l'apprenant ; on parle chaque jour au micro, dans sa langue, sur le vrai québécois.

## Public
| Groupe | Besoin | Exemples | Phase |
| --- | --- | --- | --- |
| A — francophones | Comprendre et parler avec l'accent québécois | France, Maghreb, Afrique francophone, Liban, Haïti | 2 |
| B — non-francophones | Apprendre le français | anglais, espagnol, arabe, chinois, pendjabi, hindi, ourdou, persan, portugais, tagalog | 3+ |
| Avant l'arrivée | Préparer le TCF Québec et la vie ici | candidats à l'étranger | 2+ |

## Méthodes (le cœur — ne pas diluer)
1. **Fréquence d'abord** : mots du plus courant au moins courant.
2. **Défi des 600** : 600 mots dans l'ordre ; sens parmi 10, puis paire prononciation + sens parmi 10 ; une erreur → retour à 0 ; record du jour.
3. **10 textes gradués** : texte N = N×100 mots les plus fréquents, ≥ 95 % de mots courants.
4. **Franc-darin à l'envers** : langue de l'apprenant dans l'ordre des mots du français, qui devient du français (« I it to-him have given » → « Je le lui ai donné »).
5. **Série du jour** : seulement en lisant le texte du jour au micro, 100 %, sans faute ; lecture enregistrée.
6. **Écran Aujourd'hui** : lecture, défi, Mon histoire, révisions. Le reste en bibliothèque.
7. **Mon histoire** : script personnel récité chaque jour.
8. **Le pourquoi à la racine** : latin, lettres muettes, 1539, 1635, Nouvelle-France, 1763, loi 101.
9. **La vraie langue** : interjections, sacres et leur origine religieuse, comparés aux jurons de la langue de l'apprenant ; réglage pour les masquer.
10. **API québécois** : API standard et API québécois côte à côte, différence surlignée.

**Deux couches** : *apprendre* (récupération en mémoire, répétition espacée, input compréhensible, production orale, histoire personnelle) et *revenir* (série, record, cartes, ligues). Règle : rien dans *revenir* ne récompense une action qui ne fait pas apprendre.

## Architecture
```
app.html          moteur (écrans, logique) — aucun contenu de langue
build.py          build.py --pack <code>  →  www/
modules/zh.*      propre au chinois (tracés, pinyin, tons, glyphes)
packs/<code>/     pack.json, mots.json, textes/, histoire.json, vrai.json, fil.json, pieges.json, i18n.json, audio/
docs/             documentation du projet (voir ci-dessous)
```
`pack.json` : code, langue d'interface, sens d'écriture, langue du micro (`fr-CA`), modules. L'app charge seulement le pack choisi.
Stack : Capacitor + Ionic, un seul `app.html`, Supabase (comptes), Chart.js. Identifiant : `com.spiralia.harfran`.

## Sources (rien d'inventé quand ça existe)
| Besoin | Source | Licence |
| --- | --- | --- |
| Fréquence | hermitdave/FrequencyWords `fr_50k` | CC BY-SA 4.0 |
| Forme de base, genre | Lexique 3 | CC BY-SA 4.0 |
| API standard / québécois | open-dict-data/ipa-dict (`fr_FR`, `fr_QC`), dohliam/qc-ipa | MIT |
| Phrases traduites | Tatoeba | CC BY 2.0 FR |
| Audio québécois | Mozilla Common Voice (fr, accent canadien) | CC0 |
| Mots d'ici | Wiktionnaire (français du Québec) | CC BY-SA |
| Polices | Noto (toutes écritures) | OFL |
| Images | Fluent Emoji, Lucide | MIT, ISC |

`fr_QC.txt` est expérimental (ex. « fête » → /fat/) : corriger les règles par script, puis relecture québécoise.

## Documentation
| Fichier | Contenu |
| --- | --- |
| [docs/PLAN.md](docs/PLAN.md) | Phases et avancement |
| [docs/DONNEES.md](docs/DONNEES.md) | Format des packs, progression, tables Supabase |
| [docs/INSTALLATION.md](docs/INSTALLATION.md) | Outils, versions, build, tests |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Décisions d'architecture (acceptées et ouvertes) |
| [docs/ECRANS.md](docs/ECRANS.md) | Écrans, parcours, états, accessibilité |
| [docs/SECURITE.md](docs/SECURITE.md) | Menaces, règles de code, dépendances, incidents |
| [docs/JURIDIQUE.md](docs/JURIDIQUE.md) | Loi 25, stores, licences, marque |
| [docs/BUDGET.md](docs/BUDGET.md) | Coût total année 1, revenus nets, durée |
| [docs/DISTRIBUTION.md](docs/DISTRIBUTION.md) | Communiqué, FAQ, canaux, calendrier |
| [docs/ACCENT.md](docs/ACCENT.md) | Module « Comprendre l'accent » (API, écoute France/Québec, comparaison avec la langue de l'apprenant) |
| [docs/LEARNINGS.md](docs/LEARNINGS.md) | Leçons apprises en cours de route |
| [docs/inventaire.md](docs/inventaire.md) | Code chinois à sortir du moteur |

## Contenu : la chaîne
IA (premier jet) → relecture par un locuteur natif (obligatoire) → traducteurs pros (avec subventions) → signalement des fautes dans l'app.

## Prix
Gratuit : série, défi, 3 textes. Harfran Plus : **52 $/an (1 $/semaine)** ou 9,99 $/mois. Famille (6) : 104 $/an. TCF Québec : 39 $ unique. Organismes : 26 $/pers./an (min. 20). Employeurs : 52 $/employé/an. Pubs : récompensées seulement, jamais pendant une leçon, jamais pour abonnés ni licences.

## Licence des données
Fichiers tirés de sources CC BY-SA : même licence, crédités dans l'écran Crédits.
