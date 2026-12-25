---
layout: default
title: Larotrectinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 438
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "larotrectinib"
predicted_indications: ["multiple endocrine neoplasia", "HER2 positive breast carcinoma"]
description: "Larotrectinib : nouvelle indication prédite, Néoplasie endocrinienne multiple (multiple endocrine neoplasia) (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Larotrectinib
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **2** 
{: .fs-6 .fw-300 }

---

## Table des matières
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Rapport d'évaluation pharmaceutique

</div>

## Larotrectinib: Néoplasie endocrinienne multiple (multiple endocrine neoplasia)
{: .text-alpha }

## Résumé en Une Phrase

Larotrectinib est un inhibiteur sélectif des récepteurs TRK (NTRK1/2/3), commercialisé en France sous le nom VITRAKVI. Le modèle TxGNN prédit qu'il pourrait être efficace pour la **néoplasie endocrinienne multiple**, mais cette prédiction ne repose que sur **1 essai clinique indirect** (un essai « panier » non spécifique) et **2 publications** de portée limitée. Le lien mécanistique direct est faible.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Néoplasie endocrinienne multiple (multiple endocrine neoplasia) |
| Score de Prédiction TxGNN | 0.9924 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Larotrectinib (traduction non officielle) : « Le larotrectinib est un inhibiteur des récepteurs kinases de la tropomyosine (TRK), TRKA, TRKB et TRKC. Dans un large panel de tests sur enzymes purifiées, le larotrectinib a inhibé TRKA, TRKB et TRKC avec des valeurs de CI 50 comprises entre 5 et 11 nM. Une seule autre kinase, TNK2, a été inhibée à une concentration environ 100 fois plus élevée. » Texte original en anglais : "Larotrectinib is an inhibitor of the tropomyosin receptor kinases (TRK), TRKA, TRKB, and TRKC. In a broad panel of purified enzyme assays, larotrectinib inhibited TRKA, TRKB, and TRKC with IC 50 values between 5-11 nM. One other kinase TNK2 was inhibited at approximately 100-fold higher concentration." ([DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd), version du 2026-05-22 ; consulté le 2026-11-19). D'après les connaissances générales, larotrectinib est un inhibiteur sélectif de la tyrosine kinase TRK (NTRK1/2/3), qui agit sur les tumeurs porteuses d'une fusion du gène NTRK, indépendamment de leur localisation.

La néoplasie endocrinienne multiple de type 2 (NEM2) est due à des mutations germinales activatrices de **RET**. Ses tumeurs (carcinome médullaire de la thyroïde, phéochromocytome) dépendent de la voie RET et non de la voie TRK. Le lien mécanistique direct est donc **faible**.

Deux pistes de pertinence restent plausibles mais limitées : (a) de rares tumeurs endocriniennes avec fusion NTRK, relevant d'une logique « tumeur-agnostique » sans rapport avec le génotype de la NEM ; (b) d'éventuels mécanismes de contournement ou de résistance hors-cible dans les cancers dépendants de RET, évoqués dans la littérature de 2024. Le score élevé de TxGNN (0,9924) est une prédiction computationnelle du modèle TxGNN (apprentissage profond), qui peut refléter des similarités apprises entre maladies apparentées et ne remplace pas une validation biologique ou clinique.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Phase 2 | Actif, ne recrute plus | 6452 | Essai « panier » NCI-MATCH : traitement guidé par le profil génétique dans les tumeurs solides, lymphomes et myélomes avancés réfractaires, avec un bras NTRK utilisant larotrectinib. Non spécifique de la NEM ; preuve indirecte, bénéfice lié aux fusions NTRK et non au génotype RET. Résultats possiblement incomplets. |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31322645](https://pubmed.ncbi.nlm.nih.gov/31322645/) | 2019 | Revue | Endocrine Reviews | Traitements ciblés du cancer thyroïdien avancé : inhibiteurs de kinases, avec indications spécifiques de mutation. |
| [38438731](https://pubmed.ncbi.nlm.nih.gov/38438731/) | 2024 | Étude préclinique/mécanistique | NPJ Precision Oncology | Mécanismes de résistance hors-cible à l'inhibition sélective de RET (sélpercatinib) dans un carcinome médullaire de la thyroïde. |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64373909 | VITRAKVI 100 mg, gélule | Gélule | BAYER AG (ALLEMAGNE) | Active |
| 67022406 | VITRAKVI 25 mg, gélule | Gélule | BAYER AG (ALLEMAGNE) | Active |
| 65942815 | VITRAKVI 20 mg/mL, solution buvable | Solution buvable | BAYER AG (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-larotrectinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VITRAKVI 100 mg, gélule (code CIS 64373909), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> VITRAKVI est indiqué en monothérapie pour le traitement des patients adultes et pédiatriques atteints d’une tumeur solide présentant une fusion du gène NTRK (Neurotrophic Tyrosine Receptor Kinase),
> - ayant une maladie au stade localement avancé ou métastatique, ou pour laquelle une résection chirurgicale risquerait d’entraîner une morbidité sévère, et

Source : [VITRAKVI 100 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/vitrakvi-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 64373909 ; date d'AMM : 2019-09-19 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-larotrectinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de kinase TRK) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Veuillez consulter les mises en garde et précautions de la notice |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

---

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 427 interactions ont été identifiées. Parmi celles listées :
  - **Majeure** : clarithromycine.
  - **Modérées** : hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide, oméprazole, cimétidine, aprépitant, pioglitazone, saxagliptine, dolasétron, dronabinol, éliglustat, naldémédine, naltrexone, cisapride, clotrimazole.
  - **Mineure** : naloxégol.

Les mises en garde et contre-indications de la notice ne sont pas disponibles dans les données compilées ; veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le lien mécanistique entre l'inhibition de TRK et la NEM (dépendante de RET) est faible, et la seule preuve clinique est un essai « panier » indirect. Le score TxGNN élevé n'est pas étayé par des données cliniques.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action et sur les indications d'origine
- Mises en garde et contre-indications de la notice ANSM (étape bloquante pour le dépistage de sécurité)
- Données précliniques ou cliniques spécifiques à la NEM, ou identification de patients NEM porteurs d'une fusion NTRK
- Clarification du statut réglementaire en France

<!-- review:begin fr-lic-20261106-larotrectinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-larotrectinib-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VITRAKVI 100 mg, gélule est citée | Section sourcée ajoutée | [VITRAKVI 100 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/vitrakvi-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

