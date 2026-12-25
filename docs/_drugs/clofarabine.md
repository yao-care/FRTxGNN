---
layout: default
title: Clofarabine
parent: Preuves élevées (L1-L2)
nav_order: 183
evidence_level: L1
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "CLOFARABINE"
predicted_indications: ["myeloid leukemia", "ganglioneuroblastoma (disease)", "neuroblastoma", "vertebral anomalies and variable endocrine and T-cell dysfunction", "retroperitoneal neoplasm", "blast phase chronic myelogenous leukemia, BCR-ABL1 positive", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma"]
description: "Clofarabine : nouvelle indication prédite, Leucémie myéloïde (myeloid leukemia) (niveau de preuve L1). En France, AMM dans la BDPM : 5 (valides : 4)"
---

# Clofarabine
{: .fs-9 }

Niveau de preuve: **L1** | Indications prédites: **8** 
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

## Clofarabine: Leucémie myéloïde (myeloid leukemia)
{: .text-alpha }

## Résumé en Une Phrase

Clofarabine est un analogue nucléosidique de la purine, initialement utilisé pour le traitement de la leucémie lymphoblastique aiguë (LAL).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **leucémie myéloïde**, avec **42 essais cliniques** et **18 publications** compilés dans les données de ce rapport, dont 2 essais de Phase 3 terminés.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Leucémie myéloïde (myeloid leukemia) |
| Score de Prédiction TxGNN | 0.9988 |
| Niveau de Preuve | L1 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 5) |
| Nombre d'AMM | 5 (valides : 4) |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Clofarabine (traduction non officielle) : « La clofarabine est métabolisée de façon séquentielle dans la cellule en métabolite 5'-monophosphate par la désoxycytidine kinase, puis par des mono- et di-phospho-kinases en métabolite actif 5'-triphosphate. La clofarabine possède pour l'enzyme de phosphorylation activatrice, la désoxycytidine kinase, une affinité égale ou supérieure à celle du substrat naturel, la désoxycytidine. » Texte original en anglais : "Clofarabine is sequentially metabolized intracellularly to the 5’-monophosphate metabolite by deoxycytidine kinase and mono- and di-phospho-kinases to the active 5’-triphosphate metabolite. Clofarabine has affinity for the activating phosphorylating enzyme, deoxycytidine kinase, equal to or greater than that of the natural substrate, deoxycytidine." ([DailyMed: clofarabine prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26b2de66-6518-49ab-820e-492454cbc873), version du 2026-08-24 ; consulté le 2026-11-19). D'après la littérature compilée, clofarabine est un analogue nucléosidique de la purine de deuxième génération, conçu pour réunir les qualités de la fludarabine et de la cladribine. Après phosphorylation intracellulaire, il inhibe la ribonucléotide réductase et les ADN polymérases, et induit l'apoptose. Il perturbe aussi la fonction mitochondriale.

Ce mécanisme cytotoxique est le même dans la LAL (indication d'origine) et dans la leucémie myéloïde : il agit sur des cellules blastiques à division rapide, quelle que soit leur lignée. La leucémie myéloïde aiguë (LAM) et les syndromes myélodysplasiques (SMD) sont ainsi des extensions mécanistiquement cohérentes.

Les essais cliniques confirment cette direction, notamment dans les LAM réfractaires ou récidivantes de l'adulte et chez le sujet âgé, où les options sont limitées.

## Preuves d'Essais Cliniques

Le tableau présente les essais les plus pertinents (sur 42 compilés).

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02085408](https://clinicaltrials.gov/study/NCT02085408) | Phase 3 | Terminé | 727 | Clofarabine en induction et post-rémission vs daunorubicine + cytarabine standard, suivi de décitabine ou observation, chez l'adulte âgé de 60 ans et plus avec LAM nouvellement diagnostiquée |
| [NCT00317642](https://clinicaltrials.gov/study/NCT00317642) | Phase 3 | Terminé | 326 | Clofarabine + cytarabine vs cytarabine seule, en double aveugle, chez les patients de 55 ans et plus avec LAM en rechute ou réfractaire |
| [NCT01295307](https://clinicaltrials.gov/study/NCT01295307) | Phase 2 | Terminé | 86 | Clofarabine en traitement de rattrapage dans la LAM en rechute ou réfractaire |
| [NCT01193400](https://clinicaltrials.gov/study/NCT01193400) | Phase 2 | Arrêté | 75 | Clofarabine + cytarabine à faible dose en induction et consolidation chez les patients de 60 ans et plus ; arrêt précoce limitant l'interprétation |
| [NCT00469014](https://clinicaltrials.gov/study/NCT00469014) | Phase 2 | Terminé | 72 | Busulfan-fludarabine-clofarabine avant allogreffe dans la LAM avancée, les SMD et la LMC |
| [NCT00067028](https://clinicaltrials.gov/study/NCT00067028) | Phase 2 | Terminé | 116 | Comparaison de clofarabine + Ara-C, clofarabine + idarubicine et de la triple association dans la LAM en première rechute |
| [NCT00838240](https://clinicaltrials.gov/study/NCT00838240) | Phase 1/2 | Inconnu | 114 | Clofarabine ajoutée à l'induction standard (AraC + idarubicine) chez les 18-60 ans avec LAM de risque intermédiaire ou élevé ou SMD à haut risque |
| [NCT01101880](https://clinicaltrials.gov/study/NCT01101880) | Phase 2 | Terminé | 50 | Clofarabine + cytarabine à haute dose avec G-CSF chez les patients de moins de 65 ans avec LAM nouvellement diagnostiquée |
| [NCT00044889](https://clinicaltrials.gov/study/NCT00044889) | Phase 2 | Terminé | 40 | Clofarabine en monothérapie chez l'adulte avec LAM réfractaire ou en rechute |
| [NCT01643668](https://clinicaltrials.gov/study/NCT01643668) | Phase 2 | Terminé | 34 | Conditionnement à intensité réduite busulfan/clofarabine avant allogreffe ; essai à un seul bras, contexte de conditionnement |

## Preuves de la Littérature

Le tableau présente les publications les plus pertinentes. Les types sont ceux fournis dans les données ; il s'agit surtout de revues, sans essai randomisé publié dans cette sélection.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [22957815](https://pubmed.ncbi.nlm.nih.gov/22957815/) | 2013 | Revue | Leukemia & Lymphoma | Rôle de clofarabine dans la LAM ; inhibition de la ribonucléotide réductase et de l'ADN polymérase, stabilité supérieure à ses précurseurs |
| [25457773](https://pubmed.ncbi.nlm.nih.gov/25457773/) | 2015 | Revue | Critical Reviews in Oncology/Hematology | Clofarabine chez l'adulte avec LAM, en monothérapie et en association, en première et seconde ligne |
| [19852733](https://pubmed.ncbi.nlm.nih.gov/19852733/) | 2009 | Revue | Future Oncology | Activité significative en monothérapie dans la LAM de l'adulte, comparable aux agents standards |
| [22170975](https://pubmed.ncbi.nlm.nih.gov/22170975/) | 2012 | Revue | Annals of Pharmacotherapy | Efficacité et tolérance dans la LAM nouvellement diagnostiquée du sujet âgé |
| [16316309](https://pubmed.ncbi.nlm.nih.gov/16316309/) | 2005 | Revue | Expert Opinion on Pharmacotherapy | Activité en monothérapie dans les leucémies aiguës myéloïde et lymphoblastique |
| [19463072](https://pubmed.ncbi.nlm.nih.gov/19463072/) | 2009 | Revue | Expert Opinion on Pharmacotherapy | Nouvelle option thérapeutique dans la LAM ; efficacité en monothérapie et en association |
| [21591997](https://pubmed.ncbi.nlm.nih.gov/21591997/) | 2011 | Revue | Expert Opinion on Investigational Drugs | Clofarabine dans les SMD ; effet possible sur la méthylation de l'ADN à faible dose |
| [36336258](https://pubmed.ncbi.nlm.nih.gov/36336258/) | 2023 | Étude clinique | Transplantation and Cellular Therapy | Conditionnement myéloablatif clofarabine-busulfan avant allogreffe dans les hémopathies myéloïdes actives |
| [27621503](https://pubmed.ncbi.nlm.nih.gov/27621503/) | 2015 | Revue | Hospital Pharmacy | Schéma clofarabine + cytarabine dans la LAM : préparation, dispensation et administration |
| [24081220](https://pubmed.ncbi.nlm.nih.gov/24081220/) | 2014 | Cas clinique | J Oncol Pharm Pract | Toxicité rénale induite par clofarabine chez un patient atteint de LAM réfractaire |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65270506 | EVOLTRA 1 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | SANOFI (PAYS-BAS) | Active |
| 61229953 | CLOFARABINE VIATRIS 1 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | VIATRIS SANTE | Active |
| 68439477 | CLOFARABINE TILLOMED 1 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | TILLOMED PHARMA (ALLEMAGNE) | Active |
| 63053030 | CLOFARABINE ACCORD 1 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 65013013 | IVOZALL 1 mg/ml, solution à diluer pour perfusion. | Solution à diluer pour perfusion | ORPHELIA PHARMA | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-clofarabine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CLOFARABINE ACCORD 1 mg/ml, solution à diluer pour perfusion (code CIS 63053030), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de la leucémie aiguë lymphoblastique (LAL) chez des patients pédiatriques en rechute ou réfractaires après au moins deux lignes de traitement et pour lesquels aucune alternative thérapeutique ne permet d’envisager une réponse durable. La sécurité et l’efficacité ont été évaluées au cours d’études incluant des patients de ≤ 21 ans au moment du diagnostic initial (voir rubrique 5.1).

Source : [CLOFARABINE ACCORD 1 mg/ml, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63053030/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63053030 ; date d'AMM : 2019-08-21 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-clofarabine-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (analogue nucléosidique de la purine, antimétabolite) |
| Risque de Myélosuppression | Élevé : les contre-indications du graphe de connaissances mentionnent thrombopénie, neutropénie, agranulocytose et anémie |
| Classification d'Émétogénicité | Non précisée dans les données compilées ; consulter la notice |
| Éléments de Surveillance | NFS avec formule, fonction hépatique (bilirubine), fonction rénale, pression artérielle, signes de syndrome de fuite capillaire et d'infection |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Contre-indications ou situations à risque (issues du graphe de connaissances, et non du texte de la notice)** : maladie hépatique, maladie de la vésicule biliaire, thrombopénie, neutropénie, agranulocytose, anémie (dont macrocytaire), hyperbilirubinémie (dont héréditaire et syndrome de Gilbert), insuffisance rénale, urémie, troubles hypotensifs, syndrome de fuite capillaire, maladies infectieuses et infections fongiques (dont dermatophytose).
- **Interactions Médicamenteuses** : 100 interactions répertoriées, toutes de niveau modéré dans les exemples fournis. Parmi les principales : amphotéricine B (formes conventionnelle, lipidique, liposomale et sulfate de cholestéryle), clarithromycine, lévofloxacine, minocycline, kanamycine, néomycine, mésalazine, balsalazide, olsalazine, bupropion, naltrexone, acarbose, pioglitazone, clotrimazole, acide chénodésoxycholique, nicotinamide et nitisinone.
- **Toxicités rapportées dans la littérature** : néphrotoxicité (cas clinique publié), hépatotoxicité.

Les mises en garde et contre-indications officielles de la notice de l'ANSM n'ont pas pu être obtenues. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Deux essais de Phase 3 terminés (NCT02085408 et NCT00317642) et de nombreux essais de Phase 2 soutiennent l'usage dans la leucémie myéloïde, avec un mécanisme cohérent avec l'indication d'origine.
- Les garde-fous s'imposent : toxicité hématologique, hépatique et rénale marquée ; le médicament est commercialisé en France, avec 4 AMM valides sur 4.

**Pour avancer, les éléments suivants sont nécessaires :**
- Résultats publiés des deux essais de Phase 3 (efficacité, survie globale, tolérance), non détaillés dans les données compilées
- Notice de l'ANSM (mises en garde et contre-indications officielles)
- Données détaillées sur le mécanisme d'action, absentes de la base de référence
- Clarification de la situation réglementaire en France (motifs des annulations, voie d'accès éventuelle)
- Plan de surveillance hématologique, hépatique et rénale, et prise en compte des interactions médicamenteuses

## Autres Indications Prédites (pour information)

| Indication | Score TxGNN | Niveau de Preuve | Décision |
|------|------|------|------|
| Phase blastique de la leucémie myéloïde chronique BCR-ABL1 positive | 0,9943 | L5 | Question de recherche |
| Neuroblastome | 0,9952 | L4 | Hold |
| Ganglioneuroblastome ; syndrome malformatif vertébral avec dysfonction endocrinienne et des lymphocytes T ; néoplasme rétropéritonéal ; deux formes de LLC/lymphome lymphocytique | 0,9926 à 0,9953 | L5 | Hold (prédiction du modèle uniquement) |

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: clofarabine prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26b2de66-6518-49ab-820e-492454cbc873) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CLOFARABINE ACCORD 1 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [CLOFARABINE ACCORD 1 mg/ml, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63053030/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

