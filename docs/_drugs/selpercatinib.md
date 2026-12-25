---
layout: default
title: Selpercatinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 697
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Selpercatinib : nouvelle indication prédite, Hypertension pulmonaire (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées (texte d'indication vide po…"
monitor_inn: "SELPERCATINIB"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura"]
---

# Selpercatinib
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

## Selpercatinib : D'un inhibiteur de RET en oncologie à l'hypertension pulmonaire
{: .text-alpha }

## Résumé en Une Phrase

Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypertension pulmonaire**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **aucune publication** ne la soutiennent directement (les 3 publications retrouvées portent sur d'autres sujets).

<!-- review:begin fr-lic-20261106-selpercatinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Selpercatinib est un inhibiteur sélectif de la kinase RET, dont les autorisations françaises (RETSEVMO) sont aujourd'hui toutes annulées. Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypertension pulmonaire**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **aucune publication** ne la soutiennent directement (les 3 publications retrouvées portent sur d'autres sujets). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-selpercatinib-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées (texte d'indication vide pour les 3 AMM) |
| Nouvelle Indication Prédite | Hypertension pulmonaire |
| Score de Prédiction TxGNN | 0,9918 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Selpercatinib (traduction non officielle) : « Le selpercatinib est un inhibiteur de kinase. Le selpercatinib a inhibé RET de type sauvage et de multiples isoformes mutées de RET ainsi que VEGFR1 et VEGFR3, avec des valeurs de CI 50 comprises entre 0,92 nM et 67,8 nM. Dans d'autres essais enzymatiques, le selpercatinib a également inhibé FGFR 1, 2 et 3 à des concentrations plus élevées qui restaient cliniquement atteignables. » Texte original en anglais : "Selpercatinib is a kinase inhibitor. Selpercatinib inhibited wild-type RET and multiple mutated RET isoforms as well as VEGFR1 and VEGFR3 with IC 50 values ranging from 0.92 nM to 67.8 nM. In other enzyme assays, selpercatinib also inhibited FGFR 1, 2, and 3 at higher concentrations that were still clinically achievable." ([DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828), version du 2026-09-11 ; consulté le 2026-11-19). Selon les informations connues, selpercatinib est un inhibiteur sélectif de la kinase RET. Les publications retrouvées le situent dans le cancer du poumon non à petites cellules avec fusion de RET et dans le carcinome médullaire de la thyroïde, mais l'indication d'origine n'est pas documentée dans les données d'AMM.

Le score TxGNN est très élevé (0,9918), mais il provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Aucune voie biologique reliant l'inhibition de RET à l'hypertension pulmonaire n'a été identifiée. Le sens de l'effet est inconnu : certains inhibiteurs de kinases (par exemple le dasatinib) ont été associés à l'hypertension artérielle pulmonaire, de sorte qu'un inhibiteur de RET pourrait aussi bien aggraver la maladie que l'améliorer.

Les autres prédictions (migraine, rang 2 ; migraine avec aura du tronc cérébral, rang 3) ne reposent pas non plus sur un lien mécanistique établi. La seconde est probablement corrélée à la première et ne constitue donc pas une preuve indépendante.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Les publications ci-dessous ont été retrouvées pour ce médicament, mais aucune n'étudie l'hypertension pulmonaire.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39372206](https://pubmed.ncbi.nlm.nih.gov/39372206/) | 2024 | Étude de pharmacovigilance en vie réelle | Frontiers in Pharmacology | Comparaison des profils d'événements indésirables du pralsétinib et du selpercatinib (base FAERS) |
| [34178121](https://pubmed.ncbi.nlm.nih.gov/34178121/) | 2021 | Analyse rétrospective | Therapeutic Advances in Medical Oncology | Étude SIREN : selpercatinib dans le CBNPC avec fusion de RET, via un programme d'accès |
| [41918669](https://pubmed.ncbi.nlm.nih.gov/41918669/) | 2026 | Rapport de cas | Cureus | Carcinome médullaire de la thyroïde métastatique dans la NEM 2B (mutation RET M918T) : difficultés de prise en charge à long terme et thérapie ciblée |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66580529 | RETSEVMO 40 mg, gélule | Gélule | ELI LILLY NEDERLAND BV (PAY-BAS) | Active |
| 65136400 | RETSEVMO 80 mg, comprimé pelliculé | Comprimé pelliculé | ELI LILLY NEDERLAND BV (PAY-BAS) | Active |
| 61648467 | RETSEVMO 80 mg, gélule | Gélule | ELI LILLY NEDERLAND BV (PAY-BAS) | Active |
| 63272184 | RETSEVMO 40 mg, comprimé pelliculé | Comprimé pelliculé | ELI LILLY NEDERLAND (PAY-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-selpercatinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RETSEVMO 40 mg, comprimé pelliculé (code CIS 63272184), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Retsevmo est indiqué en monothérapie dans le traitement des adultes atteints :
> – d’un cancer bronchique non à petites cellules (CBNPC) avancé présentant une fusion du gène RET non précédemment traités par un inhibiteur de RET. Pour la sélection des patients basée sur les biomarqueurs, voir rubrique 4.2.

Source : [RETSEVMO 40 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/retsevmo-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 63272184 ; date d'AMM : 2025-04-23 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-selpercatinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de kinase RET) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Veuillez consulter les mises en garde et précautions de la notice |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 100 interactions ont été recensées dans les données compilées ; les principales, de niveau majeur, concernent :
  - les antiacides et inhibiteurs de la sécrétion gastrique : famotidine, ranitidine, cimétidine, oméprazole, rabéprazole, dexlansoprazole, oxyde de magnésium ;
  - l'aprépitant ;
  - la clarithromycine ;
  - la dexaméthasone.
- Des interactions de niveau modéré concernent notamment l'hydrocortisone, la triamcinolone, la bétaméthasone, le budésonide, la pioglitazone, le lopéramide, le bisacodyl, la saxagliptine et le polyéthylène glycol.

Les mises en garde et contre-indications de la notice n'ont pas pu être obtenues : veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication sur l'hypertension pulmonaire, et sans lien mécanistique identifié. Un risque d'effet inverse (aggravation) ne peut pas être exclu. Le médicament est commercialisé en France (statut des AMM : voir l'Aperçu rapide).

<!-- review:begin fr-lic-20261124-selpercatinib-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « (3 AMM valides sur 3) » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-selpercatinib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (par exemple via l'API DrugBank)
- Données précliniques ou mécanistiques sur le rôle de RET dans l'hypertension pulmonaire, avec la direction de l'effet
- Revue de la littérature sur les signaux de toxicité pulmonaire ou vasculaire des inhibiteurs de kinases
- Clarification du statut réglementaire actuel et de l'indication d'origine

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Selpercatinib est un inhibiteur sélectif de la kinase RET, dont les autorisations françaises (RETSEVMO) sont aujourd'hui toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RETSEVMO 40 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [RETSEVMO 40 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/retsevmo-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

