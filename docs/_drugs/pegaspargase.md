---
layout: default
title: Pegaspargase
parent: Prédiction du modèle uniquement (L5)
nav_order: 582
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "pegaspargase"
predicted_indications: ["pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "follicular lymphoma", "methylcobalamin deficiency type cblE", "lymphoid neoplasm", "Hodgkins lymphoma", "blast phase chronic myelogenous leukemia, BCR-ABL1 positive"]
description: "Pegaspargase : nouvelle indication prédite, Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma (niveau de preuve L5). Indication d'origine : Non renseignée dans les données lo…"
---

# Pegaspargase
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Pegaspargase: Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma
{: .text-alpha }

## Résumé en Une Phrase

Pegaspargase est une forme pégylée de la L-asparaginase, initialement utilisée pour traiter la leucémie lymphoblastique aiguë (LAL).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **lymphome/leucémie lymphoblastique à précurseurs**, une entité très proche de l'indication d'origine, avec **35 essais cliniques** et **19 publications** soutenant actuellement cette direction.
Il s'agit en pratique d'une indication déjà établie ou très voisine, et non d'un repositionnement au sens strict.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma |
| Score de Prédiction TxGNN | 0.9995 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Pegaspargase (traduction non officielle) : « La L-asparaginase est une enzyme qui catalyse la conversion de l'acide aminé L-asparagine en acide aspartique et en ammoniac. On pense que l'effet pharmacologique d'ONCASPAR repose sur la destruction des cellules leucémiques due à la déplétion de l'asparagine plasmatique. » Texte original en anglais : "L-asparaginase is an enzyme that catalyzes the conversion of the amino acid L-asparagine into aspartic acid and ammonia. The pharmacological effect of ONCASPAR is thought to be based on the killing of leukemic cells due to depletion of plasma asparagine." ([DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce), version du 2024-10-07 ; consulté le 2026-11-19). Sur la base des informations connues, pegaspargase est une L-asparaginase d'*Escherichia coli* conjuguée au polyéthylène glycol. Elle dégrade l'asparagine circulante. Les lymphoblastes expriment peu d'asparagine synthétase et dépendent de l'asparagine extérieure : sa déplétion bloque la synthèse protéique et induit l'apoptose.

C'est le même mécanisme que celui de l'indication d'origine (LAL). Le lymphome et la leucémie lymphoblastiques à précurseurs sont deux expressions d'une même maladie. Les protocoles de LAL sont d'ailleurs appliqués au lymphome lymphoblastique.

## Preuves d'Essais Cliniques

Les 35 essais sont rattachés à cette prédiction ; les plus pertinents sont listés ci-dessous. Dans la plupart, la pegaspargase est un composant du schéma de chimiothérapie et non la variable testée.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00967057](https://clinicaltrials.gov/study/NCT00967057) | Phase 3 | Terminé | 470 | ALLR3 : chimiothérapie de la LAL en rechute ou réfractaire de l'enfant, avec une base contenant de l'asparaginase |
| [NCT00103285](https://clinicaltrials.gov/study/NCT00103285) | Phase 3 | Terminé | 5377 | Comparaison de schémas de chimiothérapie dans la LAL B à précurseurs de risque standard |
| [NCT00905034](https://clinicaltrials.gov/study/NCT00905034) | Phase 2 | Terminé | 37 | Schéma MOAD (méthotrexate, vincristine, L-asparaginase pégylée, dexaméthasone) dans la LAL en rechute |
| [NCT00890656](https://clinicaltrials.gov/study/NCT00890656) | Phase 2 | Terminé | 90 | Hyper-CVAD augmenté en rattrapage de la LAL |
| [NCT01005914](https://clinicaltrials.gov/study/NCT01005914) | Phase 2 | Arrêté | 11 | Ajout de PEG-asparaginase à l'hyper-CVAD dans la LAL de l'adulte nouvellement diagnostiquée |
| [NCT02003222](https://clinicaltrials.gov/study/NCT02003222) | Phase 3 | Actif, hors recrutement | 488 | Blinatumomab ajouté à la chimiothérapie dans la LAL B de l'adulte (pegaspargase non testée en tant que telle) |
| [NCT05602194](https://clinicaltrials.gov/study/NCT05602194) | Phase 3 | Actif, hors recrutement | 440 | Lévocarnitine pour prévenir l'hépatotoxicité liée à l'asparaginase (volet sécurité) |
| [NCT03643276](https://clinicaltrials.gov/study/NCT03643276) | Phase 3 | En recrutement | 5000 | Protocole AIEOP-BFM ALL 2017 chez l'enfant et l'adolescent |
| [NCT03914625](https://clinicaltrials.gov/study/NCT03914625) | Phase 3 | Actif, hors recrutement | 6720 | Blinatumomab avec chimiothérapie dans la LAL B de risque standard ou le lymphome B lymphoblastique localisé |
| [NCT01190930](https://clinicaltrials.gov/study/NCT01190930) | Phase 3 | Terminé | 9350 | Chimiothérapie adaptée au risque dans la LAL B de risque standard ou le lymphome B lymphoblastique localisé |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [35271306](https://pubmed.ncbi.nlm.nih.gov/35271306/) | 2022 | ECR | J Clin Oncol | Essai de phase 3 AALL1231 : bortézomib dans la LAL T et le lymphome T lymphoblastique nouvellement diagnostiqués |
| [32813610](https://pubmed.ncbi.nlm.nih.gov/32813610/) | 2020 | ECR | J Clin Oncol | Essai de phase 3 AALL0434 : nélarabine dans la LAL T nouvellement diagnostiquée |
| [27114587](https://pubmed.ncbi.nlm.nih.gov/27114587/) | 2016 | ECR | J Clin Oncol | AALL0232 : dexaméthasone et méthotrexate à haute dose dans la LAL B à haut risque |
| [37276451](https://pubmed.ncbi.nlm.nih.gov/37276451/) | 2023 | Cohorte | Blood Adv | Essai GIMEMA LAL1913 : programme de LAL de l'adulte avec pegaspargase |
| [31030380](https://pubmed.ncbi.nlm.nih.gov/31030380/) | 2019 | Revue | Drugs | Revue de la pegaspargase dans la LAL, indiquée en association chez l'enfant et l'adulte |
| [40109190](https://pubmed.ncbi.nlm.nih.gov/40109190/) | 2025 | Revue | Haematologica | Consensus d'experts sur la prévention et la prise en charge des événements indésirables chez l'adulte |
| [40858769](https://pubmed.ncbi.nlm.nih.gov/40858769/) | 2025 | Cohorte | Ann Hematol | Tolérance de la pegaspargase chez les patients de 55 ans ou plus (programme LAL1913) |
| [34228505](https://pubmed.ncbi.nlm.nih.gov/34228505/) | 2021 | Étude clinique | J Clin Oncol | DFCI 11-001 : efficacité et toxicité de la pegaspargase et de la calaspargase pégol chez l'enfant |
| [40492422](https://pubmed.ncbi.nlm.nih.gov/40492422/) | 2025 | Cohorte | Br J Haematol | Intégration du blinatumomab en consolidation dans le schéma CALGB 10403 |
| [9161659](https://pubmed.ncbi.nlm.nih.gov/9161659/) | 1997 | Revue | Ann Pharmacother | Revue de la chimie, de la pharmacologie et de la clinique de la pegaspargase |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61861579 | ONCASPAR 750 U/ml, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | LES LABORATOIRES SERVIER | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-pegaspargase-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ONCASPAR 750 U/ml, poudre pour solution injectable/pour perfusion (code CIS 61861579), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Oncaspar est utilisé en association à d’autres agents antinéoplasiques pour le traitement de la leucémie lymphoblastique aiguë (LLA) chez les patients pédiatriques de la naissance jusqu’à 18 ans et chez les patients adultes.

Source : [ONCASPAR 750 U/ml, poudre pour solution injectable/pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/oncaspar-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61861579 ; date d'AMM : 2017-12-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pegaspargase-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Agent antinéoplasique enzymatique (déplétion de l'asparagine), non cytotoxique conventionnel au sens classique |
| Risque de Myélosuppression | Faible en monothérapie ; le risque dépend surtout des autres agents du schéma. Les données compilées ne le détaillent pas |
| Classification d'Émétogénicité | Faible (selon la classe du médicament ; non précisée dans les données compilées) |
| Éléments de Surveillance | Fonction hépatique, triglycérides, glycémie, lipase/amylase (pancréatite), paramètres de coagulation, signes d'hypersensibilité |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 378 interactions sont recensées. Les 20 premières examinées sont toutes de niveau modéré. Elles concernent notamment :
  - les corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide) ;
  - les antidiabétiques (metformine, acarbose, alogliptine, canagliflozine, dapagliflozine, saxagliptine, albiglutide, dulaglutide, chlorpropamide) ;
  - l'acide acétylsalicylique, la doxycycline, la tétracycline, la clarithromycine, le bupropion et l'acide chénodésoxycholique.
- **Toxicités décrites dans la littérature** : hypersensibilité, pancréatite, hépatotoxicité, thrombose, hypertriglycéridémie et hyperglycémie, plus marquées chez l'adulte plus âgé et le patient obèse.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles : elles ne figurent pas dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Les essais de phase 3 menés dans la LAL, avec des schémas contenant de l'asparaginase, et la littérature clinique abondante soutiennent cette indication. Elle est cependant déjà établie, et non un repositionnement nouveau.
- Le profil de toxicité exige un encadrement strict.

<!-- review:begin fr-lic-20261106-pegaspargase-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le profil de toxicité exige un encadrement strict. / L'AMM française est annulée, ce qui limite l'accès commercial local. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pegaspargase-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications officielles de la notice (source ANSM), actuellement manquantes et bloquantes pour l'évaluation de sécurité
- Données détaillées sur le mécanisme d'action (DrugBank)
- Plan de surveillance de la sécurité pour les populations à risque (adultes de plus de 40 ans, patients obèses)

<!-- review:begin fr-lic-20261106-pegaspargase-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Données détaillées sur le mécanisme d'action (DrugBank) / Clarification du statut réglementaire en France et de la disponibilité du produit après l'annulation de l'AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pegaspargase-2 -->

**Remarque sur les autres prédictions :** les autres indications prédites sont, pour la plupart, soit l'indication d'origine (LAL, L1), soit sans preuve (leucémie lymphoïde chronique, lymphome folliculaire, déficit en méthylcobalamine cblE : L5, Hold). Le lymphome lymphoïde au sens large et le lymphome de Hodgkin (L3) reposent surtout sur des données de lymphomes NK/T extranodaux, ce qui ne soutient pas directement ces prédictions.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « L'AMM française est annulée, ce qui limite l'accès commercial local » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarification du statut réglementaire en France et de la disponibilité du produit après l'annulation de l'AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ONCASPAR 750 U/ml, poudre pour solution injectable/pour perfusion est citée | Section sourcée ajoutée | [ONCASPAR 750 U/ml, poudre pour solution injectable/pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/oncaspar-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

