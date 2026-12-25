---
layout: default
title: Ebastine
parent: Prédiction du modèle uniquement (L5)
nav_order: 267
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "ebastine"
predicted_indications: ["coronary artery disease", "myocardial ischemia"]
description: "Ebastine : nouvelle indication prédite, Maladie coronarienne (coronary artery disease) (niveau de preuve L5). En France, AMM dans la BDPM : 16 (valides : 15)"
---

# Ebastine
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

## Ebastine: Maladie coronarienne (coronary artery disease)
{: .text-alpha }

## Résumé en Une Phrase

Ebastine est un antihistaminique H1 de deuxième génération, initialement utilisé pour le traitement de la rhinite allergique, de la rhinite vasomotrice et de l'urticaire idiopathique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **maladie coronarienne** (et, de façon corrélée, l'**ischémie myocardique**).
Aucun essai clinique ni aucune publication ne soutient actuellement cette direction : la prédiction repose uniquement sur le score du modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Maladie coronarienne (coronary artery disease) |
| Score de Prédiction TxGNN | 0.9918 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 15 sur 16) |
| Nombre d'AMM | 16 (valides : 15) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Ebastine est (traduction non officielle) : « Agoniste inverse des récepteurs H1 de l'histamine ». Texte original en anglais : "Histamine H1 receptor inverse agonist" ([ChEMBL CHEMBL305660 (ebastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL305660), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations générales connues, l'ebastine est un antihistaminique H1 de deuxième génération. Son efficacité dans les affections allergiques est établie, mais ce rapport ne dispose d'aucune donnée sur son mécanisme dans le domaine cardiovasculaire.

Un lien hypothétique, non vérifié, pourrait être le rôle de l'histamine et des mastocytes dans le vasospasme coronarien, l'inflammation de l'athérosclérose et les lésions d'ischémie-reperfusion, que le blocage des récepteurs H1 pourrait moduler. Ce raisonnement est spéculatif et n'est étayé par aucune des données compilées pour ce rapport.

La seconde prédiction, l'**ischémie myocardique** (score de 0,9910), est très proche de la première. Les deux scores proviennent du modèle TxGNN (deep learning) et peuvent refléter des similitudes apprises entre maladies voisines, et non des preuves biologiques ; ils ne constituent donc pas des signaux indépendants. Par ailleurs, l'ebastine et son métabolite actif, la carébastine, sont associés à des préoccupations d'allongement de l'intervalle QT à forte exposition, ce qui appelle à la prudence dans une population cardiaque.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte des indications approuvées n'est pas renseigné.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62338553 | EBASTINE ARROW 10 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 64894972 | EBASTINE BIOGARAN 10 mg, comprimé orodispersible | Comprimé orodispersible | BIOGARAN | Active |
| 69272860 | EBASTINE ZENTIVA 10 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 63385125 | EBASTINE ARROW LAB 10 mg, comprimé orodispersible | Comprimé orodispersible | ARROW GENERIQUES | Active |
| 61147189 | EBASTINE CRISTERS 10 mg, comprimé orodispersible | Comprimé orodispersible | CRISTERS | Active |
| 67007518 | EBASTINE EG 10 mg, comprimé orodispersible | Comprimé orodispersible | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 62500165 | EBASTINE ZYDUS 10 mg, comprimé orodispersible | Comprimé orodispersible | ZYDUS FRANCE | Active |
| 66522013 | EBASTINE VIATRIS 10 mg comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 63951694 | KESTIN 10 mg, comprimé pelliculé | Comprimé pelliculé | ALMIRALL | Active |
| 61410569 | EBASTINE TEVA 10 mg, comprimé orodispersible | Comprimé orodispersible | TEVA SANTE | Active |
| 63368115 | EBASTINE BIOGARAN 10 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 61354444 | EBASTINE SANDOZ 10 mg, comprimé orodispersible | Comprimé orodispersible | SANDOZ | Active |
| 64579019 | KESTINLYO 10 mg, lyophilisat oral | Lyophilisat | ALMIRALL | Active |
| 62199609 | EBASTINE ZENTIVA 10 mg, comprimé orodispersible | Comprimé orodispersible | ZENTIVA FRANCE | Active |
| 60582092 | EBASTINE VIATRIS 10 mg, comprimé orodispersible | Comprimé orodispersible | VIATRIS SANTE | Active |
| 64828463 | EBASTINE ARROW 10 mg, comprimé orodispersible | Comprimé orodispersible | ARROW GENERIQUES | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-ebastine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de EBASTINE VIATRIS 10 mg, comprimé orodispersible (code CIS 60582092), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement symptomatique de :
> · la rhinite allergique saisonnière et perannuelle,
> · l'urticaire.

Source : [EBASTINE VIATRIS 10 mg, comprimé orodispersible — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60582092/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60582092 ; date d'AMM : 2014-01-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ebastine-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Point d'attention lié à la nouvelle indication : l'allongement possible de l'intervalle QT à forte exposition (ebastine et carébastine) constitue une considération de sécurité cardiovasculaire importante pour une population atteinte de maladie coronarienne. La recherche d'interactions médicamenteuses n'a retourné aucun résultat.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle TxGNN (deep learning, niveau L5), sans essai clinique ni publication. Les deux indications cardiovasculaires prédites sont probablement corrélées, et le risque d'allongement du QT plaide pour la prudence. Le médicament est commercialisé en France.

<!-- review:begin fr-lic-20261106-ebastine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le médicament est commercialisé en France (16 AMM valides sur 16). » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ebastine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (consultation de DrugBank) et analyse du lien mécanistique avec la pathologie coronarienne
- Notice officielle de l'ANSM (mises en garde et contre-indications), indispensable avant toute évaluation de sécurité
- Revue de la littérature préclinique et clinique sur l'histamine, les mastocytes et la maladie coronarienne
- Évaluation de la sécurité cardiaque (QT) de l'ebastine et de la carébastine
- Clarification du statut réglementaire en France : médicament commercialisé

<!-- review:begin fr-lic-20261106-ebastine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France : médicament commercialisé, 16 AMM valides sur 16 » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ebastine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (16 AMM valides sur 16) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « 16 AMM valides sur 16 » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL305660 (ebastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL305660) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de EBASTINE VIATRIS 10 mg, comprimé orodispersible est citée | Section sourcée ajoutée | [EBASTINE VIATRIS 10 mg, comprimé orodispersible — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60582092/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

