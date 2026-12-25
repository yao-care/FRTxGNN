---
layout: default
title: Dimenhydrinate
parent: Prédiction du modèle uniquement (L5)
nav_order: 246
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "DIMENHYDRINATE"
predicted_indications: ["allergic urticaria", "cold urticaria"]
description: "Dimenhydrinate : nouvelle indication prédite, Urticaire allergique (allergic urticaria) (niveau de preuve L5). En France, AMM dans la BDPM : 4 (valides : 4)"
---

# Dimenhydrinate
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

## Dimenhydrinate: Urticaire allergique (allergic urticaria)
{: .text-alpha }

## Résumé en Une Phrase

Le dimenhydrinate est un sel de diphénhydramine (antihistaminique H1 de première génération) et de 8-chlorothéophylline, initialement utilisé contre le vertige d'origine centrale et le mal des transports.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**urticaire allergique**, mais aucun essai clinique n'est enregistré et une seule publication (une étude pharmacocinétique chez le chien, sans critère d'efficacité) est associée à cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Urticaire allergique (allergic urticaria) |
| Score de Prédiction TxGNN | 0.9974 |
| Niveau de Preuve | L5 (prédiction du modèle, aucune étude d'efficacité réelle) |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

> Remarque : le niveau L4 figurait dans l'évaluation initiale des données. Il est ramené ici à L5, car l'unique publication est une étude pharmacocinétique vétérinaire sans critère d'efficacité, et non une étude de mécanisme ou préclinique d'efficacité.

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Dimenhydrinate (traduction non officielle) : « Bien que le mode d'action précis du dimenhydrinate ne soit pas connu, il exerce une action dépressive sur la fonction labyrinthique hyperstimulée. » Texte original en anglais : "While the precise mode of action of dimenhydrinate is not known, it has a depressant action on hyperstimulated labyrinthine function." ([DailyMed: dimenhydrinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc71539e-1a33-4709-8a24-c2894e8dbc1c), version du 2025-01-15 ; consulté le 2026-11-19). Sur la base des informations connues, le dimenhydrinate est un sel de diphénhydramine, antihistaminique H1 de première génération, et de 8-chlorothéophylline. Son efficacité dans le mal des transports et le vertige est établie, et mécanistiquement il pourrait être applicable à l'urticaire.

L'urticaire est une affection médiée par la libération d'histamine par les mastocytes. Le blocage des récepteurs H1 par la fraction diphénhydramine est donc un mécanisme plausible et bien connu, et les antihistaminiques de première génération ont été employés cliniquement dans cette situation. Le score TxGNN très élevé est cohérent avec ce raisonnement fondé sur la classe pharmacologique, mais il reste une prédiction.

Il faut toutefois nuancer : les recommandations actuelles privilégient les antihistaminiques H1 de seconde génération, non sédatifs. Un agent sédatif de première génération apporte peu d'avantage, et le statut commercial limite l'intérêt pratique d'un développement.

<!-- review:begin fr-lic-20261106-dimenhydrinate-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Un agent sédatif de première génération apporte peu d'avantage, et le statut commercial (AMM toutes annulées) limite l'intérêt pratique d'un développement. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dimenhydrinate-1 -->

La seconde prédiction, l'**urticaire au froid** (score 0,9924), repose sur la même logique mécanistique mais ne dispose d'aucun essai ni d'aucune publication. Elle reste au niveau L5 avec une décision Hold.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [30779257](https://pubmed.ncbi.nlm.nih.gov/30779257/) | 2019 | Étude pharmacocinétique (étude pilote chez le chien) | Veterinary Dermatology | Compare la pharmacocinétique de la diphénhydramine après administration orale et intraveineuse, et après administration orale de dimenhydrinate. Le dimenhydrinate aurait une meilleure absorption orale de la diphénhydramine. Aucun critère d'efficacité clinique ; l'effet sur la formation de papules induites par l'histamine est évalué de façon pharmacodynamique. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69806008 | NAUSICALM 15,7 mg ENFANTS, sirop en sachet | Sirop | BROTHIER | Active |
| 63137902 | NAUSICALM, sirop | Sirop | BROTHIER | Active |
| 60173964 | NAUSICALM ADULTES 50 mg, gélule | Gélule | BROTHIER | Active |
| 68461541 | MERCALM, comprimé pelliculé sécable | Comprimé pelliculé sécable | LABORATOIRES MAJORELLE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-dimenhydrinate-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NAUSICALM ADULTES 50 mg, gélule (code CIS 60173964), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement symptomatique de courte durée des nausées et des vomissements non accompagnés de fièvre.
> · Prévention et traitement du mal des transports.

Source : [NAUSICALM ADULTES 50 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60173964/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60173964 ; date d'AMM : 1984-12-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dimenhydrinate-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, ne provenant pas du texte de la notice) : hypertension, maladie hépatique, maladie de la vésicule biliaire, thrombopénie, hyperglycémie, diabète et acidocérose diabétique, ulcère gastroduodénal, hypertrophie bénigne de la prostate, obstruction du col vésical, hypotension, goutte, abus/dépendance à des substances, troubles de la coagulation, syndromes coronariens aigus, maladie coronarienne et infarctus du myocarde, hémoglobinopathie, hypertension oculaire et glaucome à angle fermé, sténose du pylore, hyperthyroïdie (maladie de Basedow, thyrotoxicose), hypophosphatémie.
- **Interactions médicamenteuses** : 67 interactions recensées. Les plus importantes :
  - **Majeures** : chlorure de potassium, citrate de potassium.
  - **Modérées** (surtout cumul d'effets anticholinergiques ou dépresseurs) : atropine, scopolamine, hyoscyamine, glycopyrronium, dicyclomine, clidinium, trospium, propanthéline, méthscopolamine, mépenzolate, morphine, opium, lopéramide, métoclopramide, nabilone, éluxadoline, prucalopride.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles dans les données compilées ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Aucune preuve clinique directe ne soutient l'usage du dimenhydrinate dans l'urticaire : aucun essai, et une seule étude pharmacocinétique vétérinaire. Les alternatives de seconde génération sont préférées. Le médicament est commercialisé en France, avec 4 AMM valides sur 4.

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications officielles de la notice ANSM (information bloquante pour le criblage de sécurité)
- Les données sur le mécanisme d'action (DrugBank)
- Des preuves cliniques directes (essais ou études observationnelles) dans l'urticaire
- Une comparaison avec les antihistaminiques H1 de seconde génération
- Une évaluation de la faisabilité réglementaire, compte tenu de l'absence d'AMM valide

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM toutes annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: dimenhydrinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc71539e-1a33-4709-8a24-c2894e8dbc1c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NAUSICALM ADULTES 50 mg, gélule est citée | Section sourcée ajoutée | [NAUSICALM ADULTES 50 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60173964/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

