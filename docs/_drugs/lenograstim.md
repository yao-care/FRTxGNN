---
layout: default
title: Lenograstim
parent: Prédiction du modèle uniquement (L5)
nav_order: 443
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "lenograstim"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "pseudo-von Willebrand disease", "severe nonproliferative diabetic retinopathy"]
description: "Lenograstim : nouvelle indication prédite, Trouble de libération plaquettaire primaire (primary release disorder of platelets) (niveau de preuve L5). Indication d'origine : Non renseignée dans les do…"
---

# Lenograstim
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Lenograstim: Trouble de libération plaquettaire primaire (primary release disorder of platelets)
{: .text-alpha }

## Résumé en Une Phrase

Le lénograstim est un facteur de croissance des granulocytes (G-CSF recombinant glycosylé). Les données compilées pour ce rapport ne précisent pas son indication d'origine, car le texte d'indication des deux AMM françaises est vide.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **trouble de libération plaquettaire primaire**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Trouble de libération plaquettaire primaire (primary release disorder of platelets) |
| Score de Prédiction TxGNN | 0.9991 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 5) |
| Nombre d'AMM | 5 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Lenograstim est (traduction non officielle) : « Agoniste du récepteur du facteur de stimulation des colonies de granulocytes ». Texte original en anglais : "Granulocyte colony stimulating factor receptor agonist" ([ChEMBL CHEMBL2109128 (lenograstim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109128), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le lénograstim est un G-CSF recombinant qui se fixe au récepteur du G-CSF pour favoriser la prolifération et la différenciation des neutrophiles. Son action porte sur la lignée granulocytaire.

**La prédiction ne repose sur aucun lien mécanistique clair.** Les troubles de libération plaquettaire sont des défauts qualitatifs de la fonction plaquettaire (sécrétion des granules, signalisation altérée). Le G-CSF n'a pas d'effet établi sur la libération des granules ou sur la fonction plaquettaire. Le score élevé (0,9991) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les trois autres prédictions de même nature ne sont pas mieux soutenues :
- **Thrombasthénie de Glanzmann** (0.9989) : déficit de l'intégrine αIIbβ3, sans lien connu avec le G-CSF.
- **Pseudo-maladie de von Willebrand** (0.9989) : mutation gain de fonction de la GPIbα, sans voie reliant le médicament à l'interaction GPIb-VWF.
- **Rétinopathie diabétique non proliférante sévère** (0.9961) : lien seulement spéculatif (mobilisation de cellules progénitrices endothéliales, neuroprotection), avec un risque théorique de mobilisation de cellules pro-angiogéniques. Des traitements standards bien établis existent déjà.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66807418 | GRANOCYTE 13 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seri… | Poudre et solvant pour solution injectable pour perfusion | CHUGAI PHARMA FRANCE | Active |
| 65066667 | GRANOCYTE 34 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seri… | Poudre et solvant pour solution injectable pour perfusion | CHUGAI PHARMA FRANCE | Active |
| 63992157 | GRANOCYTE 34 Millions UI/ML, poudre et solvant pour solution injectable/perfusion en seri… | Poudre et solvant | DIFARMED (ESPAGNE) | Abrogée |
| 68179481 | GRANOCYTE 34 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seri… | Poudre et solvant | BB FARMA (ITALIE) | Abrogée |
| 69826879 | GRANOCYTE 34 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seri… | Poudre et solvant | PHARMA LAB | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-lenograstim-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de GRANOCYTE 34 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seringue préremplie (code CIS 65066667), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> GRANOCYTE est indiqué chez les adultes, les adolescents et les enfants de plus de 2 ans dans :
> 1) La réduction de la durée des neutropénies chez les patients (avec néoplasie non myéloïde) recevant une thérapie myélosuppressive suivie de greffe de moelle osseuse et présentant un risque accru de neutropénies sévères et prolongées.
> 2) La réduction de la durée des neutropénies sévères et des complications associées chez les patients au cours des chimiothérapies établies, connues pour être associées à une incidence significative de neutropénies fébriles.
> 3) La mobilisation des cellules souches hématopoïétiques dans le sang périphérique (PBPCs : Peripheral Blood Progenitor Cells), chez les patients et chez les donneurs sains.

Source : [GRANOCYTE 34 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seringue préremplie — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/65066667/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 65066667 ; date d'AMM : 1996-12-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-lenograstim-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées, et aucune contre-indication issue du graphe de connaissances n'est rapportée. Cela ne vaut pas absence de risque, les données de la notice n'ayant pas pu être exploitées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et sans lien mécanistique plausible entre un G-CSF et les troubles de la fonction plaquettaire.
- Les données de sécurité de la notice sont absentes, ce qui bloque toute évaluation de sécurité.

<!-- review:begin fr-lic-20261106-lenograstim-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le médicament n'a plus d'AMM valide en France, et les données de sécurité de la notice sont absentes, ce qui bloque toute évaluation de sécurité. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lenograstim-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle de l'ANSM (mises en garde, contre-indications, indications d'origine).
- Obtenir les données sur le mécanisme d'action depuis DrugBank.
- Réaliser une recherche bibliographique ciblée pour identifier d'éventuelles données précliniques ou cliniques sur le G-CSF et la fonction plaquettaire.
- Clarifier la situation réglementaire et la faisabilité d'un développement ou d'un accès au produit.
- Si une piste est poursuivie, privilégier des études de mécanisme avant toute étude clinique.

<!-- review:begin fr-lic-20261106-lenograstim-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire (AMM annulées) et la faisabilité d'un développement ou d'un accès au produit. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lenograstim-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « e médicament n'a plus d'AMM valide en France, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL2109128 (lenograstim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109128) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de GRANOCYTE 34 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seringue préremplie est citée | Section sourcée ajoutée | [GRANOCYTE 34 Millions UI/ml, poudre et solvant pour solution injectable/perfusion en seringue préremplie — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/65066667/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

