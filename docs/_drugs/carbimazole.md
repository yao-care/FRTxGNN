---
layout: default
title: Carbimazole
parent: Prédiction du modèle uniquement (L5)
nav_order: 140
evidence_level: L5
indication_count: 2
monitor_inn: "CARBIMAZOLE"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
last_modified_at: 2026-12-25
description: "Carbimazole : nouvelle indication prédite, Résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta des hormones thyroïdiennes (resistance to th… (niveau de preuve L5). Indication d…"
---

# Carbimazole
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

## Carbimazole : inhibiteur de la synthèse des hormones thyroïdiennes → résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta des hormones thyroïdiennes (resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta)
{: .text-alpha }

## Résumé en Une Phrase

Le carbimazole est une prodrogue du méthimazole, un antithyroïdien de synthèse.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta des hormones thyroïdiennes (resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta)**.
Aucun essai clinique n'est enregistré et une seule publication (un rapport de cas) est disponible ; le niveau de preuve reste donc celui d'une simple prédiction du modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta des hormones thyroïdiennes (resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta) |
| Score de Prédiction TxGNN | 0,9971 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Carbimazole est (traduction non officielle) : « Inhibiteur de la thyroperoxydase ». Texte original en anglais : "Thyroid peroxidase inhibitor" ([ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, le carbimazole est transformé en méthimazole, qui inhibe la thyroperoxydase et réduit la production d'hormones thyroïdiennes.

Dans la résistance aux hormones thyroïdiennes de type bêta, le problème n'est pas un excès de production mais une sensibilité tissulaire réduite, avec une T4 libre élevée et une TSH non freinée. Réduire la synthèse hormonale pourrait, en théorie, abaisser la T4 et la T3 circulantes.

Cependant, ce raisonnement est fragile. La baisse des hormones lèverait le rétrocontrôle négatif et ferait monter la TSH, avec un risque d'aggravation du goitre et de stimulation des cellules thyréotropes. Des tissus déjà en situation d'hypothyroïdie relative (hypophyse, certains tissus périphériques) pourraient être davantage touchés. Les antithyroïdiens ne sont généralement pas recommandés dans cette affection. Le score élevé reflète probablement une proximité dans le réseau de termes liés à la thyroïde plutôt qu'un véritable lien thérapeutique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [24165508](https://pubmed.ncbi.nlm.nih.gov/24165508/) | 2013 | Rapport de cas | BMJ Case Reports | Jeune homme avec T4 libre élevée (25–35,7 pmol/L) et TSH non freinée (6,78–22,1 mIU/L) pendant dix ans, pris à tort pour une hyperthyroïdie et traité par carbimazole de façon intermittente ; discussion du diagnostic différentiel |

Cette publication décrit un cas de diagnostic différentiel et ne démontre pas d'efficacité du carbimazole dans cette affection.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61451683 | NEO-MERCAZOLE 20 mg, comprimé | Comprimé | AMDIPHARM | Active |
| 63839179 | NEO-MERCAZOLE 5 mg, comprimé | Comprimé | AMDIPHARM | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-carbimazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NEO-MERCAZOLE 20 mg, comprimé (code CIS 61451683), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> NEO-MERCAZOLE est indiqué dans le traitement des hyperthyroïdies chez l'adulte et l'enfant.

Source : [NEO-MERCAZOLE 20 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61451683/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61451683 ; date d'AMM : 1988-02-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-carbimazole-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Sur le plan théorique, un traitement antithyroïdien dans la résistance aux hormones thyroïdiennes pourrait augmenter la TSH et aggraver un goitre.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique et avec un seul rapport de cas non probant. Le mécanisme d'action du carbimazole va plutôt à l'encontre d'un bénéfice dans cette affection.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action
- Mises en garde et contre-indications issues de la notice ANSM
- Études cliniques ou physiopathologiques ciblant directement cette affection
- Évaluation spécialisée du risque d'élévation de la TSH et d'aggravation du goitre

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NEO-MERCAZOLE 20 mg, comprimé est citée | Section sourcée ajoutée | [NEO-MERCAZOLE 20 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61451683/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

