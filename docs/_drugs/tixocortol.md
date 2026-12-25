---
layout: default
title: Tixocortol
parent: Prédiction du modèle uniquement (L5)
nav_order: 767
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Tixocortol : nouvelle indication prédite, Lymphome T cutané primitif (niveau de preuve L5). Indication d'origine : Non précisée dans les données compilées pour ce rapport"
monitor_inn: "TIXOCORTOL"
predicted_indications: ["primary cutaneous T-cell lymphoma", "acute lymphoblastic leukemia (disease)"]
drugbank_id: DB09091
---

# Tixocortol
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

## Tixocortol : D'un corticoïde local à usage nasal au Lymphome T cutané primitif
{: .text-alpha }

## Résumé en Une Phrase

Tixocortol (généralement sous forme de pivalate de tixocortol) est un corticoïde de synthèse à activité anti-inflammatoire locale, commercialisé en France sous forme de suspension nasale.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **lymphome T cutané primitif**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non précisée dans les données compilées pour ce rapport |
| Nouvelle Indication Prédite | Lymphome T cutané primitif |
| Score de Prédiction TxGNN | 0,9953 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 8 sur 9) |
| Nombre d'AMM | 9 (valides : 8) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, le tixocortol est un corticoïde de synthèse, dérivé de l'hydrocortisone, à activité anti-inflammatoire topique.

Les corticoïdes topiques sont un traitement cutané dirigé reconnu par les recommandations pour les stades précoces du mycosis fongoïde, le lymphome T cutané primitif le plus fréquent. Par ailleurs, la signalisation du récepteur des glucocorticoïdes peut induire l'apoptose des cellules lymphoïdes. Il existe donc un argument plausible au niveau de la classe pharmacologique.

Cette prédiction reste toutefois prudente : aucune donnée spécifique au tixocortol n'a été fournie. Le score élevé du modèle reflète probablement l'appartenance à la classe des corticoïdes plutôt qu'une preuve propre à ce médicament. Le pivalate de tixocortol est d'ailleurs surtout connu comme marqueur de dépistage des allergies de contact, plus que comme agent thérapeutique.

**Seconde prédiction du modèle (non retenue comme indication principale) :** la leucémie aiguë lymphoblastique (score 0,9921, niveau L5). Les glucocorticoïdes systémiques (prednisone, dexaméthasone) sont un pilier de son traitement, mais la pharmacologie du tixocortol (action locale, faible activité systémique) est mal adaptée à une hémopathie maligne systémique. Cette piste ne doit pas être poursuivie en l'état.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67515694 | TIXOCORTOL EG 1%, suspension nasale | Suspension | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 65832411 | PIVALONE 1 POUR CENT, suspension nasale | Suspension | PFIZER HOLDING FRANCE | Active |
| 62509748 | TIXOCORTOL ZENTIVA 1 %, suspension nasale | Suspension | ZENTIVA FRANCE | Active |
| 63016772 | TIXOCORTOL TEVA 1 %, suspension nasale | Suspension | TEVA (PAYS-BAS) | Active |
| 63598970 | TIXOCORTOL BIOGARAN 1 %, suspension nasale | Suspension | BIOGARAN | Active |
| 65688427 | TIXOCORTOL ARROW 1 %, suspension nasale | Suspension | ARROW GENERIQUES | Active |
| 69525705 | TIXOCORTOL VIATRIS 1%, suspension nasale | Suspension | VIATRIS SANTE | Active |
| 64835493 | TRUE TEST 36, patch pour test épicutané | Patch(s) | SMARTPRACTICE DENMARK (DANEMARK) | Active |
| 65124483 | THIOVALONE, suspension pour pulvérisation buccale | Suspension pour pulvérisation | PFIZER HOLDING FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-tixocortol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TIXOCORTOL ZENTIVA 1 %, suspension nasale (code CIS 62509748), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Manifestations inflammatoires et allergiques du rhino-pharynx: rhinites allergiques, rhinites saisonnières, rhinites congestives aiguës et chroniques, rhinites vaso-motrices.

Source : [TIXOCORTOL ZENTIVA 1 %, suspension nasale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62509748/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62509748 ; date d'AMM : 2018-12-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tixocortol-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication spécifiques au tixocortol. Les données de sécurité de la notice sont manquantes, ce qui bloque toute évaluation de sécurité.
- La piste de la leucémie aiguë lymphoblastique est pharmacologiquement peu crédible pour un corticoïde à action locale.

<!-- review:begin fr-lic-20261106-tixocortol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les deux AMM françaises sont annulées, et les données de sécurité de la notice sont manquantes, ce qui bloque toute évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tixocortol-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice ANSM (mises en garde et contre-indications)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Revue de la littérature sur le pivalate de tixocortol dans le lymphome T cutané, et comparaison avec les corticoïdes topiques déjà établis
- Évaluation de la compatibilité de la voie d'administration (formulation nasale actuelle contre besoin d'une application cutanée)

<!-- review:begin fr-lic-20261106-tixocortol-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Évaluation de la compatibilité de la voie d'administration (formulation nasale actuelle contre besoin d'une application cutanée) / Justification de l'intérêt d'un médicament dont les AMM sont annulées par rapport aux alternatives disponibles » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tixocortol-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es deux AMM françaises sont annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Justification de l'intérêt d'un médicament dont les AMM sont annulées par rapport aux alternatives disponibles » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TIXOCORTOL ZENTIVA 1 %, suspension nasale est citée | Section sourcée ajoutée | [TIXOCORTOL ZENTIVA 1 %, suspension nasale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62509748/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

