---
layout: default
title: Benzydamine
parent: Prédiction du modèle uniquement (L5)
nav_order: 99
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
description: "Benzydamine : nouvelle indication prédite, Hyperplasie bénigne de la prostate (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées"
monitor_inn: "BENZYDAMINE"
predicted_indications: ["benign prostatic hyperplasia (disease)"]
---

# Benzydamine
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

## Benzydamine : De l'Indication Non Renseignée à l'Hyperplasie Bénigne de la Prostate
{: .text-alpha }

## Résumé en Une Phrase

La benzydamine est connue comme un anti-inflammatoire non stéroïdien à action locale, mais aucune indication d'origine n'est renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**hyperplasie bénigne de la prostate**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées |
| Nouvelle Indication Prédite | Hyperplasie bénigne de la prostate |
| Score de Prédiction TxGNN | 0,9926 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Non commercialisé (aucune autorisation enregistrée) |
| Nombre d'AMM | 0 (valides : 0) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Benzydamine est (traduction non officielle) : « Inhibiteur de la cyclo-oxygénase ». Texte original en anglais : "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL12610 (benzydamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL12610), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, la benzydamine est un anti-inflammatoire non stéroïdien à action locale, doté de propriétés de type anesthésique local. Son efficacité dans une indication d'origine n'a pas pu être vérifiée, car aucune indication n'est renseignée.

Une hypothèse plausible, mais non vérifiée, est que des effets anti-inflammatoires et stabilisateurs de membrane pourraient soulager des symptômes urinaires bas d'origine inflammatoire. Cette hypothèse n'a pas été testée dans les données disponibles et ne doit pas être considérée comme une preuve en faveur de l'hyperplasie bénigne de la prostate.

Le seul élément de soutien est le score élevé de la prédiction du modèle TxGNN (apprentissage profond) TxGNN (0,9926). La similarité avec l'indication d'origine ne peut pas être évaluée à ce stade.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

La situation des AMM de la benzydamine en France dans les données compilées (BDPM) figure dans l'Aperçu rapide.

<!-- review:begin fr-lic-20261201s-benzydamine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Aucune AMM n'est enregistrée en France pour la benzydamine dans les données compilées (statut : non commercialisé). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-benzydamine-1 -->

## Considérations de Sécurité

Aucune donnée exploitable sur les mises en garde, les contre-indications ou les interactions médicamenteuses n'a été trouvée (aucune interaction identifiée dans la requête effectuée).

Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau de preuve L5), sans essai clinique, sans publication, sans AMM en France et sans données de mécanisme d'action ni de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Obtenir les données sur le mécanisme d'action (par exemple via DrugBank)
- Identifier l'indication d'origine de la benzydamine
- Réaliser une revue de la littérature et des registres d'essais sur la benzydamine et l'hyperplasie bénigne de la prostate
- Évaluer la compatibilité des voies d'administration (la benzydamine est utilisée localement, ce qui doit être confronté à l'indication visée)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL12610 (benzydamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL12610) |
| 2026-12-01 | « aucune AMM, non commercialisé » → renvoi à l'Aperçu rapide | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

