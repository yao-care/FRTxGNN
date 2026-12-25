---
layout: default
title: Bevacizumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 103
evidence_level: L5
indication_count: 10
monitor_inn: "bevacizumab"
predicted_indications: ["epiglottis neoplasm", "benign neoplasm of tongue", "tumor of testis and paratestis", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "cystic neoplasm", "nasal cavity inverting papilloma", "mesenchymoma", "schwannoma of jugular foramen"]
last_modified_at: 2026-12-25
description: "Bevacizumab : nouvelle indication prédite, Tumeur de l'épiglotte (epiglottis neoplasm) (niveau de preuve L5). En France, AMM dans la BDPM : 8 (valides : 8)"
---

# Bevacizumab
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **10** 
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

## Bévacizumab : anti-VEGF-A (anticorps monoclonal) → tumeur de l'épiglotte (epiglottis neoplasm)
{: .text-alpha }

## Résumé en Une Phrase

Le bévacizumab est un anticorps monoclonal qui neutralise le facteur de croissance de l'endothélium vasculaire A (VEGF-A) et qui est utilisé en oncologie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **tumeur de l'épiglotte (epiglottis neoplasm)**,
mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Tumeur de l'épiglotte (epiglottis neoplasm) |
| Score de Prédiction TxGNN | 0,9990 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 8 sur 8) |
| Nombre d'AMM | 8 (valides : 8) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Le bévacizumab neutralise le VEGF-A, un acteur central de l'angiogenèse tumorale. En limitant la formation de nouveaux vaisseaux, il peut freiner la croissance de tumeurs dépendantes de leur vascularisation. Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Bevacizumab (traduction non officielle) : « Les produits à base de bévacizumab se lient au VEGF et empêchent l'interaction du VEGF avec ses récepteurs (Flt-1 et KDR) à la surface des cellules endothéliales. L'interaction du VEGF avec ses récepteurs entraîne la prolifération des cellules endothéliales et la formation de nouveaux vaisseaux sanguins dans des modèles in vitro d'angiogenèse. » Texte original en anglais : "Bevacizumab products bind VEGF and prevent the interaction of VEGF to its receptors (Flt-1 and KDR) on the surface of endothelial cells. The interaction of VEGF with its receptors leads to endothelial cell proliferation and new blood vessel formation in in vitro models of angiogenesis." ([DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe), version du 2026-08-21 ; consulté le 2026-11-19).

Les tumeurs de la tête et du cou, dont la région de l'épiglotte, peuvent dépendre de l'angiogenèse, ce qui rend l'hypothèse biologiquement plausible. Cependant, aucun essai clinique ni aucune publication n'a été fourni pour cette indication précise. Le score élevé (0,9990) reste une prédiction du modèle et ne constitue pas une preuve clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Les données compilées recensent 8 AMM pour des spécialités contenant du bévacizumab seul (princeps et biosimilaires), toutes sous forme de solution à diluer pour perfusion. Le texte d'indication approuvée n'est pas renseigné dans ces données locales.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65303582 | AYBINTIO 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | SAMSUNG BIOEPIS NL (PAYS-BAS) | Active |
| 60391646 | AVASTIN 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | ROCHE REGISTRATION (ALLEMAGNE) | Active |
| 62051980 | VEGZELMA 25 mg/ml solution à diluer pour perfusion | Solution à diluer pour perfusion | CELLTRION HEALTHCARE HUNGARY (HONGRIE) | Active |
| 61409314 | MVASI 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | AMGEN TECHNOLOGY (IRELAND) | Active |
| 64586704 | ALYMSYS 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | MABXIENCE RESEARCH (ESPAGNE) | Active |
| 64224872 | ZIRABEV 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 67397826 | ABEVMY 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | BIOSIMILAR COLLABORATIONS IRELAND (IRLANDE) | Active |
| 65261005 | OYAVAS 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | STADA ARZNEIMITTEL AG | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-bevacizumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de AVASTIN 25 mg/ml, solution à diluer pour perfusion (code CIS 60391646), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Bevacizumab en association à une chimiothérapie à base de fluoropyrimidine, est indiqué chez les patients adultes atteints de cancer colorectal métastatique.
> Bevacizumab en association au paclitaxel, est indiqué en traitement de première ligne, chez des patients adultes atteints de cancer du sein métastatique. Pour une information complémentaire concernant le statut du récepteur 2 du facteur de croissance épidermique humain (HER2), référez-vous à la rubrique 5.1.

Source : [AVASTIN 25 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/avastin-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60391646 ; date d'AMM : 2005-01-12 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-bevacizumab-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (anticorps anti-VEGF-A), non cytotoxique conventionnel |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Veuillez consulter la notice |
| Protection de Manipulation | Veuillez consulter la notice et les réglementations locales de manipulation des médicaments antinéoplasiques |

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne figurent pas dans les données compilées ; veuillez consulter la notice pour ces informations.

**Interactions médicamenteuses** : 22 interactions ont été recensées. Les interactions de niveau majeur concernent :
- Déférisprone
- Samarium (153Sm) lexidronam
- Panitumumab
- Sunitinib
- Thalidomide

Les autres interactions sont de niveau modéré, notamment avec les bisphosphonates (acide alendronique, risédronique, étidronique, pamidronique, tiludronique, ibandronate), le filgrastim, le pegfilgrastim, le sargramostim, la palifermine, le strontium-89, le radium-223, le romosozumab, l'idélalisib et le phosphate de sodium monobasique (P32).

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction pour la tumeur de l'épiglotte repose uniquement sur le score du modèle (0,9990), sans essai clinique ni publication. Le niveau de preuve est L5 et ne permet pas d'aller plus loin pour l'instant.

**Pour avancer, les éléments suivants sont nécessaires :**
- Études cliniques ou publications portant directement sur la tumeur de l'épiglotte
- Données détaillées sur le mécanisme d'action
- Mises en garde et contre-indications issues de la notice (ANSM)
- Évaluation de la compatibilité des voies d'administration et de la pertinence par rapport aux indications existantes

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de AVASTIN 25 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [AVASTIN 25 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/avastin-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

