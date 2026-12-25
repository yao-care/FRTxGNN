---
layout: default
title: Lipegfilgrastim
parent: Prédiction du modèle uniquement (L5)
nav_order: 454
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Lipegfilgrastim : nouvelle indication prédite, Trouble primaire de la libération plaquettaire (primary release disor… (niveau de preuve L5). Indication d'origine : Non disponible dans les données com…"
monitor_inn: "LIPEGFILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "severe nonproliferative diabetic retinopathy", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "diabetic retinopathy"]
---

# Lipegfilgrastim
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **5** 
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

## Lipegfilgrastim : D'un facteur de croissance des neutrophiles à un défaut primaire de sécrétion plaquettaire (prédiction non étayée)
{: .text-alpha }

## Résumé en Une Phrase

Lipegfilgrastim est un analogue pégylé du G-CSF (facteur de stimulation des colonies de granulocytes), commercialisé en France sous le nom LONQUEX, qui stimule la production des neutrophiles.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **trouble primaire de la libération plaquettaire**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non disponible dans les données compilées (texte d'indication vide pour les deux AMM) |
| Nouvelle Indication Prédite | Trouble primaire de la libération plaquettaire (primary release disorder of platelets) |
| Score de Prédiction TxGNN | 0,9993 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Lipegfilgrastim est (traduction non officielle) : « Agoniste du récepteur du facteur de stimulation des colonies de granulocytes ». Texte original en anglais : "Granulocyte colony stimulating factor receptor agonist" ([ChEMBL CHEMBL4594230 (lipegfilgrastim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594230), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, lipegfilgrastim est un analogue pégylé du G-CSF. Il agit sur le récepteur du G-CSF et stimule la prolifération et la différenciation de la lignée neutrophile.

La relation avec la nouvelle indication est **peu plausible sur le plan mécanistique**. Les troubles de la libération plaquettaire sont des défauts qualitatifs de la fonction plaquettaire (granules de sécrétion), et non un déficit en neutrophiles. Aucun lien connu n'existe entre la voie du G-CSF et ce type de défaut.

Le score élevé du modèle (0,9993) provient uniquement d'une prédiction du modèle TxGNN (apprentissage profond). Il ne doit pas être interprété comme une preuve d'efficacité, d'autant que l'absence de données sur le mécanisme d'action d'origine limite l'interprétation de cette prédiction.

### Autres indications prédites (pour information)

| Rang | Maladie prédite | Score TxGNN | Niveau de preuve | Commentaire |
|------|------|------|------|------|
| 2 | Rétinopathie diabétique non proliférative sévère | 0,9991 | L5 | Lien théorique via la mobilisation de progéniteurs endothéliaux ; risque théorique de néovascularisation pathologique, sens de l'effet incertain |
| 3 | Pseudo-maladie de von Willebrand | 0,9991 | L5 | Défaut de GPIbα plaquettaire ; aucun mécanisme plausible |
| 4 | Thrombasthénie de Glanzmann | 0,9991 | L5 | Déficit en intégrine αIIbβ3 ; non adressé par la voie du G-CSF |
| 5 | Rétinopathie diabétique | 0,9975 | L5 | Lien spéculatif ; préoccupation de sécurité en cas de maladie proliférative |

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66910592 | LONQUEX 6 mg/0,6 mL, solution injectable | Solution injectable | TEVA (PAYS-BAS) | Active |
| 64198267 | LONQUEX 6 mg, solution injectable en seringue préremplie | Solution injectable | TEVA (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-lipegfilgrastim-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LONQUEX 6 mg, solution injectable en seringue préremplie (code CIS 64198267), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Lonquex est indiqué chez les adultes et chez les enfants âgés de 2 ans et plus pour la réduction de la durée de la neutropénie et de l’incidence de la neutropénie fébrile chez les patients recevant une chimiothérapie cytotoxique pour une affection maligne (à l’exception de la leucémie myéloïde chronique et des syndromes myélodysplasiques).

Source : [LONQUEX 6 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/lonquex-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 64198267 ; date d'AMM : 2013-07-25 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-lipegfilgrastim-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, et le lien mécanistique avec les troubles plaquettaires n'est pas plausible.
- Les données de sécurité de la notice sont absentes, ce qui bloque toute évaluation de sécurité.

<!-- review:begin fr-lic-20261106-lipegfilgrastim-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les deux AMM françaises sont annulées et les données de sécurité de la notice sont absentes, ce qui bloque toute évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lipegfilgrastim-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice ANSM (téléchargement et analyse du document PDF)
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank)
- Confirmer l'indication originale approuvée, absente des données actuelles
- Réaliser une revue de la littérature et des registres d'essais pour toute indication retenue ; une évaluation préclinique serait nécessaire avant toute avancée
- Pour les indications ophtalmologiques (rétinopathie diabétique), évaluer en priorité le risque pro-angiogénique avant toute étude

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es deux AMM françaises sont annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL4594230 (lipegfilgrastim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594230) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LONQUEX 6 mg, solution injectable en seringue préremplie est citée | Section sourcée ajoutée | [LONQUEX 6 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/lonquex-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

