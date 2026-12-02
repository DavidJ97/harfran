# Leçons apprises — Harfran

Une ligne par leçon : date, ce qui s'est passé, la règle à retenir. Lu par toute IA avant de travailler sur le projet.

| Date | Ce qui s'est passé | Règle |
| --- | --- | --- |
| 2026-12-01 | `build.py` exige les sources chinoises externes : impossible de reconstruire `www/` sans elles | Tant que l'étape 5 n'est pas faite, un changement du moteur se reporte à la main dans `www/index.html` et se vérifie avec `node` |
| 2026-12-01 | Recherche de `tx(` : faux positifs dans `ctx(` | Chercher avec une limite de mot : `\btx\(` |
| 2026-12-01 | Catalogue des erreurs : plusieurs lignes présentaient la forme correcte comme fautive | Toute liste d'erreurs écrite par une IA est relue par un enseignant avant d'entrer dans `pieges.json` |
| 2026-12-01 | `tools/check_texte.py` ne sait découper que le chinois | Ajouter un découpage en mots français avant le premier texte `qc` |
| 2026-12-02 | Les 4 « paires de données » `tx` étaient en fait des libellés d'interface | Avant de créer un champ traduit dans un pack, vérifier si c'est un libellé : si oui, `T()` + `i18n/` |
