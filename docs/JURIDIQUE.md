# Juridique — Harfran

Liste de ce qu'il faut avoir avant le lancement. **Ce document n'est pas un avis juridique** : la politique de confidentialité et les conditions d'utilisation sont relues par un avocat ou une clinique juridique avant la sortie publique.

## 1. Documents à publier

| Document | Où | État |
| --- | --- | --- |
| Politique de confidentialité | `docs/confidentialite.html` → GitHub Pages | Copie de Pandao : **à réécrire pour Harfran** |
| Conditions d'utilisation | `docs/conditions.html` | À écrire |
| Crédits et licences | Écran Crédits dans l'app | Généré depuis `pack.json > credits` |
| Contact du responsable de la protection des renseignements personnels | Politique + fiche des stores | À nommer |

Une politique générique qui ne décrit pas ce que fait vraiment l'app est pire que rien : elle doit nommer **nos** données, **nos** fournisseurs et **nos** usages.

## 2. Loi 25 (Québec)

| Obligation | Pour Harfran |
| --- | --- |
| Responsable de la protection des renseignements personnels | Par défaut la personne la plus haute de l'entreprise (Spiralia) ; titre et coordonnées publiés |
| Politique en termes simples | Français d'abord, puis chaque langue d'interface |
| Confidentialité par défaut | Pubs non personnalisées et rappels désactivés tant que l'utilisateur ne les active pas |
| Consentement clair, pour chaque usage | Compte, rappels, pub personnalisée : demandés séparément |
| Moins de 14 ans | Consentement d'un parent → l'app vise **14 ans et plus** (choix plus simple) |
| Évaluation des facteurs relatifs à la vie privée (EFVP) | Avant de lancer le système, et avant de communiquer des données hors du Québec (serveurs Supabase, Google) |
| Hébergement | Projet Supabase en **région Canada** ; l'EFVP couvre quand même le transfert hors Québec |
| Registre des incidents | Voir `docs/SECURITE.md` §6 |
| Droits des personnes | Accès, rectification, suppression (bouton « Supprimer mon compte »), portabilité (export JSON de la progression) |

## 3. Fournisseurs à nommer dans la politique

| Fournisseur | Données | Pourquoi |
| --- | --- | --- |
| Supabase | Courriel, progression | Compte et synchronisation |
| Apple, Google | Achats, reconnaissance vocale, synthèse vocale | Paiements, micro, voix |
| Google AdMob | Identifiant publicitaire (si consentement) | Pubs récompensées |

## 4. Stores

| Exigence | Action |
| --- | --- |
| Suppression du compte dans l'app | Déjà en place (`delete_user()`) |
| Fiches de confidentialité (Apple « Confidentialité de l'app », Google « Sécurité des données ») | Remplir selon le tableau §3 |
| App Tracking Transparency (iOS) | Avant toute pub personnalisée |
| Consentement pubs (Google UMP) | Avant toute pub |
| Classification d'âge | **Langage grossier présent** (module sacres) : déclarer « grossièretés peu fréquentes » ; sacres masqués par défaut, avec un réglage pour les afficher |
| Achats intégrés | Plus, Famille, TCF Québec passent par Apple et Google (D-11) |

## 5. Contenu et licences

| Source | Licence | Obligation |
| --- | --- | --- |
| FrequencyWords (fr_50k) | CC BY-SA 4.0 | Attribution ; **une liste dérivée (`mots.json`) reste sous CC BY-SA** |
| Lexique 3 | CC BY-SA 4.0 | Attribution, partage à l'identique |
| ipa-dict, dohliam/qc-ipa | MIT | Mention de la licence |
| Tatoeba | CC BY 2.0 FR | Attribution de chaque phrase reprise |
| Common Voice | CC0 | Aucune, mais on crédite quand même |
| Wiktionnaire | CC BY-SA | Attribution, partage à l'identique |
| Polices Noto | OFL | Mention de la licence |

Le code de l'app peut rester fermé ; seules les **données** dérivées de sources CC BY-SA doivent être partagées sous la même licence.

## 6. Marque et nom

- Vérifier « Harfran » dans la base des marques de commerce canadiennes (OPIC) et sur les stores avant le lancement.
- Armand et Lyne : dessins originaux ; garder les fichiers sources et la preuve de leur date.
- Pas de logo, drapeau ou symbole officiel du gouvernement du Québec sans autorisation ; le fleurdelisé peut apparaître dans le contenu culturel, pas comme logo de l'app.

## 7. Langue française

L'app est en français par défaut au Québec (Charte de la langue française). Les autres langues d'interface s'ajoutent au français, elles ne le remplacent pas.

## 8. Subventions et partenaires

- Les programmes passent par un **OBNL partenaire** : entente écrite (qui possède le contenu financé, qui le maintient, quelles données l'OBNL reçoit).
- Les organismes et employeurs ne reçoivent que des **chiffres agrégés** (heures, paliers) sauf accord écrit de l'apprenant.
