# Leçons apprises — Harfran

Une ligne par leçon : date, ce qui s'est passé, la règle à retenir. Lu par toute IA avant de travailler sur le projet.

| Date | Ce qui s'est passé | Règle |
| --- | --- | --- |
| 2026-12-01 | `build.py` exige les sources chinoises externes : impossible de reconstruire `www/` sans elles | Tant que l'étape 5 n'est pas faite, un changement du moteur se reporte à la main dans `www/index.html` et se vérifie avec `node` |
| 2026-12-01 | Recherche de `tx(` : faux positifs dans `ctx(` | Chercher avec une limite de mot : `\btx\(` |
| 2026-12-01 | Catalogue des erreurs : plusieurs lignes présentaient la forme correcte comme fautive | Toute liste d'erreurs écrite par une IA est relue par un enseignant avant d'entrer dans `pieges.json` |
| 2026-12-01 | `tools/check_texte.py` ne sait découper que le chinois | Ajouter un découpage en mots français avant le premier texte `qc` |
| 2026-12-02 | Les 4 « paires de données » `tx` étaient en fait des libellés d'interface | Avant de créer un champ traduit dans un pack, vérifier si c'est un libellé : si oui, `T()` + `i18n/` |
| 2026-12-02 | `T()` masqué par des variables locales `const T=` (11 fonctions) : écran Aujourd'hui en erreur depuis l'étape 3 | Ne jamais nommer une variable `T` ; après tout changement du moteur, test dans Chrome sans tête (5 onglets, zéro erreur) |
| 2026-12-02 | Les sources externes se récupèrent toutes depuis GitHub ; le build redonne `www/` octet pour octet | Test de non-régression = build puis `git status www` vide (ou équivalence prouvée si la forme change) |
| 2026-12-02 | `pyftsubset` en woff2 échoue sans le module `brotli` | `pip install fonttools brotli` |
| 2026-12-02 | javascript-obfuscator avec `renameGlobals=true` casserait les liens vers `ITEMS`/`EN`/`HanziWriter` (définis dans d'autres `<script>`) | Garder `renameGlobals=false` ; `--protege` désactivé par défaut pour que `www/` reste identique sans lui |
| 2026-12-02 | Un commentaire de module contenant le texte du repère (`/*…*/`) fermait le commentaire trop tôt → « Unexpected token » | Ne jamais écrire de `/*…*/` ni le token du repère dans un module inséré ; vérifier `node --check` sur le moteur après chaque insertion |
| 2026-12-02 | `const MSTEP={…}` (étapes de quiz) est une table partagée complétée hors du bloc chinois (`MSTEP.run`, `MSTEP.say`) | Sortir HSK/tons/prononciation casserait le moteur générique : à faire à l'étape 9 avec le pack français pour valider le chemin non-chinois |
| 2026-12-02 | ipa-dict fournit fr_FR **et** fr_QC dans le même format : affrication québécoise réelle (tu [t͡sy], dire [d͡zɪʁ]) | Appairer fr_FR/fr_QC pour `api`/`api_qc` ; fr_QC expérimental → relecture native |
| 2026-12-02 | `build.py` branché CJK vs latin (`"radicaux" in pack.sources`) : pack qc produit un www sans assets chinois ; zh reste identique | Un pack latin donne ITEMS=[], polices Inter seules ; le moteur démarre en français |
| 2026-12-02 | L'accueil/onboarding sont des templates JS (`${}` marche) mais les crédits sont du HTML statique (`${}` ne s'interpole pas) | Marque/slogan/intro pilotés par le pack via PACK ; crédits pilotés par le pack = chantier à part |
