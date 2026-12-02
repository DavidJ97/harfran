# Comprendre l'accent — note de conception

Module de la phase 2 (« Comprendre le québécois »). Met en œuvre la méthode n° 10 (API québécois). Objectif : faire **entendre, voir et dire** ce qui sépare le français du Québec du français de référence, un contraste à la fois, en s'appuyant sur ce que l'apprenant sait déjà de sa langue.

Principe directeur : l'alphabet phonétique est un **outil**, pas la matière. On n'enseigne que la poignée de symboles qui débloquent les contrastes. On ne submerge personne d'API.

## 1. Les contrastes enseignés

Une carte = une différence. On commence par la plus marquante.

| # | Différence | Exemples (réf. → Québec) | Ce qu'on montre |
| --- | --- | --- | --- |
| 1 | **Affrication** du t/d devant i, u, y | *tu* [ty] → [t͡sy] · *dire* [diʁ] → [d͡zɪʁ] · *mardi*, *petit*, *dur* | t → « ts », d → « dz » |
| 2 | **Voyelles relâchées** en syllabe fermée | *petite* [pətit] → [pt͡sɪt] · *lune* → [lʏn] · *toute* → [tʊt] | i, u, ü deviennent ɪ, ʊ, ʏ |
| 3 | **Voyelles longues / diphtonguées** | *père* → [paɛ̯ʁ] · *fête* → [faɪ̯t] · *pâte* → [pɑːt] | la voyelle « glisse » |
| 4 | **Nasales** décalées | *pain*, *banc*, *bon* | position dans la bouche |
| 5 | **Registre et formes anciennes** | *moé/toé*, *icitte*, *chu* (je suis) | plus du vocabulaire que du son |

Le n° 5 recoupe le module « vraie langue » (`vrai.json`) : on y renvoie plutôt que de dupliquer.

## 2. Anatomie d'une carte

- Le mot, en grand.
- Deux boutons d'écoute : **🇫🇷 référence** et **⚜️ Québec**.
- Les deux transcriptions API, la **différence surlignée** (`d` → `d͡z`).
- Une phrase d'explication simple (« Au Québec, le *d* devant *i* ou *u* devient “dz”. »).
- Le micro, pour le dire soi-même (voir §4).
- Plus tard : « Dans ta langue » (voir §5).

## 3. La clé des sons (minimale)

On introduit seulement : **t͡s, d͡z, ɪ, ʏ, ʊ, ː**. Chaque symbole est présenté une fois, avec un son à écouter et un mot connu. Rien d'autre de l'API n'est exigé pour ce module.

## 4. L'écoute et la voix — honnête sur ce qui est possible

**Écoute.** La synthèse vocale du système a une voix `fr-CA` et une voix `fr-FR` : on joue le même mot dans les deux accents, gratuitement et hors ligne. **Limite** : la synthèse québécoise n'affrique pas toujours proprement. Donc pour la **série de base (~50 mots de contraste)**, on fait **enregistrer un natif québécois** ; la synthèse sert d'extension pour tout le reste du vocabulaire. Cela rejoint la relecture québécoise déjà prévue (chaîne de contenu).

**Voix (micro).** La reconnaissance vocale rend les **mots**, pas le détail phonétique : elle **ne peut pas** juger de façon fiable « as-tu bien affriqué ton t ». On ne promet donc **aucune correction automatique de l'accent** — ce serait malhonnête. Ce qu'on offre, et qui marche vraiment :
- **Shadowing** : écouter la voix native, puis répéter.
- **Auto-comparaison** : s'enregistrer et s'écouter **juste à côté** de la voix native (A/B).
- Option : afficher les deux formes d'onde pour repérer la durée et le rythme.

C'est modeste, mais c'est la bonne pédagogie : l'oreille se forme par l'écoute répétée et la comparaison, pas par une note.

## 5. La comparaison avec la langue de l'apprenant

Le meilleur point d'entrée est l'**affrication**, parce que beaucoup de langues la possèdent déjà :

| Son québécois | « Tu le fais déjà en… » |
| --- | --- |
| [d͡z] | italien *mezzo*, polonais *dzień*, japonais *kaze* (づ) |
| [t͡s] | mandarin *z/c* du pinyin, italien *pizza*, allemand *Zeit* |

Message : « ce son n'est pas étranger, tu le prononces déjà — il te reste à le placer ici ». On ajoute ces ancrages **langue par langue**, en commençant par les plus fréquentes du public (anglais, espagnol, arabe, pendjabi, hindi, mandarin, portugais), **pas toutes d'un coup**. Chaque ancrage est relu par un locuteur de cette langue.

## 6. Données

- Transcriptions : **ipa-dict** `fr_FR` + `fr_QC`, et **dohliam/qc-ipa** (expérimental → relecture québécoise obligatoire).
- Fichier du pack : `packs/qc/accent.json` — une entrée par mot de contraste.

```json
[
  {"id": "mardi", "mot": "mardi", "regle": 1,
   "api_ref": "maʁdi", "api_qc": "maʁd͡zi", "diff": "d→d͡z",
   "explique": "Le d devant i devient « dz ».",
   "audio_ref": "mardi.fr.mp3", "audio_qc": "mardi.qc.mp3",
   "ancres": {"it": "mezzo", "zh": "pinyin z"}}
]
```

`regle` renvoie au numéro du §1. `audio_qc` = enregistrement natif ; si absent, l'app retombe sur la synthèse `fr-CA`.

## 7. Où ça vit, ce qu'il reste à décider

- Écran « Comprendre le québécois » (phase 2), à côté de l'accent, des contractions et de la vraie langue.
- Dépend de la voix/micro lus dans `pack.json` (étape 7 du moteur).
- Lié à D-16 : l'interface peut rester en français standard ; **ici**, on compare justement les deux normes, c'est le contenu.
- À trancher : la liste exacte des ~50 mots de contraste (avec un enseignant), et l'ordre d'ajout des langues d'ancrage.
