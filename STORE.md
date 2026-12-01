# Publication App Store et Google Play

## 1. Construire l'app

```bash
npm install
python3 build.py <chinese-radicals.json> <hanzi-writer-data/data> <NotoSerifSC-Medium.otf>
npx cap sync          # Node 24 minimum
npx cap open ios      # Xcode (Mac obligatoire) → Product > Archive → TestFlight
npx cap open android  # Android Studio → Build > Generate Signed App Bundle (.aab)
```

Identifiant : `com.spiralia.cles214` · Nom affiché : **214 clés** · Version 1.0 (build 1) · Android : minSdk 26, targetSdk 37.

## 2. Comptes

- Apple Developer Program : 99 $ US/an. Enfants → catégorie **Kids**, tranche **6-8 ans** (ou 9-11).
- Google Play Console : 25 $ US une fois. Programme **Teacher Approved / Familles**, public cible 6-12 ans.

## 3. Conformité « apps pour enfants » (déjà en place dans le code)

| Exigence | État |
|---|---|
| Aucune publicité, aucune analyse tierce (Apple 1.3, 5.1.4 ; Google Familles) | Aucune bibliothèque tierce de ce type |
| Aucun lien externe ni achat accessible à l'enfant | Aucun |
| Contrôle parental sur les réglages sensibles | Question multiplication avant rappels et effacement |
| Fonctionne hors ligne, aucune donnée envoyée | Polices, audio et données embarqués |
| Politique de confidentialité publique | `docs/confidentialite.html` → à publier (GitHub Pages) |
| Micro et reconnaissance vocale | Messages d'autorisation iOS en français ; RECORD_AUDIO + requête RecognitionService sur Android ; expliqué dans la politique |
| Licences des contenus | Crédits dans Réglages ; toutes compatibles usage commercial |

Réponses aux questionnaires :
- **Apple – Confidentialité de l'app** : « Données non collectées ».
- **Google – Sécurité des données** : aucune donnée collectée ni partagée ; pas de chiffrement en transit nécessaire (aucune transmission).
- **Classification** : 4+ (Apple) / PEGI 3 – Tout public (Google).
- **Chiffrement export (Apple)** : non (`ITSAppUsesNonExemptEncryption = false` déjà réglé).

## 4. Fiche du store (FR)

**Nom** : 214 clés – Caractères chinois
**Sous-titre** (30 car.) : Écrire le chinois, trait à trait
**Description courte** (Google, 80 car.) : Apprends les 214 clés du chinois : écriture, prononciation, révisions.

**Description** :
Chaque caractère chinois est construit avec des clés. « 214 clés » les fait découvrir une à une, de la plus simple (un seul trait) à la plus difficile.

• Un parcours de 18 unités et 54 leçons courtes
• L'animation de chaque trait, dans le bon ordre
• L'enfant écrit lui-même avec le doigt, et l'app corrige le tracé
• La vraie prononciation en mandarin, avec le pinyin
• La vérification de la prononciation au micro, avec des conseils pour corriger le ton et les sons
• L'histoire de chaque clé : des os oraculaires (il y a 3 000 ans) à l'écriture d'aujourd'hui
• Des révisions espacées : chaque clé revient au bon moment
• Une série quotidienne, des objectifs et des protections de série pour garder l'habitude
• Sans publicité, sans compte, sans collecte de données, utilisable hors ligne

**Mots-clés (Apple, 100 car.)** : chinois,mandarin,caractères,hanzi,écriture,radicaux,pinyin,calligraphie,enfant,langue

## 5. Captures d'écran à fournir

- iPhone 6,9" (1320 × 2868) et iPad 13" (2064 × 2752) si iPad supporté
- Android : téléphone 1080 × 1920 minimum + image de présentation 1024 × 500
Écrans conseillés : accueil (parcours), nouvelle clé animée, écriture au doigt, question d'écoute, écran de série.
