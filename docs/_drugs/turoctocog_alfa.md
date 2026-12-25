---
layout: default
title: Turoctocog Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 795
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "TUROCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency", "thrombotic thrombocytopenic purpura", "hereditary thrombocytosis with transverse limb defect"]
description: "Turoctocog Alfa : nouvelle indication prédite, Trouble primaire de la libération plaquettaire (primary release disorder of platelets) (niveau de preuve L5). Indication d'origine : Non renseignée dans…"
---

# Turoctocog Alfa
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

## Turoctocog Alfa: Trouble primaire de la libération plaquettaire (primary release disorder of platelets)
{: .text-alpha }

## Résumé en Une Phrase

Turoctocog alfa est un facteur VIII de la coagulation recombinant, initialement utilisé pour le traitement de l'hémophilie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **trouble primaire de la libération plaquettaire**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Trouble primaire de la libération plaquettaire (primary release disorder of platelets) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 6 sur 6) |
| Nombre d'AMM | 6 (valides : 6) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Turoctocog Alfa est (traduction non officielle) : « Protéine exogène facteur VIII de coagulation ». Texte original en anglais : "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL2108286 (turoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108286), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, turoctocog alfa est un facteur VIII recombinant de substitution, dont l'efficacité dans l'hémophilie (déficit en facteur VIII) repose sur la restauration de l'activité de ce cofacteur de la coagulation.

Pour le trouble primaire de la libération plaquettaire, le lien mécanistique est **faible**. Il s'agit d'un défaut intrinsèque de la fonction plaquettaire (sécrétion des granules ou signalisation), que l'apport de facteur VIII ne corrige pas. Le score élevé vient du modèle TxGNN (deep learning) et peut refléter des similitudes apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les autres prédictions du modèle présentent le même constat. La plupart concernent des anomalies plaquettaires (thrombasthénie de Glanzmann, syndrome de Scott, pseudo-maladie de von Willebrand, défaut des récepteurs du collagène, thrombopénie constitutionnelle) non corrigées par le facteur VIII. La seule piste biologiquement plausible est le **déficit acquis en facteur de coagulation** (par exemple l'hémophilie A acquise), mais les inhibiteurs neutralisent généralement le FVIII exogène, ce qui fait préférer des agents de contournement. Le purpura thrombotique thrombocytopénique et la thrombocytose héréditaire avec malformation des membres posent en outre une question de sécurité (risque prothrombotique théorique). L'entité « flood factor deficiency » semble être un artefact d'ontologie ou une erreur de nomenclature.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64266526 | NOVOEIGHT 3000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | NOVO NORDISK (DANEMARK) | Active |
| 67582344 | NOVOEIGHT 1500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | NOVO NORDISK (DANEMARK) | Active |
| 65044350 | NOVOEIGHT 1000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | NOVO NORDISK (DANEMARK) | Active |
| 66990599 | NOVOEIGHT 250 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | NOVO NORDISK (DANEMARK) | Active |
| 62333524 | NOVOEIGHT 2000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | NOVO NORDISK (DANEMARK) | Active |
| 68274043 | NOVOEIGHT 500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | NOVO NORDISK (DANEMARK) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le titulaire est NOVO NORDISK (Danemark) pour l'ensemble des AMM.

<!-- review:begin fr-lic-20261106-turoctocog_alfa-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une sixième AMM (68274043, NOVOEIGHT 500 UI) est également annulée. Le titulaire est NOVO NORDISK (Danemark) pour l'ensemble des AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-turoctocog_alfa-1 -->

<!-- review:begin fr-lsmpc-20261225-turoctocog_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NOVOEIGHT 2000 UI, poudre et solvant pour solution injectable (code CIS 62333524), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement et prophylaxie des épisodes hémorragiques chez les patients présentant une hémophilie A (déficit congénital en facteur VIII).
> NovoEight peut être utilisé à tout âge.

Source : [NOVOEIGHT 2000 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/novoeight-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62333524 ; date d'AMM : 2013-11-13 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-turoctocog_alfa-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées pour ce rapport.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle TxGNN (deep learning) (niveau L5), sans essai ni publication. Le mécanisme est biologiquement peu plausible pour les pathologies plaquettaires. Le médicament est commercialisé en France (6 AMM valides sur 6).

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications issues de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Les données détaillées sur le mécanisme d'action (DrugBank)
- Une revue ciblée de la littérature et des registres d'essais pour le déficit acquis en facteur de coagulation, seule piste plausible
- La clarification de l'entité « flood factor deficiency » et une évaluation du risque thrombotique

<!-- review:begin fr-lic-20261106-turoctocog_alfa-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La clarification de l'entité « flood factor deficiency » et une évaluation du risque thrombotique / La confirmation de la disponibilité du produit, compte tenu du statut « annulé uniquement » » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-turoctocog_alfa-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Une sixième AMM (68274043, NOVOEIGHT 500 UI) est également annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « La confirmation de la disponibilité du produit, compte tenu du statut « annulé uniquement » » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL2108286 (turoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108286) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NOVOEIGHT 2000 UI, poudre et solvant pour solution injectable est citée | Section sourcée ajoutée | [NOVOEIGHT 2000 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/novoeight-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

