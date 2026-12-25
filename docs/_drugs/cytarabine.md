---
layout: default
title: Cytarabine
parent: Preuves modérées (L3-L4)
nav_order: 206
evidence_level: L4
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "CYTARABINE"
predicted_indications: ["small cell lung carcinoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "upper aerodigestive tract neoplasm", "ganglioneuroblastoma (disease)", "vertebral anomalies and variable endocrine and T-cell dysfunction", "retroperitoneal neoplasm", "neuroblastoma"]
description: "Cytarabine : nouvelle indication prédite, Small cell lung carcinoma (niveau de preuve L4). En France, AMM dans la BDPM : 12 (valides : 10)"
---

# Cytarabine
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **9** 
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

## Cytarabine: Small cell lung carcinoma
{: .text-alpha }

## Résumé en Une Phrase

La cytarabine est un analogue nucléosidique pyrimidique, initialement utilisé pour le traitement des leucémies aiguës (lymphoblastiques et myéloïdes).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **carcinome pulmonaire à petites cellules**, mais **aucun essai clinique** n'est enregistré pour cette indication et la littérature recensée ne contient **aucune donnée clinique spécifique** à celle-ci (les travaux retrouvés concernent surtout le cancer bronchique non à petites cellules).

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Small cell lung carcinoma |
| Score de Prédiction TxGNN | 0.9978 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : 10 sur 12) |
| Nombre d'AMM | 12 (valides : 10) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cytarabine (traduction non officielle) : « Bien que le mécanisme d'action ne soit pas entièrement élucidé, il semble que la cytarabine agisse par inhibition de l'ADN polymérase. Une incorporation limitée, mais significative, de la cytarabine dans l'ADN et l'ARN a également été rapportée. » Texte original en anglais : "Although the mechanism of action is not completely understood, it appears that cytarabine acts through the inhibition of DNA polymerase. A limited, but significant, incorporation of cytarabine into both DNA and RNA has also been reported." ([DailyMed: cytarabine prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3a8c0e9-19ed-49b7-8464-11e8806f47fd), version du 2026-10-19 ; consulté le 2026-11-19). Sur la base des informations connues, la cytarabine est un analogue nucléosidique pyrimidique qui inhibe la synthèse de l'ADN des cellules en prolifération. Son efficacité dans les leucémies aiguës est établie, et mécanistiquement elle pourrait être applicable à des tumeurs à croissance rapide comme le carcinome pulmonaire à petites cellules.

Cependant, ce raisonnement reste théorique. La littérature retrouvée porte principalement sur le cancer bronchique non à petites cellules (anciens essais de phase II associant cytarabine et cisplatine, avec un taux de réponse global d'environ 14 à 18 %) et sur d'autres antimétabolites (gemcitabine, décitabine, pémétrexed, topotécan). Une publication de 1987 sur la cytarabine à haute dose dans le cancer à petites cellules est identifiée, mais son résumé n'est pas disponible. Le score élevé de TxGNN est une prédiction computationnelle uniquement.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Sélection des publications les plus pertinentes parmi celles recensées (aucune n'est un essai randomisé portant sur le carcinome à petites cellules) :

<!-- review:begin fr-lic-20261106-cytarabine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Ces 5 AMM sont annulées, comme les 6 autres (11 au total, y compris VYXEOS LIPOSOMAL, CYTARABINE KABI, CYTARABINE ACCORD 100 mg/ml, ARACYTINE 2 g et deux autres présentations CYTARABINE SANDOZ). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cytarabine-1 -->

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [3030547](https://pubmed.ncbi.nlm.nih.gov/3030547/) | 1987 | Non classé | Cancer Treat Rep | Cytarabine à haute dose dans le cancer pulmonaire à petites cellules ; résumé non disponible |
| [2156598](https://pubmed.ncbi.nlm.nih.gov/2156598/) | 1990 | Phase II (CBNPC) | Cancer | Cytarabine 3 g/m² + cisplatine, 37 patients : réponse globale 14 %, myélosuppression de grade IV chez 32 % |
| [2157307](https://pubmed.ncbi.nlm.nih.gov/2157307/) | 1990 | Phase II (CBNPC) | Tumori | Cisplatine, vindésine et cytarabine, 32 patients : réponses limitées (environ 18 %) |
| [2158614](https://pubmed.ncbi.nlm.nih.gov/2158614/) | 1990 | Phase II randomisée (CBNPC) | Med Pediatr Oncol | Cisplatine-cytarabine vs cisplatine-vinblastine chez 151 patients (CALGB) |
| [2820740](https://pubmed.ncbi.nlm.nih.gov/2820740/) | 1987 | Étude pilote (CBNPC) | Eur J Cancer Clin Oncol | Association cisplatine et cytarabine dans le CBNPC avancé ; résumé non disponible |
| [1332622](https://pubmed.ncbi.nlm.nih.gov/1332622/) | 1992 | Revue | Gan To Kagaku Ryoho | Gemcitabine et DMDC, apparentés à la cytarabine, que les tumeurs solides tolèrent souvent sans y être sensibles |
| [1360876](https://pubmed.ncbi.nlm.nih.gov/1360876/) | 1992 | Étude in vitro | Cancer Chemother Pharmacol | Profils de sensibilité de lignées cellulaires de cancer à petites cellules (doxorubicine, étoposide, vincristine) |
| [28223673](https://pubmed.ncbi.nlm.nih.gov/28223673/) | 2017 | Cas clinique | Gan To Kagaku Ryoho | Carcinose méningée d'un cancer à petites cellules traitée par approche multidisciplinaire |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64762878 | CYTARABINE SANDOZ 100 mg/ml, solution injectable | Solution injectable | SANDOZ | Active |
| 69737206 | ARACYTINE 500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PFIZER HOLDING FRANCE | Active |
| 63625385 | CYTARABINE ACCORD 20 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 61517592 | ARACYTINE 100 mg, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | PFIZER HOLDING FRANCE | Active |
| 60375001 | ARACYTINE 1 g, poudre pour solution pour perfusion (I.V.) | Poudre pour solution pour perfusion | PFIZER HOLDING FRANCE | Active |
| 66523859 | ARACYTINE 2 g, poudre pour solution pour perfusion (I.V.) | Poudre pour solution pour perfusion | PFIZER HOLDING FRANCE | Active |
| 63318475 | CYTARABINE ACCORD 100 mg/ml, solution injectable ou pour perfusion | Solution pour préparation injectable ou pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 67938406 | CYTARABINE SANDOZ 20 mg/ml, solution injectable | Solution injectable | SANDOZ | Active |
| 69140809 | CYTARABINE SANDOZ 50 mg/ml, solution injectable | Solution injectable | SANDOZ | Active |
| 63280448 | VYXEOS LIPOSOMAL 44 mg/100 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | JAZZ PHARMACEUTICALS IRELAND LIMITED (IRLANDE) | Active |
| 69333402 | CYTARABINE KABI 100 mg/ml, solution injectable ou pour perfusion | Solution pour injection ou pour perfusion | FRESENIUS KABI FRANCE | Archivée |
| 60369984 | CYTARABINE EG 50 mg/ml, solution injectable | Solution injectable | EG LABO - LABORATOIRES EUROGENERICS | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-cytarabine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ARACYTINE 1 g, poudre pour solution pour perfusion (I.V.) (code CIS 60375001), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Leucémies aiguës myéloblastiques notamment en rechute.
> · Leucémies aiguës myéloblastiques dites réfractaires (rechutant en cours de traitement).
> · Leucémies aiguës lymphoblastiques en rechute, et leucémies secondaires.

Source : [ARACYTINE 1 g, poudre pour solution pour perfusion (I.V.) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60375001/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60375001 ; date d'AMM : 1987-09-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cytarabine-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (antimétabolite, analogue nucléosidique pyrimidique) |
| Risque de Myélosuppression | Élevé : une étude de phase II à haute dose avec cisplatine a rapporté une myélosuppression de grade IV chez 32 % des patients et de grade III chez 14 %, avec 4 décès sous traitement |
| Classification d'Émétogénicité | Modérée (nausées et vomissements rapportés dans la littérature ; classification non issue des données compilées) |
| Éléments de Surveillance | NFS avec formule, fonction hépatique et rénale |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques |

---

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, non issues de la notice) : maladie rénale, maladie hépatique, pancréatite, maladie de la vésicule biliaire, thrombopénie, leucopénie, neutropénie et agranulocytose (y compris les neutropénies congénitales), anémie, neuropathie périphérique, œdème pulmonaire, maladie diarrhéique, entérocolite nécrosante, infections fongiques.
- **Interactions médicamenteuses** (100 interactions recensées) : modérée avec la naltrexone ; mineure avec la lévofloxacine ; les autres, de niveau non précisé, concernent notamment la morphine, la metformine, la prednisone, la vancomycine, l'oméprazole et le pantoprazole.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles : veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves se limitent à une prédiction du modèle, sans essai clinique ni donnée clinique spécifique au carcinome à petites cellules. Les données disponibles concernent le cancer non à petites cellules, avec des réponses modestes et une toxicité hématologique importante.

**Pour avancer, les éléments suivants sont nécessaires :**
- Examiner le résumé et les résultats de l'étude de 1987 sur la cytarabine à haute dose dans le cancer à petites cellules
- Données précliniques ou cliniques spécifiques à la cytarabine dans le carcinome à petites cellules
- Données sur le mécanisme d'action
- Mises en garde et contre-indications officielles de la notice ANSM
- Vérification de la disponibilité commerciale actuelle d'une formulation en France

---

### Note sur les autres indications prédites

Parmi les autres indications examinées, aucune n'atteint un niveau de preuve supérieur à L4, à l'exception de la neuroblastome (L3, recommandation « question de recherche ») : elle repose sur des données précliniques in vitro (par exemple le priming par la CPEC pour la toxicité de la cytarabine) et sur trois essais précoces dont le lien avec la cytarabine n'est pas confirmé. Le lymphome pulmonaire primitif (L4) repose sur des données indirectes issues de lymphomes du système nerveux central. Les autres indications (adénocarcinome fœtal bien différencié du poumon, blastome pulmonaire, ganglioneuroblastome, syndrome malformatif vertébral avec dysfonction endocrinienne et des lymphocytes T) ne reposent que sur la prédiction du modèle (L5).

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Ces 5 AMM sont annulées, comme les 6 autres (11 au total, y compris VYXEOS LIPOSOMAL, CYTARABINE KABI, CYTARABINE ACCORD 100 mg/ml, ARACYTIN » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: cytarabine prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3a8c0e9-19ed-49b7-8464-11e8806f47fd) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ARACYTINE 1 g, poudre pour solution pour perfusion (I.V.) est citée | Section sourcée ajoutée | [ARACYTINE 1 g, poudre pour solution pour perfusion (I.V.) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60375001/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

