---
layout: default
title: Sorbitol
parent: Prédiction du modèle uniquement (L5)
nav_order: 710
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Sorbitol : nouvelle indication prédite, Hyperthermie maligne induite par l'effort (niveau de preuve L5). Indication d'origine : Non renseignée dans les AMM disponibles"
monitor_inn: "SORBITOL"
predicted_indications: ["exercise-induced malignant hyperthermia"]
---

# Sorbitol
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Sorbitol : De l'indication originale non renseignée à l'hyperthermie maligne induite par l'effort
{: .text-alpha }

## Résumé en Une Phrase

Le sorbitol est un polyol (alcool de sucre) à action osmotique ; aucune indication d'origine n'est renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hyperthermie maligne induite par l'effort**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les AMM disponibles |
| Nouvelle Indication Prédite | Hyperthermie maligne induite par l'effort |
| Score de Prédiction TxGNN | 0,9940 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Le sorbitol est connu comme un alcool de sucre à effet osmotique, mais aucune indication d'origine n'est enregistrée, ce qui empêche de confronter la prédiction à la pharmacologie connue du produit.

L'hyperthermie maligne est un trouble de la régulation calcique du muscle squelettique (par exemple, dysfonction de RYR1), déclenché par les anesthésiques volatils ou la succinylcholine. Aucun lien mécanistique n'est étayé par les données disponibles entre l'action osmotique du sorbitol et cette physiopathologie ; toute relation resterait spéculative et nécessiterait une validation biologique indépendante.

Le score élevé (0,9940) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Il ne doit pas être interprété comme une preuve clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67851645 | SORBITOL DELALANDE 5 g, poudre pour solution buvable en sachet-dose | Poudre pour solution buvable | ZENTIVA FRANCE | Active |
| 64714196 | SORBITOL H2 PHARMA 5 g, poudre pour solution buvable en sachet | Poudre pour solution buvable | H2 PHARMA | Active |
| 67939789 | HEPARGITOL, poudre orale en sachet bipoche | Poudre et poudre | ELERTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261201s-sorbitol-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les trois AMM sont valides : 3 autorisations valides sur 3 sont actuellement recensées et le médicament est commercialisé. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-sorbitol-1 -->

<!-- review:begin fr-lsmpc-20261225-sorbitol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SORBITOL H2 PHARMA 5 g, poudre pour solution buvable en sachet (code CIS 64714196), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement symptomatique des troubles dyspeptiques
> · Traitement d’appoint de la constipation

Source : [SORBITOL H2 PHARMA 5 g, poudre pour solution buvable en sachet — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64714196/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 64714196 ; date d'AMM : 1995-01-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sorbitol-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie du graphe PrimeKG, et non texte de notice) : ulcère gastroduodénal actif.
- **Interactions Médicamenteuses** (2 interactions identifiées) :
  - **Tolévamer** : niveau **Majeur**
  - **Lamivudine** : niveau Modéré

Les mises en garde et contre-indications issues de la notice n'ont pas pu être exploitées ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique démontré. Par ailleurs, les données de sécurité issues de la notice font défaut.

<!-- review:begin fr-lic-20261201s-sorbitol-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Par ailleurs, les 3 AMM françaises sont valides (3 sur 3), mais les données de sécurité issues de la notice font défaut. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-sorbitol-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice (mises en garde et contre-indications) auprès de l'ANSM, étape bloquante pour le criblage de sécurité
- Obtenir les données sur le mécanisme d'action (par exemple via DrugBank)
- Documenter l'indication d'origine du sorbitol
- Réaliser une revue de la littérature et des registres d'essais pour l'hyperthermie maligne
- Mener une validation biologique indépendante de tout lien avec la régulation calcique musculaire
- Évaluer la compatibilité des voies d'administration et la similarité avec l'indication d'origine (actuellement en attente)
- Clarifier la pertinence de la contre-indication « ulcère gastroduodénal actif » et de l'interaction majeure avec le tolévamer

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-01 | « trois AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « 3 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SORBITOL H2 PHARMA 5 g, poudre pour solution buvable en sachet est citée | Section sourcée ajoutée | [SORBITOL H2 PHARMA 5 g, poudre pour solution buvable en sachet — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64714196/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

