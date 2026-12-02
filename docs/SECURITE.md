# Sécurité — Harfran

Objectif : protéger les comptes et la progression, ne collecter que le strict nécessaire, et pouvoir le prouver (Loi 25, Apple, Google, organismes partenaires). Le volet légal est dans `docs/JURIDIQUE.md`.

## 1. Ce qu'on protège

| Donnée | Où | Sensibilité |
| --- | --- | --- |
| Courriel du compte | Supabase `auth.users` | Personnelle |
| Progression (`S`) | Appareil, Supabase `progress` | Faible, mais liée au compte |
| Voix au micro | Reconnaissance du système, **jamais enregistrée par Harfran** | Élevée |
| Signalements | Supabase `signalements` | Faible |
| Licences d'organismes (plus tard) | Supabase | Personnelle (nom de l'organisme, liste d'apprenants) |
| Paiements | Apple et Google | **Jamais chez nous** |

Particularité du public : des immigrants et des candidats à l'immigration. On ne demande **jamais** le statut d'immigration, le pays d'origine, le numéro de dossier ni aucune pièce d'identité.

## 2. Menaces et parades (STRIDE)

| Menace | Exemple | Parade |
| --- | --- | --- |
| **Usurpation** | Quelqu'un se connecte au compte d'un autre | Auth Supabase (lien magique ou mot de passe + confirmation courriel) ; limitation des tentatives |
| **Falsification** | Un utilisateur modifie la progression d'un autre | RLS `auth.uid() = user_id` sur toutes les tables |
| **Falsification** | Série ou ligue truquée en éditant `S` | Classements calculés côté serveur (fonction Postgres) au lot ligues ; la série locale n'a pas d'enjeu |
| **Répudiation** | « Je n'ai jamais acheté Plus » | Reçus des stores vérifiés côté serveur (D-11) |
| **Fuite** | Clé `service_role` publiée dans le repo | Jamais dans le repo ni dans l'app ; GitHub secret scanning activé |
| **Fuite** | Lecture de `signalements` par un tiers | RLS : lecture réservée au rôle `contenu` |
| **Déni de service** | Spam de signalements | 20 par jour par compte ; longueur ≤ 500 caractères |
| **Élévation de privilèges** | Appel direct de `delete_user()` pour un autre compte | Fonction limitée à `auth.uid()` ; `revoke` pour `anon` (déjà en place) |
| **Contenu injecté** | Texte de signalement affiché tel quel dans un outil d'administration | Toujours afficher en `textContent`, jamais en `innerHTML` |

## 3. Règles dans le code

- **Aucun secret dans le repo** : seule la clé anon de Supabase va dans l'app.
- **RLS activée sur chaque table**, avant même d'y mettre une ligne.
- **Pas d'`innerHTML` avec du texte venant d'un utilisateur ou du réseau.**
- **Tout le contenu est embarqué ou servi en HTTPS** depuis nos propres domaines (GitHub Pages, Supabase).
- **Pas de SDK d'analyse ni de pub** hors AdMob (D-09), et AdMob seulement après consentement.
- **Micro** : on transmet le texte reconnu, jamais l'audio.

## 4. Dépendances

| Règle | Comment |
| --- | --- |
| Licences permises | MIT, ISC, BSD, Apache-2.0, OFL (polices), CC0, CC BY, CC BY-SA (données). **Refusées** : GPL dans le code de l'app, licences « non commerciales » |
| Vérification | `npm audit` avant chaque version ; Dependabot activé sur le repo |
| Nouvelle dépendance | Ajoutée dans `docs/DECISIONS.md` si elle touche l'architecture ; licence notée dans les Crédits |
| Versions | `package-lock.json` commité ; mises à jour majeures testées sur iOS et Android |

## 5. Sauvegardes et reprise

- Supabase : sauvegarde quotidienne (incluse dès le plan Pro) ; **une restauration testée avant le lancement**.
- Le contenu (packs) vit dans Git : le repo est la sauvegarde.
- Si Supabase tombe : l'app continue hors ligne, la synchronisation reprend au retour.

## 6. Incident de confidentialité

1. Contenir (révoquer la clé, couper l'accès).
2. Noter dans le **registre des incidents** (date, données, personnes touchées, mesures).
3. Si risque de préjudice sérieux : aviser la **Commission d'accès à l'information** et les personnes touchées, avec diligence (Loi 25).
4. Corriger, puis ajouter une entrée dans `docs/LEARNINGS.md`.

## 7. Avant chaque version

- [ ] `npm audit` sans faille élevée ou critique
- [ ] RLS vérifiée sur toutes les tables (essai avec un deuxième compte)
- [ ] Aucun secret dans le diff (`git grep -i "service_role\|secret\|password"`)
- [ ] Suppression du compte testée de bout en bout
- [ ] Fiches de confidentialité Apple et Google à jour
- [ ] Build des stores fait avec `--protege` (voir §8)

## 8. Protection du code (anti-décompilation)

À retenir : une app Capacitor envoie tout son code sur l'appareil. **Aucune technique ne la rend indécompilable** ; on élève la barrière et on se donne de quoi prouver une copie. Le vrai rempart, c'est le contenu (unique, relu, daté par Git) et le droit d'auteur.

| Mesure | Ce que ça fait | Limite |
| --- | --- | --- |
| `build.py --pack <code> --protege` | Brouille le moteur : `selfDefending` (casse si on reformate), `debugProtection` (fige si on ouvre les outils de dev), chaînes en base64 | Ralentit un peu, grossit le fichier ; un expert déterminé lit quand même la logique |
| Filigrane | Signature cachée dans le code + marqueur lisible + `build-sig.txt` | Sert de preuve, n'empêche rien |
| Droit d'auteur + Git | Date et prouve la paternité du contenu | Recours légal, pas technique |

Règles :
- On développe et on publie en ligne sur la version **lisible** ; `--protege` seulement pour le build des stores.
- `--protege` est **désactivé par défaut** : sans lui, `www/` reste identique (test de non-régression).
- **Jamais** de piège qui attaque la machine de qui décompile : ce serait du code malveillant (D-15).
- Ne jamais compter sur le brouillage pour cacher un secret (clé, mot de passe) : un secret dans le code reste lisible même brouillé.
