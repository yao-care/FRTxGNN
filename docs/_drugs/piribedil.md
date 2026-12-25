---
layout: default
title: Piribedil
parent: Prédiction du modèle uniquement (L5)
nav_order: 610
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Piribedil : nouvelle indication prédite, Dystrophie rétinienne avec ou sans anomalies extraoculaires (niveau de preuve L5). Indication d'origine : Maladie de Parkinson / syndrome parkinsonien (texte …"
monitor_inn: "piribedil"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "paralysis agitans, juvenile, of Hunt", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "PLA2G6-associated neurodegeneration"]
---

# Piribedil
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

## Piribédil : De la maladie de Parkinson à la dystrophie rétinienne avec ou sans anomalies extraoculaires
{: .text-alpha }

## Résumé en Une Phrase

Le piribédil est un agoniste dopaminergique, initialement utilisé pour le traitement de la maladie de Parkinson et des syndromes parkinsoniens.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **dystrophie rétinienne avec ou sans anomalies extraoculaires**, mais **aucun essai clinique** et **une seule publication** (sans lien direct avec le médicament) soutiennent actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Maladie de Parkinson / syndrome parkinsonien (texte d'indication de l'AMM non renseigné dans les données compilées) |
| Nouvelle Indication Prédite | Dystrophie rétinienne avec ou sans anomalies extraoculaires |
| Score de Prédiction TxGNN | 0,9934 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 2) |
| Nombre d'AMM | 2 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles dans les données compilées. D'après les connaissances générales, le piribédil est un agoniste des récepteurs dopaminergiques D2/D3, avec une activité antagoniste alpha-2 adrénergique. Son efficacité dans la maladie de Parkinson est établie.

La signalisation dopaminergique intervient dans la physiologie rétinienne, ce qui rend plausible un lien lointain avec les maladies de la rétine. Toutefois, la seule publication retrouvée porte sur la prise en charge de la syncope dans le syndrome de Kearns-Sayre, une maladie mitochondriale comprenant une rétinopathie. Elle n'évalue pas le piribédil : le lien reste donc indirect au mieux.

Le score élevé de TxGNN (0,9934) est une prédiction computationnelle, sans donnée clinique à l'appui. Cette hypothèse doit être considérée comme exploratoire.

## Prédictions Complémentaires

D'autres indications prédites ont également été examinées. Aucune ne dispose d'essai clinique ni de publication spécifique :

| Rang | Indication Prédite | Score TxGNN | Niveau de Preuve | Commentaire |
|------|------|------|------|------|
| 2 | Parkinsonisme juvénile de Hunt | 0,9934 | L5 | Variante précoce de la maladie de Parkinson ; justification mécanistique solide (agonisme D2/D3), mais preuves indirectes |
| 3 | Polymicrogyrie périsylvienne avec hypoplasie cérébelleuse et arthrogrypose | 0,9912 | L5 | Malformation congénitale ; aucun mécanisme plausible |
| 4 | Neurodégénérescence associée à PLA2G6 | 0,9907 | L5 | Traitement symptomatique dopaminergique envisageable, sans modification de la maladie |

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [17086014](https://pubmed.ncbi.nlm.nih.gov/17086014/) | 2006 | Revue | The American Heart Hospital Journal | Physiopathologie et prise en charge de la syncope dans le syndrome de Kearns-Sayre (bloc auriculo-ventriculaire complet chez une jeune femme). Ne concerne pas le piribédil. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61598530 | TRIVASTAL 50 mg L.P., comprimé enrobé à libération prolongée | Comprimé enrobé à libération prolongée | LES LABORATOIRES SERVIER | Active |
| 62551633 | TRIVASTAL 20 mg, comprimé enrobé | Comprimé enrobé | LES LABORATOIRES SERVIER | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-piribedil-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TRIVASTAL 50 mg L.P., comprimé enrobé à libération prolongée (code CIS 61598530), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de la maladie de Parkinson :
> · soit en monothérapie,
> · soit en association à la dopathérapie d'emblée ou secondairement.

Source : [TRIVASTAL 50 mg L.P., comprimé enrobé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61598530/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61598530 ; date d'AMM : 1990-10-01 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-piribedil-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique et aucune publication évaluant le piribédil dans la dystrophie rétinienne.

<!-- review:begin fr-lic-20261106-piribedil-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique et aucune publication évaluant le piribédil dans la dystrophie rétinienne. De plus, les deux AMM françaises sont annulées, ce qui limite la faisabilité pratique. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-piribedil-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications issues de la notice de l'ANSM (lacune bloquante pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Études précliniques ou mécanistiques sur le rôle de la dopamine D2/D3 dans la dystrophie rétinienne
- Évaluation de la compatibilité de la voie d'administration et de la disponibilité du produit, compte tenu de l'annulation des AMM
- À titre alternatif, examiner en priorité les indications parkinsoniennes proches (parkinsonisme juvénile de Hunt, maladie de Parkinson juvénile 19A), dont la justification mécanistique est plus solide

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, les deux AMM françaises sont annulées, ce qui limite la faisabilité pratique » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TRIVASTAL 50 mg L.P., comprimé enrobé à libération prolongée est citée | Section sourcée ajoutée | [TRIVASTAL 50 mg L.P., comprimé enrobé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61598530/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

