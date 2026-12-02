# Budget et coût total, année 1 — Harfran

Montants en dollars canadiens. Les frais fixes (stores, Supabase) sont les tarifs publics ; **les montants de contenu et de services sont des estimations à remplacer par de vraies soumissions**. Le développement est fait par le porteur avec l'IA : son temps n'est pas compté ici, mais il est suivi en heures (dernière colonne du §4) pour les demandes de subvention.

## 1. Frais fixes

| Poste | Coût | Quand |
| --- | --- | --- |
| Apple Developer Program | 99 $ US/an (≈ 140 $) | Avant TestFlight |
| Google Play Console | 25 $ US une fois (≈ 35 $) | Avant le test fermé |
| Supabase | 0 $ (gratuit) → 25 $ US/mois (≈ 35 $) en Pro | Pro au lancement (sauvegardes) |
| Nom de domaine | ≈ 20 $/an | Avant le lancement |
| GitHub, GitHub Pages | 0 $ | Déjà |
| **Total fixe, année 1** | **≈ 600 $** | (Pro pendant 12 mois) |

## 2. Contenu (le plus gros poste)

| Poste | Hypothèse | Estimation |
| --- | --- | --- |
| Relecture native du pack `qc` (600 mots, 10 textes, Mon histoire, culture) | ≈ 40 h à 30 $/h | 1 200 $ |
| Relecture québécoise de l'API `fr_QC` et du module québécois | ≈ 20 h à 30 $/h | 600 $ |
| Traduction pro des libellés + 3 textes par langue d'interface | ≈ 6 000 mots × 0,20–0,30 $/mot × 7 langues | 8 400 – 12 600 $ |
| Voix natives (textes, Mon histoire) | Common Voice d'abord (0 $), puis voix payées | 0 – 2 000 $ |
| Relecture pédagogique par un enseignant de francisation | ≈ 15 h à 50 $/h | 750 $ |
| **Total contenu** | | **≈ 11 000 – 17 000 $** |

Sans subvention : on commence par l'anglais et l'espagnol (≈ 2 800 – 4 000 $), les autres langues suivent le financement.

## 3. Design, jeux, juridique

| Poste | Estimation |
| --- | --- |
| Modèles 3D d'Armand et Lyne (rig compatible Mixamo) | 500 – 2 000 $ (ou modèles libres + retouches : 0 $) |
| Icône, captures des stores | 0 $ (fait maison) |
| Relecture juridique (politique, conditions, EFVP) | 0 $ en clinique juridique · 1 000 – 3 000 $ en cabinet |
| Recherche de marque « Harfran » | 0 $ (recherche soi-même) · ≈ 450 $ de dépôt si on enregistre |
| **Total** | **≈ 500 – 5 500 $** |

## 4. Récapitulatif année 1

| Scénario | Total | Contenu |
| --- | --- | --- |
| **Minimal** (sans subvention) | **≈ 5 000 $** | Pack `qc`, anglais + espagnol, Common Voice, clinique juridique |
| **Avec subvention** | **≈ 25 000 $** | 7 langues d'interface, voix natives, modèles 3D, cabinet |

Repère : 30 à 40 % du budget d'une app va souvent à autre chose que le code (contenu, juridique, stores). Ici c'est plus : le contenu est le produit.

## 5. Revenus : ce que les stores prennent

| Source | Prix | Net pour Spiralia |
| --- | --- | --- |
| Plus annuel | 52 $ | ≈ 44 $ (commission de 15 % : programmes petites entreprises d'Apple et de Google, moins de 1 M$ US/an) |
| Plus mensuel | 9,99 $ | ≈ 8,49 $ |
| Famille | 104 $/an | ≈ 88 $ |
| TCF Québec | 39 $ unique | ≈ 33 $ |
| Organismes | 26 $/pers./an, minimum 20 | 26 $ si vendu hors store (D-12) |
| Employeurs | 52 $/employé/an | 52 $ si vendu hors store |

Seuil : **≈ 120 abonnés Plus annuels** couvrent le scénario minimal (5 000 $ ÷ 44 $) ; **≈ 570** le scénario avec subvention sans compter la subvention.

## 6. Durée

| Étape | Durée (cahier des charges) |
| --- | --- |
| Phase 1 : moteur + packs, pack `qc` minimal | ≈ 12 jours |
| Version minimale à tester | 2 semaines avec 10 à 20 testeurs |
| Phase 2 jusqu'au lancement | 3 – 4 semaines |
| **Lancement** | **≈ 2 mois de travail** après le début de la phase 1 |

Une estimation par ligne est toujours optimiste : on ajoute 30 % de marge à chaque durée.
