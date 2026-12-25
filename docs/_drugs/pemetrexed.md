---
layout: default
title: Pemetrexed
parent: Prédiction du modèle uniquement (L5)
nav_order: 585
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "pemetrexed"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed : nouvelle indication prédite, Pleural adenomatoid tumor (niveau de preuve L5). En France, AMM dans la BDPM : 16 (valides : 15)"
---

# Pemetrexed
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## Résumé en Une Phrase

Le pémétrexed est un antifolate cytotoxique, initialement utilisé pour le traitement du cancer bronchique non à petites cellules et du mésothéliome pleural malin.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **mésothéliome péritonéal malin**,
avec **7 essais cliniques** et **20 publications** compilés dans les données de ce rapport, dont plusieurs séries de cas traités par pémétrexed-cisplatine.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pleural adenomatoid tumor |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 15 sur 16) |
| Nombre d'AMM | 16 (valides : 15) |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Pemetrexed (traduction non officielle) : « Le pémétrexed est un inhibiteur métabolique analogue des folates qui perturbe les processus métaboliques dépendants des folates essentiels à la réplication cellulaire. Des études in vitro montrent que le pémétrexed inhibe la thymidylate synthase (TS), la dihydrofolate réductase (DHFR) et la glycinamide ribonucléotide formyltransférase (GARFT), qui sont des enzymes dépendantes des folates impliquées dans la biosynthèse de novo des nucléotides thymidiques et puriques. » Texte original en anglais : "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), version du 2026-06-18 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques établies, le pémétrexed est un antifolate à cibles multiples : il inhibe la thymidylate synthase (TS), la dihydrofolate réductase (DHFR) et la GARFT (glycinamide ribonucléotide formyltransférase). Il perturbe ainsi la synthèse des purines et des pyrimidines dans les cellules tumorales à division rapide.

Le mésothéliome péritonéal partage l'histologie et la biologie du mésothéliome pleural, pour lequel l'association pémétrexed-cisplatine est le traitement de référence depuis l'essai de phase 3 de Vogelzang et al. (2003). Le mécanisme est donc attendu comme transposable. Les essais de phase 2 incluent à la fois la maladie pleurale et péritonéale, et les recommandations actuelles utilisent l'association pémétrexed-platine pour la maladie péritonéale non résécable.

Il convient de noter que, pour les formes péritonéales, la chirurgie de cytoréduction associée à la chimiothérapie hyperthermique intrapéritonéale (CHIP) reste le traitement privilégié chez les patients éligibles ; la chimiothérapie systémique concerne surtout les formes avancées ou non résécables.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Phase 2 | Terminé | 48 | Pémétrexed + gemcitabine en première ligne dans le mésothéliome pleural ou péritonéal ; étude à bras unique, sites mixtes |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Phase 2 | En recrutement | 66 | Étude randomisée : carboplatine-pémétrexed-bévacizumab avec ou sans atézolizumab dans le mésothéliome péritonéal ; résultats non disponibles |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Phase 2 | Suspendu | 66 | MESOTIP : PIPAC + chimiothérapie systémique (cisplatine-pémétrexed) vs chimiothérapie seule en première ligne |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Phase 2 | En recrutement | 28 | Sintilimab + bévacizumab + pémétrexed-cisplatine, bras unique, mésothéliome péritonéal non résécable |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Phase 2 | En recrutement | 64 | ICARuS II : chimiothérapie intrapéritonéale vs intraveineuse après chirurgie de cytoréduction et CHIP ; le pémétrexed n'est probablement pas l'agent principal testé |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Phase 1/2 | Actif, hors recrutement | 30 | TRC102 avec cisplatine-pémétrexed dans les tumeurs solides avancées ; le mésothéliome n'en est qu'un sous-groupe |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Phase 1 | Terminé | 19 | Cisplatine, pémétrexed et imatinib dans le mésothéliome malin ; détermination de la dose maximale tolérée et tolérance uniquement |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Étude rétrospective | Jpn J Clin Oncol | Efficacité et tolérance de pémétrexed-cisplatine en première ligne dans le mésothéliome péritonéal avancé |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Étude rétrospective | Expert Rev Anticancer Ther | Évaluation de pémétrexed-cisplatine en première ligne dans le mésothéliome péritonéal |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Série monocentrique | Tumori | Pémétrexed-cisplatine chez des patients naïfs de chimiothérapie : efficacité et tolérance |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Étude comparative | Clin Med Insights Oncol | Comparaison pémétrexed-platine vs gemcitabine-platine en première ligne |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Revue | J Natl Compr Canc Netw | Options systémiques : essais spécifiques rares, recommandations extrapolées du mésothéliome pleural ; immunothérapie ou chimiothérapie à base de pémétrexed |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Étude multicentrique | Ann Surg Oncol | Stratégies thérapeutiques et résultats dans le mésothéliome péritonéal |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Revue | Cancers | Parcours diagnostique et thérapeutique ; survie médiane de 34 à 92 mois après chirurgie de cytoréduction et CHIP |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Revue | J Clin Med | Traitement du mésothéliome péritonéal malin |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Revue | Transl Lung Cancer Res | Revue du mésothéliome péritonéal malin |
| [33257382](https://pubmed.ncbi.nlm.nih.gov/33257382/) | 2020 | Cas clinique | BMJ Case Rep | Nivolumab dans le mésothéliome péritonéal après chimiothérapie systémique initiale |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66335088 | PEMETREXED FRESENIUS KABI 500 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | FRESENIUS KABI DEUTSCHLAND (ALLEMAGNE) | Active |
| 61543078 | PEMETREXED VIATRIS 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | VIATRIS SANTE | Active |
| 62103459 | PEMETREXED FRESENIUS KABI 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | FRESENIUS KABI DEUTSCHLAND (ALLEMAGNE) | Active |
| 61483364 | PEMETREXED FRESENIUS KABI 100 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | FRESENIUS KABI DEUTSCHLAND (ALLEMAGNE) | Active |
| 66053847 | PEMETREXED EVER PHARMA 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | EVER VALINJECT (AUTRICHE) | Active |
| 61806426 | ARMISARTE 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | ACTAVIS GROUP PTC (ISLANDE) | Active |
| 67323808 | ALIMTA 500 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ELI LILLY NEDERLAND BV (PAY-BAS) | Active |
| 66752509 | PEMETREXED STRAGEN 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | STRAGEN-FRANCE | Active |
| 67713231 | ALIMTA 100 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ELI LILLY NEDERLAND BV (PAY-BAS) | Active |
| 66050160 | PEMETREXED EG 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 64840348 | PEMETREXED PFIZER 500 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 65662126 | PEMETREXED PFIZER 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 66929607 | PEMETREXED ACCORD 25 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 67768231 | PEMETREXED PFIZER 100 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 69681070 | PEMETREXED PFIZER 1000 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 65319049 | PEMETREXED ZENTIVA 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | ZENTIVA FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-pemetrexed-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PEMETREXED FRESENIUS KABI 25 mg/ml, solution à diluer pour perfusion (code CIS 62103459), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Mésothéliome pleural malin
> PEMETREXED FRESENIUS KABI, en association avec le cisplatine, est indiqué dans le traitement des patients atteints de mésothéliome pleural malin non résécable et qui n’ont pas reçu de chimiothérapie antérieure.

Source : [PEMETREXED FRESENIUS KABI 25 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/pemetrexed-fresenius-kabi-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62103459 ; date d'AMM : 2020-02-11 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pemetrexed-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (antimétabolite, classe des antifolates) |
| Risque de Myélosuppression | Élevé : le graphe de connaissances signale des contre-indications liées à la neutropénie, la thrombocytopénie, l'agranulocytose et l'anémie |
| Classification d'Émétogénicité | Faible à moyenne (selon la catégorie du médicament) |
| Éléments de Surveillance | Numération formule sanguine, fonction rénale (insuffisance rénale signalée), fonction hépatique |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Contre-indications signalées dans le graphe de connaissances** (et non issues de la notice) : maladie rénale, insuffisance de la fonction rénale, pyo-uretère, thrombocytopénie, neutropénie, agranulocytose, anémie, anémie macrocytaire.
- **Interactions médicamenteuses** : 367 interactions recensées. Les interactions de niveau modéré les plus notables concernent : famotidine, ranitidine, cimétidine, metformine, amoxicilline, acide acétylsalicylique, mésalazine, balsalazide, olsalazine, vancomycine, kanamycine, néomycine, lévofloxacine, polymyxine B, saproptérine et plusieurs formes d'amphotéricine B. Beaucoup concernent des médicaments néphrotoxiques ou à élimination rénale.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Le pémétrexed-platine est déjà la référence du mésothéliome pleural (essai de phase 3), et plusieurs séries et essais de phase 2 incluent la forme péritonéale. Toutefois, aucun essai de phase 3 spécifique au péritoine n'existe, et l'évidence repose sur des études de phase 2, rétrospectives et sur une extrapolation.
- Les données de sécurité issues de la notice sont absentes.

<!-- review:begin fr-lic-20261106-pemetrexed-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Toutes les AMM françaises du pémétrexed sont annulées, et les données de sécurité issues de la notice sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pemetrexed-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice (mises en garde et contre-indications) sur le site de l'ANSM
- Obtenir les données détaillées sur le mécanisme d'action auprès de DrugBank
- Clarifier le statut réglementaire actuel en France et la disponibilité réelle du produit
- Suivre les résultats des essais randomisés de phase 2 en cours (NCT05001880, NCT03875144) ainsi que ceux d'ICARuS II
- Définir un plan de surveillance hématologique et rénale, avec supplémentation en acide folique et vitamine B12 selon la pratique habituelle
- Réserver la chimiothérapie systémique aux formes non résécables ou avancées, la chirurgie de cytoréduction avec CHIP restant privilégiée chez les patients éligibles

<!-- review:begin fr-lic-20261106-pemetrexed-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire actuel en France (AMM annulées) et la disponibilité réelle du produit » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pemetrexed-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Toutes les AMM françaises du pémétrexed sont annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PEMETREXED FRESENIUS KABI 25 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [PEMETREXED FRESENIUS KABI 25 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/pemetrexed-fresenius-kabi-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

