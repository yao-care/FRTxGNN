---
layout: default
title: Fluvastatin
parent: Prédiction du modèle uniquement (L5)
nav_order: 343
evidence_level: L5
indication_count: 6
monitor_inn: "fluvastatin"
predicted_indications: ["HIV infectious disease", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "fibroma of prostate"]
last_modified_at: 2026-12-25
description: "Fluvastatin : nouvelle indication prédite, Infection par le VIH (niveau de preuve L5). Indication d'origine : Non précisée dans les textes d'AMM disponibles"
---

# Fluvastatin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Fluvastatine : De l'athérosclérose à l'infection par le VIH
{: .text-alpha }

## Résumé en Une Phrase

La fluvastatine est une statine, initialement utilisée contre les dyslipidémies et l'athérosclérose (relations enregistrées dans le graphe de connaissances).
Le modèle TxGNN prédit qu'elle pourrait être utile pour l'**infection par le VIH**, mais aucun essai clinique n'est enregistré et les **13 publications** retrouvées portent surtout sur la gestion des dyslipidémies et des interactions médicamenteuses chez les patients infectés par le VIH, et non sur un effet antiviral.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non précisée dans les textes d'AMM disponibles ; le graphe de connaissances enregistre l'athérosclérose, les troubles artériosclérotiques et l'hyperlipidémie familiale combinée |
| Nouvelle Indication Prédite | Infection par le VIH |
| Score de Prédiction TxGNN | 0,9988 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 12 sur 15) |
| Nombre d'AMM | 15 (valides : 12) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Fluvastatin (traduction non officielle) : « La fluvastatine est un inhibiteur compétitif de l'HMG-CoA réductase, l'enzyme limitante qui convertit le 3-hydroxy-3-méthylglutaryl-coenzyme A (HMG-CoA) en mévalonate, un précurseur du cholestérol. » Texte original en anglais : "Fluvastatin is a competitive inhibitor of HMG-CoA reductase, the rate limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) to mevalonate, a precursor of cholesterol." ([DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310), version du 2024-01-31 ; consulté le 2026-11-19). La fluvastatine fait partie de la classe des statines (inhibiteurs de l'HMG-CoA réductase), utilisées pour abaisser le cholestérol et prévenir les complications cardiovasculaires. Les scores de prédiction proviennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises par le modèle entre maladies apparentées, et non des preuves biologiques.

Les liens plausibles avec le VIH restent indirects : les statines ont des propriétés anti-inflammatoires et immunomodulatrices pouvant réduire des marqueurs d'activation immunitaire chez les patients traités, et un effet protecteur des podocytes a été observé dans un modèle murin de néphropathie associée au VIH. La fluvastatine est métabolisée par le CYP2C9 plutôt que le CYP3A4, d'où un risque d'interaction relativement faible avec les inhibiteurs de protéase.

Aucune donnée ne montre que la fluvastatine traite l'infection par le VIH elle-même. Les études concernent l'usage lipidique de la molécule chez des patients infectés. Le niveau de preuve est donc plafonné à L5 : aucune étude citée n'évalue la fluvastatine comme traitement de l'infection par le VIH.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [20118492](https://pubmed.ncbi.nlm.nih.gov/20118492/) | 2010 | ECR ouvert | J Antimicrob Chemother | Fluvastatine en adjuvant de l'interféron pégylé et de la ribavirine chez des patients co-infectés VIH/VHC (objectif : réplication du VHC) |
| [15293079](https://pubmed.ncbi.nlm.nih.gov/15293079/) | 2004 | Étude clinique | Infection | Comparaison fluvastatine/pravastatine pour les lipides chez des patients VIH sous traitement antirétroviral, interaction avec l'indinavir |
| [12351967](https://pubmed.ncbi.nlm.nih.gov/12351967/) | 2002 | Étude clinique | AIDS | Efficacité et tolérance de la fluvastatine chez des patients VIH hyperlipidémiques sous inhibiteurs de protéase |
| [33238713](https://pubmed.ncbi.nlm.nih.gov/33238713/) | 2021 | Cohorte | AIDS Res Hum Retroviruses | Effet des statines sur l'inflammation et l'activation immunitaire chez des personnes VIH sous traitement efficace |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Revue | Clin Pharmacokinet | Interactions entre statines et inhibiteurs de protéase antiviraux |
| [12660532](https://pubmed.ncbi.nlm.nih.gov/12660532/) | 2003 | Revue | AIDS | Statines et fibrates dans l'hyperlipidémie des patients VIH sous traitement antirétroviral |
| [19215577](https://pubmed.ncbi.nlm.nih.gov/19215577/) | 2009 | Étude pilote | J Viral Hepat | Effet de la fluvastatine sur la réplication du VHC chez des patients co-infectés VIH-VHC |
| [19188342](https://pubmed.ncbi.nlm.nih.gov/19188342/) | 2009 | Étude préclinique (souris) | Nephrol Dial Transplant | Protection des podocytes dans un modèle murin de néphropathie associée au VIH |
| [16868453](https://pubmed.ncbi.nlm.nih.gov/16868453/) | 2006 | Étude clinique (médicament différent) | AIDS | Ézétimibe vs fluvastatine 80 mg : baisse du LDL-cholestérol similaire (20 % vs 24 %) chez des patients VIH |
| [19838098](https://pubmed.ncbi.nlm.nih.gov/19838098/) | 2010 | ECR (autre statine) | AIDS | Rosuvastatine vs pravastatine chez des patients VIH dyslipidémiques sous inhibiteurs de protéase |

## Informations de Marché en France

La fluvastatine est commercialisée en France. Les textes d'indication ne sont pas renseignés dans les données compilées pour ces AMM. Sur les 15 AMM, le statut à jour de chacune figure dans l'Aperçu rapide et dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261112-fluvastatin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « 14 sont valides et 1 est annulée » D'après la BDPM (données du 2026-11-09), sur les 15 AMM de fluvastatine, 12 sont actives, 2 abrogées (62912304, 60958826) et 1 archivée (60679068). Mis à jour le 2026-12-01 : nombres et statuts d'AMM écrits en dur retirés ; l'état à jour figure dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261112-fluvastatin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60852004 | LESCOL L.P. 80 mg, comprimé pelliculé à libération prolongée | Comprimé pelliculé à libération prolongée | ETHYX PHARMACEUTICALS | Active |
| 66946962 | FLUVASTATINE BIOGARAN 40 mg, gélule | Gélule | BIOGARAN | Active |
| 66605982 | FLUVASTATINE CEVIDRA 20 mg, gélule | Gélule | DOUBLE-E PHARMA (IRLANDE) | Active |
| 68067589 | FLUVASTATINE SANDOZ LP 80 mg, comprimé pelliculé à libération prolongée | Comprimé pelliculé à libération prolongée | SANDOZ | Active |
| 62756595 | FLUVASTATINE SANDOZ 20 mg, gélule | Gélule | SANDOZ | Active |
| 63897780 | FLUVASTATINE BIOGARAN 20 mg, gélule | Gélule | BIOGARAN | Active |
| 62468632 | FLUVASTATINE VIATRIS 20 mg, gélule | Gélule | VIATRIS SANTE | Active |
| 65550846 | FLUVASTATINE CEVIDRA 40 mg, gélule | Gélule | DOUBLE-E PHARMA (IRLANDE) | Active |
| 60852253 | FLUVASTATINE VIATRIS 40 mg, gélule | Gélule | VIATRIS SANTE | Active |
| 64300843 | FLUVASTATINE SANDOZ 40 mg, gélule | Gélule | SANDOZ | Active |
| 61763366 | FLUVASTATINE ARROW 20 mg, gélule | Gélule | ARROW GENERIQUES | Active |
| 61940966 | FLUVASTATINE ARROW 40 mg, gélule | Gélule | ARROW GENERIQUES | Active |
| 62912304 | FLUVASTATINE ARROW L.P. 80 mg, comprimé pelliculé à libération prolongée | Comprimé pelliculé à libération prolongée | ARROW GENERIQUES | Abrogée |
| 60679068 | FLUVASTATINE ZENTIVA L.P. 80 mg, comprimé pelliculé à libération prolongée | Comprimé pelliculé à libération prolongée | ZENTIVA FRANCE | Archivée |
| 60958826 | FLUVASTATINE ACCORD LP 80 mg, comprimé pelliculé à libération prolongée | Comprimé pelliculé à libération prolongée | ACCORD HEALTHCARE FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-fluvastatin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LESCOL L.P. 80 mg, comprimé pelliculé à libération prolongée (code CIS 60852004), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Dyslipidémies
> Traitement des adultes présentant une hypercholestérolémie primaire ou une dyslipidémie mixte, en complément du régime alimentaire, lorsque la réponse au régime alimentaire et aux autres traitements non pharmacologiques (par exemple, activité physique, perte de poids) est inadéquate.

Source : [LESCOL L.P. 80 mg, comprimé pelliculé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60852004/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60852004 ; date d'AMM : 2001-02-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fluvastatin-1 -->

## Considérations de Sécurité

- **Contre-indications enregistrées dans le graphe de connaissances** (et non issues d'un texte de notice) : maladie du foie, maladie de la vésicule biliaire, myopathie, maladies musculaires, maladie du muscle squelettique, paralysie périodique familiale, troubles hypotensifs, abus/dépendance de substances, rhabdomyolyse, fasciite nodulaire, traumatisme.
- **Interactions médicamenteuses** : 159 interactions recensées. Parmi les interactions de niveau modéré : aprépitant, métronidazole, oxandrolone, naltrexone, natéglinide, nitisinone, rosuvastatine, simvastatine, tinidazole, glibenclamide, pectine. Plusieurs autres (calcitriol, doxycycline, cimétidine, acide acétylsalicylique, pantoprazole, etc.) sont de niveau non déterminé.
- Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose sur un score de modèle élevé, sans essai clinique ni étude évaluant la fluvastatine comme traitement de l'infection par le VIH. Les publications concernent la prise en charge des lipides, des interactions et des marqueurs inflammatoires. Les autres indications prédites (déficit en CETP, simien, félin, fibrome de la prostate, trouble neurodéveloppemental rare) n'ont aucune preuve et ne justifient pas d'avancer.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action et sur les mises en garde et contre-indications de la notice
- Études précliniques démontrant une activité antivirale ou immunomodulatrice pertinente dans le VIH
- Essais cliniques dont le critère principal porte sur la maladie VIH (réservoir viral, activation immunitaire, événements cliniques)
- Évaluation des interactions avec les antirétroviraux

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-01 | AMM valides : 14 → 12 (3 abrogées ou archivées) | Corrigé (révisé le 2026-12-01 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LESCOL L.P. 80 mg, comprimé pelliculé à libération prolongée est citée | Section sourcée ajoutée | [LESCOL L.P. 80 mg, comprimé pelliculé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60852004/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

