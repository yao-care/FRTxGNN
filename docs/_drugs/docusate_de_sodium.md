---
layout: default
title: Docusate De Sodium
parent: Prédiction du modèle uniquement (L5)
nav_order: 254
evidence_level: L5
indication_count: 2
drugbank_id: DB11089
monitor_inn: "Docusate"
predicted_indications: ["Plummer-Vinson syndrome", "vitamin B12- and folate-independent constitutional megaloblastic anemia"]
last_modified_at: 2026-12-25
description: "Docusate De Sodium : nouvelle indication prédite, Syndrome de Plummer-Vinson (Plummer-Vinson syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Docusate De Sodium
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

## Docusate De Sodium: Syndrome de Plummer-Vinson (Plummer-Vinson syndrome)
{: .text-alpha }

## Résumé en Une Phrase

Le docusate de sodium est un tensioactif anionique qui ramollit les selles en agissant localement dans la lumière intestinale.
Le modèle TxGNN le désigne comme candidat pour le **syndrome de Plummer-Vinson (Plummer-Vinson syndrome)**, mais **aucun essai clinique ni aucune publication** recensés dans les données de ce rapport ne soutiennent cette piste.
Aucun lien mécanistique crédible n'a été identifié.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome de Plummer-Vinson (Plummer-Vinson syndrome) |
| Score de Prédiction TxGNN | 0.9918 |
| Niveau de Preuve | L5 (prédiction du modèle uniquement, aucune étude réelle) |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

En l'état des connaissances disponibles, **elle ne paraît pas raisonnable sur le plan pharmacologique**.

Les données détaillées sur le mécanisme d'action ne figurent pas parmi les données réunies pour ce rapport. On sait que le docusate de sodium est un tensioactif qui agit localement dans l'intestin, avec une absorption systémique minime. Il est disponible en France sous forme de gel rectal et de comprimé enrobé.

Le syndrome de Plummer-Vinson associe une anémie par carence en fer, une dysphagie et des membranes (replis) de l'œsophage. Le docusate n'a aucun effet connu sur l'absorption du fer, sur le tissu œsophagien ou sur la production des cellules sanguines.

Le score élevé du modèle ne constitue pas une preuve d'efficacité. Il s'agit probablement d'un artefact de calcul, sans appui pharmacologique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69281980 | NORGALAX, gel rectal en récipient unidose | Gel | ESSENTIAL PHARMA (M) (MALTE) | Active |
| 68486676 | JAMYLENE 50 mg, comprimé enrobé | Comprimé enrobé | COOPER (ABRÉGÉ DE COOPERATION PHARMACEUTIQUE FRANCAISE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-docusate_de_sodium-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NORGALAX, gel rectal en récipient unidose (code CIS 69281980), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement symptomatique de la constipation basse, notamment par dyschésie rectale.
> · Préparation aux examens endoscopiques du rectum.

Source : [NORGALAX, gel rectal en récipient unidose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69281980/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 69281980 ; date d'AMM : 1984-03-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-docusate_de_sodium-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle, sans essai clinique, publication ni mécanisme plausible. Il n'est pas justifié d'engager un développement clinique à ce stade.

**Autre prédiction examinée :**
L'anémie mégaloblastique constitutionnelle indépendante de la vitamine B12 et des folates (score TxGNN : 0,9915) est également classée L5, avec une décision « Hold ». Aucune étude ne la soutient, et le docusate n'a aucun rôle connu dans la synthèse de l'ADN ou la production des globules rouges.

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications de la notice officielle (ANSM), indispensables avant toute évaluation de sécurité
- Des données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Une recherche ciblée d'arguments précliniques reliant le docusate au syndrome de Plummer-Vinson ; en leur absence, la piste devrait être abandonnée
- Si la piste était malgré tout poursuivie, une évaluation de l'adéquation de la voie d'administration, en tenant compte de la dysphagie propre à ce syndrome, qui peut gêner la prise de comprimés

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NORGALAX, gel rectal en récipient unidose est citée | Section sourcée ajoutée | [NORGALAX, gel rectal en récipient unidose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69281980/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

