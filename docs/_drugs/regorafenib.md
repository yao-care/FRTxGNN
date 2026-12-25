---
layout: default
title: Regorafenib
parent: Preuves élevées (L1-L2)
nav_order: 657
evidence_level: L2
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "regorafenib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "clear cell renal carcinoma", "unclassified renal cell carcinoma", "renal cell carcinoma associated with Xp11.2 translocations/TFE3 gene fusions", "renal cell carcinoma associated with neuroblastoma", "childhood kidney cell carcinoma", "vulva sarcoma"]
description: "Regorafenib : nouvelle indication prédite, Liposarcome (liposarcoma) (niveau de preuve L2). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Regorafenib
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **8** 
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

## Regorafenib: Liposarcome (liposarcoma)
{: .text-alpha }

## Résumé en Une Phrase

Le régorafénib est un inhibiteur multikinase oral ciblant l'angiogenèse et la prolifération tumorale.
Le modèle TxGNN prédit qu'il pourrait être utile dans le **liposarcome (liposarcoma)**, avec un niveau de preuve **L2** : **1 essai clinique** (SARC024, phase 2) et plusieurs publications, dont deux essais randomisés de phase 2 contrôlés par placebo. Les résultats spécifiques au liposarcome sont toutefois **plutôt défavorables**.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Liposarcome (liposarcoma) |
| Score de Prédiction TxGNN | 0.9976 |
| Niveau de Preuve | L2 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Regorafenib (traduction non officielle) : « Le régorafénib est un inhibiteur à petite molécule de multiples kinases membranaires et intracellulaires impliquées dans les fonctions cellulaires normales et dans des processus pathologiques tels que l'oncogenèse, l'angiogenèse tumorale, les métastases et l'immunité tumorale. Dans des essais biochimiques ou cellulaires in vitro, le régorafénib ou ses principaux métabolites actifs chez l'homme M-2 et M-5 ont inhibé l'activité de RET, VEGFR1, VEGFR2, VEGFR3, KIT, PDGFR-alpha, PDGFR-bêta, FGFR1, FGFR2, TIE2, DDR2, TrkA, Eph2A, RAF-1, BRAF, BRAF V600E, SAPK2, PTK5, Abl et CSF1R à des concentrations de régorafénib atteintes en clinique. » Texte original en anglais : "Regorafenib is a small molecule inhibitor of multiple membrane-bound and intracellular kinases involved in normal cellular functions and in pathologic processes such as oncogenesis, tumor angiogenesis, metastasis and tumor immunity. In in vitro biochemical or cellular assays, regorafenib or its major human active metabolites M-2 and M-5 inhibited the activity of RET, VEGFR1, VEGFR2, VEGFR3, KIT, PDGFR-alpha, PDGFR-beta, FGFR1, FGFR2, TIE2, DDR2, TrkA, Eph2A, RAF-1, BRAF, BRAF V600E, SAPK2, PTK5, Abl and CSF1R at concentrations of regorafenib that have been achieved clinically." ([DailyMed: Stivarga (regorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=824f19c9-0546-4a8a-8d8f-c4055c04f7c7), version du 2026-02-09 ; consulté le 2026-11-19). D'après la littérature, le régorafénib est un inhibiteur multikinase qui cible les récepteurs angiogéniques (VEGFR1-3, TIE2), stromaux (PDGFR-β, FGFR) et les kinases oncogéniques (KIT, RET, RAF).

Ces voies favorisent l'angiogenèse et la prolifération tumorale dans les sarcomes des tissus mous, dont le liposarcome. Cela justifie sur le plan mécanistique l'exploration du régorafénib dans cette maladie, et le score TxGNN est très élevé.

Cependant, le signal clinique dépend du sous-type. L'essai randomisé de phase 2 REGOSARC a montré un bénéfice en survie sans progression dans les sarcomes non adipocytaires, mais pas dans le liposarcome. La cohorte liposarcome de SARC024 n'a pas non plus soutenu l'usage de routine du régorafénib dans cette population.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02048371](https://clinicaltrials.gov/study/NCT02048371) | Phase 2 | Terminé | 131 | SARC024 : protocole « panier » de régorafénib oral dans des sous-types de sarcomes sélectionnés, dont le liposarcome ; signal d'efficacité spécifique au liposarcome limité |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [32701199](https://pubmed.ncbi.nlm.nih.gov/32701199/) | 2020 | ECR | The Oncologist | Phase 2 randomisée, en double aveugle, contre placebo, dans le liposarcome avancé réfractaire (SARC024) : les résultats ne soutiennent pas l'usage de routine du régorafénib |
| [27751846](https://pubmed.ncbi.nlm.nih.gov/27751846/) | 2016 | ECR | The Lancet Oncology | REGOSARC : phase 2 randomisée contre placebo dans les sarcomes des tissus mous avancés prétraités par anthracycline |
| [29902612](https://pubmed.ncbi.nlm.nih.gov/29902612/) | 2018 | ECR | European Journal of Cancer | Analyse actualisée de REGOSARC : efficacité chez les patients avec sarcome non adipocytaire, mais pas dans le liposarcome |
| [28295221](https://pubmed.ncbi.nlm.nih.gov/28295221/) | 2017 | Cohorte | Cancer | Analyse Q-TWiST de REGOSARC, évaluant le bénéfice clinique net du régorafénib |
| [29931504](https://pubmed.ncbi.nlm.nih.gov/29931504/) | 2018 | Revue | Targeted Oncology | Place croissante du régorafénib dans les sarcomes |
| [40975452](https://pubmed.ncbi.nlm.nih.gov/40975452/) | 2025 | Revue | Critical Reviews in Oncology/Hematology | Traitement d'entretien après première ligne dans les sarcomes des tissus mous avancés |
| [25884155](https://pubmed.ncbi.nlm.nih.gov/25884155/) | 2015 | Protocole d'étude | BMC Cancer | Protocole de l'essai REGOSARC |
| [33290314](https://pubmed.ncbi.nlm.nih.gov/33290314/) | 2021 | Étude rétrospective | Anti-Cancer Drugs | Anlotinib dans le liposarcome bien différencié/dédifférencié (autre inhibiteur de tyrosine kinase) |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69548508 | STIVARGA 40 mg, comprimé pelliculé | Comprimé pelliculé | BAYER AG (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le régorafénib est présent dans la BDPM (STIVARGA, titulaire : BAYER AG, Allemagne) ; le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261201s-regorafenib-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le régorafénib est commercialisé en France (1 AMM valide, titulaire : BAYER AG, Allemagne). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-regorafenib-1 -->

<!-- review:begin fr-lsmpc-20261225-regorafenib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de STIVARGA 40 mg, comprimé pelliculé (code CIS 69548508), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Stivarga est indiqué en monothérapie dans le traitement des patients adultes atteints :
> - d’un cancer colorectal (CCR) métastatique qui ont été traités antérieurement ou qui ne sont pas éligibles aux traitements disponibles, notamment une chimiothérapie à base de fluoropyrimidine, un traitement par anti-VEGF et un traitement par anti-EGFR (voir rubrique 5.1).
> - de tumeurs stromales gastro-intestinales (GIST) non résécables ou métastatiques ayant progressé lors d’un traitement antérieur par imatinib et sunitinib ou en cas d’intolérance à ces traitements.
> - d’un carcinome hépatocellulaire (CHC) qui ont été traités antérieurement par sorafénib.

Source : [STIVARGA 40 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/stivarga-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 69548508 ; date d'AMM : 2013-08-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-regorafenib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur multikinase) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Fonction hépatique (une toxicité hépatique est décrite avec les inhibiteurs de tyrosine kinase anti-angiogéniques), pression artérielle, protéinurie, peau (syndrome main-pied) |
| Protection de Manipulation | Veuillez consulter la notice |

## Considérations de Sécurité

- **Interactions médicamenteuses** : 213 interactions ont été recensées. Parmi les principales, de niveau majeur : acide acétylsalicylique, déférasirox, ibritumomab tiuxétan, tositumomab (y compris I-131), abciximab, altéplase, antithrombine III humaine et apixaban (association à risque hémorragique ou de toxicité à évaluer). De niveau modéré : dexaméthasone, clarithromycine, naltrexone, rosuvastatine, cobicistat, fenfluramine, dexfenfluramine et sibutramine.
- **Toxicités rapportées dans la littérature** : syndrome main-pied, hypertension, diarrhée, asthénie, toxicité hépatique et protéinurie (méta-analyses d'inhibiteurs de tyrosine kinase anti-angiogéniques).

Les mises en garde et contre-indications de la notice ne sont pas disponibles dans les données compilées : veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
Le niveau de preuve est L2 : deux essais randomisés de phase 2 contrôlés par placebo (REGOSARC et la cohorte liposarcome de SARC024) existent, sans essai de phase 3. Les résultats spécifiques au liposarcome ne soutiennent pas un usage de routine ; la poursuite ne se justifie que dans un cadre de recherche prudent.

**Pour avancer, les éléments suivants sont nécessaires :**
- Analyse détaillée des données de la cohorte liposarcome de SARC024 par sous-type histologique (bien différencié, dédifférencié, myxoïde, pléomorphe)
- Évaluation de combinaisons thérapeutiques, les données actuelles ne soutenant pas la monothérapie
- Données sur le mécanisme d'action et sur les mises en garde et contre-indications de la notice
- Plan de surveillance de la sécurité (fonction hépatique, pression artérielle, peau) et revue des interactions médicamenteuses, notamment avec les anticoagulants et antiagrégants

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Stivarga (regorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=824f19c9-0546-4a8a-8d8f-c4055c04f7c7) |
| 2026-12-01 | « commercialisé, 1 AMM valide » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de STIVARGA 40 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [STIVARGA 40 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/stivarga-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

