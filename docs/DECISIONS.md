# Journal des décisions — Harfran

Une décision par entrée : contexte, choix, raison, conséquence. On ne réécrit pas une décision : on en ajoute une nouvelle qui la remplace. Toute IA qui travaille sur le projet lit ce fichier avant de proposer un changement d'architecture.

Statuts : **Acceptée** · **Ouverte** (à trancher) · **Remplacée par D-xx**.

---

### D-01 — Réutiliser le moteur de Pandao · Acceptée (2026-12)
- **Contexte** : Pandao (mandarin) a déjà la série, le micro, les textes gradués, Mon histoire, la synchronisation et la publication sur les stores.
- **Choix** : copier Pandao dans `DavidJ97/harfran`, puis séparer moteur et contenu.
- **Raison** : des mois de travail déjà testés ; on ne réinvente rien.
- **Conséquence** : `python3 build.py --pack zh` doit redonner Pandao à l'identique. Le repo `DavidJ97/pandao` n'est pas touché.

### D-02 — Moteur + packs de langue · Acceptée
- **Choix** : `app.html` ne contient aucun contenu de langue ; tout passe par `packs/<code>/` ; le code propre à une langue va dans `modules/<code>.*`.
- **Raison** : ajouter une langue = ajouter un dossier, pas modifier le moteur.
- **Conséquence** : format décrit dans `docs/DONNEES.md`.

### D-03 — Capacitor + Ionic, un seul `app.html` · Acceptée
- **Choix** : on garde la stack de Pandao (Capacitor 9, Ionic, HTML/JS sans framework).
- **Raison** : une base de code pour iOS, Android et le web ; build simple ; déjà publié.
- **Alternatives écartées** : React Native, Flutter (tout réécrire).

### D-04 — Libellés : `T('texte français')` · Acceptée
- **Choix** : la clé est le texte français source ; traductions dans `i18n/<langue>.json`.
- **Raison** : convention de Pandao ; lisible dans le code ; les traducteurs voient le sens.
- **Conséquence** : changer un libellé français = changer sa clé dans tous les `i18n/*.json` (fait par `tools/extract_i18n.py`).

### D-05 — Supabase pour les comptes · Acceptée
- **Choix** : une table `progress` (jsonb) par utilisateur, RLS « seulement soi ».
- **Raison** : déjà en place ; gratuit au départ ; Postgres standard, donc on peut partir ailleurs.
- **Conséquence** : l'app marche sans compte ; le compte ne sert qu'à synchroniser.

### D-06 — Micro et voix du système · Acceptée
- **Choix** : `@capgo/capacitor-speech-recognition` et `@capacitor-community/text-to-speech`, langue lue dans `pack.json` (`fr-CA`).
- **Raison** : gratuit, rapide, sans serveur.
- **Limite connue** : la qualité dépend de l'appareil ; Apple peut traiter l'audio sur ses serveurs (à dire dans la politique de confidentialité).

### D-07 — API standard et québécois · Acceptée
- **Choix** : afficher les deux transcriptions (ipa-dict `fr_FR` et `fr_QC`, dohliam/qc-ipa).
- **Raison** : l'accent québécois s'apprend mieux avec l'alphabet phonétique (demande du porteur).
- **Limite** : `fr_QC` est expérimental → relecture par un Québécois.

### D-08 — Jeux : 4 moteurs seulement · Acceptée
- **Choix** : plateforme 3D (three-game-engine, MIT), 2D / blocs / rythme (Phaser), dialogue (Ink).
- **Raison** : une règle de grammaire = une mécanique ; limiter les moteurs limite la maintenance.
- **Conséquence** : un premier niveau de 2 à 3 minutes avant tout le reste.

### D-09 — Publicités récompensées seulement · Acceptée
- **Choix** : AdMob, uniquement des pubs que l'utilisateur choisit de regarder (gel de série, essai). Aucune bannière, aucune pub imposée.
- **Raison** : règle « rien ne récompense une action qui ne fait pas apprendre » ; respect des organismes de francisation.
- **Conséquence** : consentement (UMP de Google), App Tracking Transparency sur iOS ; pas de pub dans les licences organismes.

### D-10 — Contenu : IA → natif → pro → utilisateurs · Acceptée
- **Choix** : brouillon par IA, relecture par un locuteur natif, validation par un traducteur professionnel quand une subvention le permet, puis signalements dans l'app.
- **Conséquence** : aucun texte ne sort sans relecture native ; table `signalements`.

### D-15 — Protection contre la décompilation · Acceptée
- **Contexte** : une app Capacitor envoie tout son code HTML/JS sur l'appareil. On ne peut pas la rendre indécompilable ; on peut seulement élever la barrière et pouvoir prouver une copie.
- **Choix** : option de build `--protege` (javascript-obfuscator, MIT), **désactivée par défaut**. Elle brouille seulement le moteur (`selfDefending` : casse si on reformate ; `debugProtection` : fige si on ouvre les outils de dev ; tableau de chaînes en base64). `renameGlobals=false` pour ne pas casser les liens vers `ITEMS`, `EN`, `HanziWriter`. Filigrane en deux couches : une signature cachée dans le tableau de chaînes, un marqueur lisible en commentaire.
- **Raison** : on développe et on publie en ligne sur la version lisible (déboguable) ; on brouille seulement le build envoyé aux stores. Le vrai rempart reste le **contenu** (unique, relu, daté par Git) et le **droit d'auteur**, pas le moteur.
- **Refusé** : tout « piège » qui attaque ou abîme la machine de qui décompile — ce serait du code malveillant, interdit sur les stores.
- **Conséquence** : `www/` du repo reste la version lisible ; le build des stores se fait avec `--protege`.

---

### D-11 — Paiements · Ouverte
- **Question** : achats intégrés gérés à la main (StoreKit + Play Billing via un plugin Capacitor) ou service comme RevenueCat ?
- **À trancher avant** : lot Plus (phase 2).
- **Critères** : coût, reçus vérifiés côté serveur, abonnement Famille.

### D-12 — Licences organismes et employeurs · Ouverte
- **Question** : vente hors store (facture, paiement web) et activation par code ?
- **Point à vérifier** : règles d'Apple et de Google sur l'accès à du contenu acheté hors de l'app.

### D-13 — Hébergement de l'audio · Ouverte
- **Question** : dans l'app (taille) ou téléchargé au besoin (stockage Supabase ou GitHub Pages) ?

### D-14 — Analyse d'usage · Ouverte
- **Question** : aucune, ou un outil respectueux de la vie privée hébergé au Canada ? Sans outil, les indicateurs du cahier se mesurent par la table `progress` (agrégée, anonyme).

### D-16 — Dialecte de l'interface (français standard vs québécois) · Ouverte
- **Contexte** : les textes d'interface sont `T('texte français')` — la clé **est** le français affiché. Ceux hérités du banc d'essai `zh` sont en **français standard**, pas québécois. Comme le moteur est partagé, réécrire ces clés en québécois changerait aussi l'interface du pack `zh`.
- **Deux séparations à ne pas confondre** : la **langue enseignée** (le contenu : mots, textes, culture, sacres) est le **français du Québec** dans le pack `qc` — ça, c'est acquis. Le **dialecte de l'interface** (les boutons, les menus) est une autre question.
- **Ma recommandation** : garder l'interface en **français standard clair** (compris par tous les immigrants, dont ceux qui ont appris le français standard à l'étranger ; et le pack `zh` reste intact), et mettre le québécois là où il compte : le **contenu**. Si on veut quand même une interface québécoise, on l'ajoute comme une « langue » de plus : `i18n/fr-ca.json` qui traduit les clés standard → québécois, choisie dans les réglages — sans toucher au moteur.
- **À trancher avant** : écriture du pack `qc` (étape 9).

### D-00 — Principe directeur du projet · Acceptée
*(numéroté D-00 parce qu'il prime sur tous les autres.)*
- **But** : l'app doit faire **apprendre pour vrai** — surtout **parler et comprendre vite** — pas retenir les gens des années sans qu'ils sachent dire une phrase (le reproche fait à Duolingo).
- **Le test qui tranche toute fonctionnalité** : *est-ce que ça fait mieux comprendre ou mieux parler ?* Si non, ça ne rentre pas. Duolingo ajoute ce qui **retient** ; Harfran ajoute ce qui fait **apprendre**. (Même esprit que « rien ne récompense une action qui ne fait pas apprendre ».)
- **Conséquences concrètes déjà en place** : on **parle au micro dès la 1re leçon** (lire une phrase, dire un mot), pas après des mois de petits jeux ; les mots les **plus fréquents d'abord** ; le sens par **image** (universelle, 20 langues), la structure par **franc-darin**, le découpage par le **pourquoi-à-la-racine** (montrer comment l'autre pense : « j'ai 25 ans » vs « I am 25 »).
- **Posture** : les différences entre langues (couleurs, aspect, « j'ai/je suis 25 ans ») ne sont pas une barrière mais le **meilleur contenu à montrer** — explicables, et montrables par image.
