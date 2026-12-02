# Règles de travail — Harfran

## Obligatoires
- Un commit par changement, poussé sur `DavidJ97/harfran` (branche `main`).
- Après chaque changement : envoyer le lien en ligne https://davidj97.github.io/harfran/www/
- Plan avant code.
- Ne pas complexifier : livrer exactement ce qui est demandé.
- Ne rien inventer quand ça existe : réutiliser repos et assets GitHub ouverts (voir README, Sources).
- Ne pas toucher au repo `DavidJ97/pandao` (publication sur les stores en cours ailleurs).

## Code
- Le moteur (`app.html`) ne contient aucun contenu de langue : tout passe par `packs/<code>/`.
- Ce qui est propre au chinois va dans `modules/zh.*`, chargé seulement par le pack `zh`.
- Textes d'interface : `T('texte français')`, avec variables `T('Série : {n} j',{n})` ; traductions dans `i18n/<langue>.json` (clé = texte français source, comme dans Pandao).
- Langue du micro et de la voix : lue dans `pack.json` (`fr-CA` pour le français).
- Test de non-régression : `python3 build.py --pack zh` doit redonner Pandao à l'identique.

## Contenu
- Tout texte vérifié par `tools/check_texte.py` (≥ 95 % de mots courants).
- Toute langue relue par un locuteur natif avant sortie ; module québécois relu par un Québécois.
- Culture : expliquer les faits et usages, sans prendre parti dans les débats politiques.
- Chaque source citée dans l'écran Crédits.

## Avancement
Voir `docs/PLAN.md`. Avant de toucher à l'architecture : lire `docs/DECISIONS.md` et `docs/DONNEES.md`. Après une erreur ou une surprise : ajouter une ligne à `docs/LEARNINGS.md`.
