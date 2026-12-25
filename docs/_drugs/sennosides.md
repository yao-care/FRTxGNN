---
layout: default
title: Sennosides
parent: Prédiction du modèle uniquement (L5)
nav_order: 698
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Sennosides : nouvelle indication prédite, Hypotrichose simple du cuir chevelu (niveau de preuve L5). Indication d'origine : Non renseignée dans les données de l'AMM"
monitor_inn: "SENNOSIDES"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "primary hereditary glaucoma", "alopecia"]
---

# Sennosides
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Sennosides : Du Traitement Laxatif à l'Hypotrichose Simple du Cuir Chevelu
{: .text-alpha }

## Résumé en Une Phrase

Les sennosides sont des laxatifs stimulants dont l'indication originale n'est pas renseignée dans les données compiled pour ce rapport (l'usage connu est la constipation).
Le modèle TxGNN prédit qu'ils pourraient être efficaces pour l'**hypotrichose simple du cuir chevelu**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données de l'AMM |
| Nouvelle Indication Prédite | Hypotrichose simple du cuir chevelu |
| Score de Prédiction TxGNN | 0,9929 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, les sennosides sont des glycosides d'anthraquinones dont le métabolite, la rhéinanthrone, stimule la motilité colique et la sécrétion de liquide dans le côlon. Ils sont très peu absorbés par voie systémique.

**Aucun lien mécanistique plausible n'est établi** entre cette pharmacologie et la biologie du follicule pileux ou la base génétique de l'hypotrichose héréditaire. Le score élevé (0,9929) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les autres prédictions du modèle vont dans le même sens et ne sont pas davantage étayées : hypotrichose congénitale avec milia, alopécie areata diffuse, alopécie, ainsi que glaucome à angle ouvert et glaucome héréditaire primaire. Pour l'alopécie areata (maladie auto-immune à médiation lymphocytaire T), aucune activité immunomodulatrice des sennosides n'est documentée. Pour les glaucomes, la physiopathologie (résistance à l'écoulement de l'humeur aqueuse, dégénérescence des cellules ganglionnaires) n'a aucun rapport avec le mécanisme des sennosides. Toutes ces prédictions sont de niveau L5, sans essai ni publication.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69149943 | PURSENNIDE 20 mg, comprimé enrobé | Comprimé enrobé | HALEON FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-sennosides-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PURSENNIDE 20 mg, comprimé enrobé (code CIS 69149943), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement symptomatique de courte durée de la constipation occasionnelle.

Source : [PURSENNIDE 20 mg, comprimé enrobé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69149943/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 69149943 ; date d'AMM : 1991-05-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sennosides-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les prédictions reposent uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible.
- Les données de sécurité de la notice font défaut, ce qui bloque l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-sennosides-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La seule AMM française est annulée, et les données de sécurité de la notice font défaut, ce qui bloque l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sennosides-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications).
- Compléter les données sur le mécanisme d'action via DrugBank.
- Identifier une hypothèse biologique plausible reliant les sennosides à la biologie du follicule pileux, avec des données précliniques à l'appui.
- Évaluer la compatibilité des voies d'administration (voie orale actuelle vs voie topique ou autre nécessaire pour les indications envisagées).
- Vérifier le statut réglementaire actuel des sennosides en France.

<!-- review:begin fr-lic-20261106-sennosides-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier le statut réglementaire actuel des sennosides en France (AMM annulée uniquement). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sennosides-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « a seule AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée uniquement) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PURSENNIDE 20 mg, comprimé enrobé est citée | Section sourcée ajoutée | [PURSENNIDE 20 mg, comprimé enrobé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69149943/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

