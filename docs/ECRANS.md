# Écrans et parcours — Harfran

Chaque écran : à quoi il sert, ce qu'il montre, ses états, où il mène. On part des 5 vues de Pandao (`learn`, `listen`, `review`, `streak`, `settings`, fonction `go()` dans `app.html`) ; on n'ajoute un écran que s'il fait apprendre.

## 1. Navigation

Barre du bas, 5 onglets :

| Onglet | Vue Pandao | Rôle | Mascotte |
| --- | --- | --- | --- |
| **Aujourd'hui** | `learn` (renderToday) | La séance du jour, en une liste | Lyne |
| **Lire** | `learn` (renderTexts) | Défi des 600, 10 textes, Mon histoire | Armand |
| **Dire** | `listen` | Série au micro, prononciation, API | Lyne |
| **Revoir** | `review` | Révisions espacées, pièges | Armand |
| **Moi** | `streak` + `settings` | Série, progrès, réglages, compte | — |

Écrans ouverts depuis un onglet : Mot, Texte, Comprendre le québécois, Vivre au Québec, Jeu, Crédits.

## 2. Premier lancement (≤ 60 s avant le premier mot)

1. **Langue d'interface** (détectée, modifiable) : français, English, español, العربية, 中文, ਪੰਜਾਬੀ, हिन्दी, اردو.
2. **Pourquoi le français ?** (un choix) : immigrer, travail, études, famille, culture. Sert à choisir les textes, jamais à collecter un statut.
3. **Niveau** : « je débute » ou « test de 5 min » (phase 3).
4. **Rappel quotidien** : heure proposée, refus possible.
5. → Aujourd'hui, avec le premier mot déjà prêt.

Pas de compte demandé avant la fin de la première séance.

## 3. Écrans

### Aujourd'hui
- **Montre** : série, tâche du jour (5 mots du défi + 1 révision + 1 phrase au micro), texte suggéré, fait culturel du jour.
- **États** : à faire · en cours · fait (Lyne célèbre une fois, sans confettis répétés) · série en danger après 20 h.
- **Mène à** : Mot, Texte, Dire, Revoir.

### Mot
- **Montre** : mot, API standard et québécoise, son, sens dans la langue de l'utilisateur, glose franc-darin, phrase d'exemple, équivalent québécois, pourquoi (Armand).
- **Actions** : écouter, dire au micro, marquer comme su, signaler une faute.

### Lire — Texte
- **Montre** : texte avec trois couches à basculer (français · franc-darin · traduction) ; mot touché = fiche Mot.
- **Règle** : un texte s'ouvre quand ≥ 95 % de ses mots sont déjà vus.
- **États** : verrouillé (affiche les mots manquants) · lu · compris (petit quiz de 3 questions).

### Mon histoire
- Dialogues de la vie réelle (épicerie, logement, travail, clinique, école des enfants), réplique par réplique, avec micro.

### Dire
- **Montre** : phrase, bouton micro, résultat mot par mot (vert / orange), API du mot raté.
- **États** : micro refusé (explication + bouton vers les réglages) · pas de réseau (reconnaissance indisponible sur certains appareils) · réussi · à reprendre.

### Revoir
- Révisions espacées ; une erreur fréquente ouvre la fiche Piège (faux → juste → règle → pourquoi) et, quand il existe, le jeu de cette règle.

### Comprendre le québécois (phase 2)
- Accent, contractions (« chu », « y’a »), 300 mots d’ici, vraie langue et sacres avec leur origine (Armand). Sacres **masqués par défaut**.

### Vivre au Québec (phase 2)
- Faits et usages : saisons, logement (1er juillet), santé, travail, fêtes, expressions. Expliquer, sans prendre parti dans les débats politiques.

### Jeu
- Un niveau de 2 à 3 minutes par règle. Pas de lumière sur la bonne plateforme ; après une chute, Armand explique la règle en une phrase.

### Moi
- Série (calendrier), mots appris, heures, paliers ; réglages (langue, rappels, thème, sacres, son) ; compte (créer, synchroniser, exporter, supprimer) ; Plus ; Crédits.

## 4. États communs à tous les écrans

| État | Affichage |
| --- | --- |
| Chargement | Squelette gris, jamais d'écran blanc |
| Hors ligne | Bandeau discret ; tout le contenu embarqué reste utilisable |
| Erreur | Phrase simple + « Réessayer » ; jamais de code d'erreur brut |
| Vide | Ce qu'il faut faire pour le remplir (« Lis ton premier texte ») |
| Contenu Plus | Aperçu + explication ; pub récompensée proposée si l'essai est permis |

## 5. Accessibilité

- Contraste AA, texte jusqu'à 200 %, cibles tactiles ≥ 44 px.
- Tout bouton a un libellé lu par VoiceOver et TalkBack.
- Arabe et ourdou : interface entière en droite à gauche (`dir="rtl"`), le français reste à gauche.
- Animations réduites si le système le demande.
