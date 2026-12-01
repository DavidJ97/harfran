# Publication App Store et Google Play

## 1. Construire l'app

```bash
npm install
python3 build.py <chinese-radicals.json> <hanzi-writer-data/data> <NotoSerifSC-Medium.otf> <hanzi-glyphs-svg> <makemeahanzi/dictionary.txt>
python3 build_hsk.py <complete-hsk-vocabulary> <cfdict.u8> <hsk-sentences-audio/data/sentences.json>
npx cap sync          # Node 24 minimum
npx cap open ios      # Xcode (Mac obligatoire) → Product > Archive → TestFlight
npx cap open android  # Android Studio → Build > Generate Signed App Bundle (.aab)
```

Identifiant : `com.spiralia.cles214` · Nom affiché : **Pandao** (mascotte : Bao le panda) · Version 1.0 (build 1) · Android : minSdk 26, targetSdk 37.

## 2. Comptes

- Apple Developer Program : 99 $ US/an. Catégorie **Éducation**, classification 4+ (l'app vise maintenant ados et adultes : plus besoin de la catégorie Kids).
- Google Play Console : 25 $ US une fois. Public cible : 13 ans et plus.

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
- **Apple – Confidentialité de l'app** : Coordonnées (nom, courriel) et Contenu utilisateur (progression), liés à l'utilisateur, non utilisés pour le suivi. Fournir un compte de test aux examinateurs.
- **Google – Sécurité des données** : nom, courriel et activité dans l'app collectés pour la gestion du compte, non partagés, chiffrés en transit, suppression possible dans l'app.
- **Classification** : 4+ (Apple) / PEGI 3 – Tout public (Google).
- **Chiffrement export (Apple)** : non (`ITSAppUsesNonExemptEncryption = false` déjà réglé).

## 4. Fiche du store (FR)

**Nom** : Pandao – Apprendre le mandarin (FR) / Pandao – Learn Mandarin (EN)
**Sous-titre** (30 car.) : Du HSK 1 au HSK 6
**Description courte** (Google, 80 car.) : Apprends les 214 clés du chinois : écriture, prononciation, révisions.

**Description** :
Apprends le mandarin du HSK 1 au HSK 6 avec une méthode fondée sur la recherche : beaucoup d'écoute compréhensible, de la production orale et écrite, et des révisions au bon moment.

• 5 363 mots du HSK 3.0 (niveaux 1 à 6), en leçons courtes de 5 mots
• Chaque mot découvert dans une vraie phrase, avec le sens de chaque mot au toucher
• Plus de 4 000 phrases graduées à écouter : l'app choisit celles dont tu connais au moins 80 % des mots
• Construire des phrases, répéter après le modèle (shadowing), prononcer au micro avec correction du ton
• Les 214 clés des caractères : écriture au doigt et histoire de chaque clé
• Vraies voix enregistrées pour 4 305 mots et 4 354 phrases, utilisables hors ligne
• Application en français ou en anglais

• Un parcours de 18 unités et 54 leçons courtes
• L'animation de chaque trait, dans le bon ordre
• L'enfant écrit lui-même avec le doigt, et l'app corrige le tracé
• La vraie prononciation en mandarin, avec le pinyin
• La vérification de la prononciation au micro, avec des conseils pour corriger le ton et les sons
• L'histoire de chaque clé : des os oraculaires (il y a 3 000 ans) à l'écriture d'aujourd'hui
• Des révisions espacées : chaque clé revient au bon moment
• Une série quotidienne, des objectifs et des protections de série pour garder l'habitude
• Sans publicité, compte facultatif, progression synchronisée sur tous tes appareils

**Mots-clés (Apple, 100 car.)** : chinois,mandarin,HSK,caractères,hanzi,pinyin,vocabulaire,prononciation,écoute,langue

## 5. Captures d'écran à fournir

- iPhone 6,9" (1320 × 2868) et iPad 13" (2064 × 2752) si iPad supporté
- Android : téléphone 1080 × 1920 minimum + image de présentation 1024 × 500
Écrans conseillés : accueil (parcours), nouvelle clé animée, écriture au doigt, question d'écoute, écran de série.

## Comptes en ligne (Supabase, gratuit)

1. Crée un projet sur https://supabase.com.
2. SQL Editor : colle `supabase/schema.sql`, puis Run.
3. Project Settings > API : copie l'URL et la clé « anon public » dans `www/config.js`.
4. Authentication > URL Configuration : mets l'adresse de l'app comme Site URL.

Tant que `config.js` est vide, les comptes sont gardés sur l'appareil (mots de passe chiffrés avec PBKDF2).
