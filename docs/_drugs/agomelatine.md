---
layout: default
title: Agomelatine
parent: Prédiction du modèle uniquement (L5)
nav_order: 30
evidence_level: L5
indication_count: 7
monitor_inn: "agomelatine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "neurotic disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type", "Keppen-Lubinsky syndrome"]
last_modified_at: 2026-12-25
description: "Agomelatine : nouvelle indication prédite, Torticolis paroxystique bénin du nourrisson (benign paroxysmal torticollis of infancy) (niveau de preuve L5). Indication d'origine : Non renseignée dans les…"
---

# Agomelatine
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

## Agomélatine : agoniste mélatoninergique et antagoniste 5-HT2C → Torticolis paroxystique bénin du nourrisson (benign paroxysmal torticollis of infancy)
{: .text-alpha }

## Résumé en Une Phrase

L'agomélatine est un antidépresseur agissant sur les récepteurs mélatoninergiques (MT1/MT2) et sérotoninergiques (5-HT2C).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **torticolis paroxystique bénin du nourrisson (benign paroxysmal torticollis of infancy)**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Torticolis paroxystique bénin du nourrisson (benign paroxysmal torticollis of infancy) |
| Score de Prédiction TxGNN | 0.9996 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Agomelatine est (traduction non officielle) : « Agoniste des récepteurs de la mélatonine ; antagoniste des récepteurs de la sérotonine 2c (5-HT2c) ». Texte original en anglais : "Melatonin receptor agonist; Serotonin 2c (5-HT2c) receptor antagonist" ([ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations pharmacologiques connues, l'agomélatine se lie aux récepteurs MT1 et MT2 (mélatonine) ainsi qu'aux récepteurs 5-HT2A, 5-HT2B et 5-HT2C.

Aucun lien mécanistique n'est établi entre ces cibles et le torticolis paroxystique bénin du nourrisson, un trouble pédiatrique du spectre migraineux, probablement de nature canalopathique. Le score élevé du modèle reflète une prédiction computationnelle et non une preuve biologique ou clinique. Cette prédiction doit donc être considérée avec une grande prudence, d'autant que l'utilisation chez le nourrisson soulèverait des questions de sécurité majeures.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Deux AMM pour des spécialités à base d'agomélatine seule figurent dans les données locales : VALDOXAN 25 mg (Les Laboratoires Servier) et AGOMELATINE BIOGARAN 25 mg (Biogaran), toutes deux sous forme de comprimé pelliculé. L'agomélatine est commercialisée en France.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67218369 | VALDOXAN 25 mg, comprimé pelliculé | Comprimé pelliculé | LES LABORATOIRES SERVIER | Active |
| 64798333 | AGOMELATINE BIOGARAN 25 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-agomelatine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de AGOMELATINE BIOGARAN 25 mg, comprimé pelliculé (code CIS 64798333), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> AGOMELATINE BIOGARAN est indiqué dans le traitement des épisodes dépressifs majeurs (c’est-à-dire caractérisés) chez l’adulte.

Source : [AGOMELATINE BIOGARAN 25 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64798333/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 64798333 ; date d'AMM : 2018-08-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-agomelatine-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Les données compilées indiquent des cibles pharmacologiques (récepteurs 5-HT2A, 5-HT2B, 5-HT2C, MT1 et MT2), mais aucune interaction médicamenteuse cliniquement classée n'y figure.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le score du modèle (niveau de preuve L5), sans essai clinique, sans publication ni lien mécanistique plausible. La population visée (nourrissons) ajoute une préoccupation de sécurité importante.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action et analyse d'un éventuel lien avec la physiopathologie de cette affection
- Recherche bibliographique ciblée et études précliniques pertinentes
- Informations de sécurité issues de la notice (mises en garde, contre-indications), et évaluation spécifique du risque en population pédiatrique

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de AGOMELATINE BIOGARAN 25 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [AGOMELATINE BIOGARAN 25 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64798333/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

