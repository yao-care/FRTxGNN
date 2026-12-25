---
layout: default
title: Sulprostone
parent: Prédiction du modèle uniquement (L5)
nav_order: 724
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Sulprostone : nouvelle indication prédite, Cataracte tétanique (tetanic cataract) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM"
monitor_inn: "SULPROSTONE"
predicted_indications: ["tetanic cataract", "diabetes mellitus type 2 associated cataract", "immature cataract", "craniostenosis cataract", "mature cataract", "nuclear senile cataract", "cortical cataract", "senile cataract", "diabetic cataract", "diabetic retinopathy"]
drugbank_id: DB12708
---

# Sulprostone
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

## Sulprostone : D'un utérotonique à la cataracte tétanique (prédiction du modèle uniquement)
{: .text-alpha }

## Résumé en Une Phrase

Sulprostone est un agoniste sélectif des récepteurs EP1/EP3 de la prostaglandine E2, dont l'indication d'origine n'est pas documentée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **cataracte tétanique**, avec un score élevé mais **aucun essai clinique** et **aucune publication** à l'appui.
Cette prédiction repose donc uniquement sur le modèle.

<!-- review:begin fr-lic-20261106-sulprostone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Sulprostone est un agoniste sélectif des récepteurs EP1/EP3 de la prostaglandine E2, dont l'indication d'origine n'est pas documentée dans les données compilées pour ce rapport (son autorisation française est aujourd'hui annulée). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sulprostone-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM |
| Nouvelle Indication Prédite | Cataracte tétanique (tetanic cataract) |
| Score de Prédiction TxGNN | 0,9986 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, le sulprostone est un agoniste des récepteurs EP1/EP3 de la prostaglandine E2, à activité utérotonique, sans historique de développement en ophtalmologie.

La cataracte tétanique est habituellement associée à l'hypocalcémie ou à l'hypoparathyroïdie. Aucun mécanisme documenté ne relie le sulprostone à cette affection, et le lien ne peut pas être évalué faute de données sur le mécanisme d'action d'origine.

Le même score (0,9986) est attribué à plusieurs sous-types de cataracte. Cela suggère que le score du modèle TxGNN (deep learning) peut refléter des similarités apprises entre maladies apparentées, et non une preuve biologique, plutôt qu'un mécanisme propre à la cataracte tétanique. La prédiction doit donc être interprétée avec une grande prudence.

**Autres indications prédites (toutes de niveau L5, sans essai ni publication, décision Hold) :**

| Rang | Indication prédite | Score TxGNN |
|------|------|------|
| 2 | Cataracte associée au diabète de type 2 | 0,9986 |
| 3 | Cataracte immature | 0,9986 |
| 4 | Cataracte avec craniosténose | 0,9986 |
| 5 | Cataracte mature | 0,9986 |
| 6 | Cataracte sénile nucléaire | 0,9985 |
| 7 | Cataracte corticale | 0,9985 |
| 8 | Cataracte sénile | 0,9984 |
| 9 | Cataracte diabétique | 0,9982 |
| 10 | Rétinopathie diabétique | 0,9967 |

Pour la rétinopathie diabétique, un rationnel biologique est concevable (la signalisation de la PGE2 via les récepteurs EP intervient dans l'inflammation rétinienne et la perméabilité vasculaire). Cependant, l'agonisme EP1/EP3 pourrait aggraver la pathologie plutôt que l'améliorer. Pour la cataracte sénile, les analogues de prostaglandines utilisés en ophtalmologie (glaucome, surtout via le récepteur FP) ne soutiennent pas cette indication et ont été associés à d'autres effets oculaires indésirables, comme l'œdème maculaire cystoïde.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61722693 | NALADOR 500 microgrammes, lyophilisat pour usage parentéral | Lyophilisat pour usage parentéral | TEOFARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-sulprostone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NALADOR 500 microgrammes, lyophilisat pour usage parentéral (code CIS 61722693), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Interruption de grossesse pour motif médical au cours du deuxième trimestre. Expulsion du contenu utérin en cas d’avortement incomplet, môle hydatiforme ou mort fœtale in utero.
> · Hémorragie du post-partum par atonie utérine résistant à un traitement de première intention par l’ocytocine.

Source : [NALADOR 500 microgrammes, lyophilisat pour usage parentéral — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61722693/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61722693 ; date d'AMM : 1985-11-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sulprostone-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Les données compilées ne contiennent aucune mise en garde, contre-indication ni interaction médicamenteuse exploitable.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, avec un lien mécanistique non plausible en l'état.
- L'absence de données de sécurité issues de la notice constitue un point bloquant pour toute évaluation ultérieure.

<!-- review:begin fr-lic-20261106-sulprostone-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, avec un lien mécanistique non plausible en l'état. Le produit n'est plus commercialisé en France (AMM annulée) et n'a aucun historique de développement ophtalmologique. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sulprostone-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle de l'ANSM (mises en garde, contre-indications, indications d'origine).
- Obtenir les données sur le mécanisme d'action (par exemple via DrugBank) afin d'évaluer un lien mécanistique.
- Mener une revue de la littérature préclinique sur les récepteurs EP1/EP3 dans le cristallin et l'œil.
- Évaluer la compatibilité de la voie d'administration (parentérale actuellement, alors que les affections oculaires nécessiteraient probablement une voie locale).
- Prioriser éventuellement les indications oculaires où un rationnel biologique est plus plausible, tout en évaluant le risque d'aggravation.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (son autorisation française est aujourd'hui annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Le produit n'est plus commercialisé en France (AMM annulée) et n'a aucun historique de développement ophtalmologique » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NALADOR 500 microgrammes, lyophilisat pour usage parentéral est citée | Section sourcée ajoutée | [NALADOR 500 microgrammes, lyophilisat pour usage parentéral — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61722693/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

