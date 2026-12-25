---
layout: default
title: Imiglucerase
parent: Prédiction du modèle uniquement (L5)
nav_order: 392
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "imiglucerase"
predicted_indications: ["Hurler syndrome", "Scheie syndrome", "benign neoplasm of adrenal gland", "autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease"]
description: "Imiglucerase : nouvelle indication prédite, Syndrome de Hurler (Hurler syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Imiglucerase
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

## Imiglucerase: Syndrome de Hurler (Hurler syndrome)
{: .text-alpha }

## Résumé en Une Phrase

L'imiglucérase est une enzyme recombinante (bêta-glucocérébrosidase), initialement utilisée pour le traitement de la maladie de Gaucher.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **syndrome de Hurler**, mais **aucun essai clinique** et **une seule publication** (une revue générale sur les thérapies enzymatiques substitutives) existent actuellement pour cette direction.
Il s'agit d'une prédiction purement computationnelle, sans soutien clinique réel.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome de Hurler (Hurler syndrome) |
| Score de Prédiction TxGNN | 0.9952 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Imiglucerase (traduction non officielle) : « La maladie de Gaucher se caractérise par un déficit de l'activité de la β-glucocérébrosidase, qui entraîne une accumulation de glucocérébroside dans divers tissus, notamment le foie, la rate et la moelle osseuse. Les sucres mannose de l'imiglucérase assurent la liaison aux cellules, notamment aux macrophages, et l'internalisation par celles-ci. » Texte original en anglais : "Gaucher disease is characterized by a deficiency of β-glucocerebrosidase activity, which results in accumulation of glucocerebroside in various tissues including liver, spleen, and bone marrow. The mannose sugars on imiglucerase mediate binding to and internalization by cells including macrophages." ([DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38), version du 2026-08-27 ; consulté le 2026-11-19). Sur la base des informations connues, l'imiglucérase est une bêta-glucocérébrosidase (GBA1) recombinante qui hydrolyse le glucosylcéramide ; son efficacité dans la maladie de Gaucher est établie.

Le syndrome de Hurler (MPS I) est causé par un déficit en alpha-L-iduronidase, entraînant l'accumulation de glycosaminoglycanes (sulfate de dermatane et d'héparane). Il s'agit d'une enzyme et de substrats différents : une substitution enzymatique directe n'est donc **pas plausible mécanistiquement**. Une accumulation secondaire de glycolipides (gangliosides GM2/GM3) existe dans les MPS, mais rien n'indique que l'apport de glucocérébrosidase la corrige.

Le score élevé (0,9952) reflète vraisemblablement la proximité des deux maladies dans le réseau des maladies de surcharge lysosomale plutôt qu'un véritable lien fonctionnel. Le traitement spécifique approuvé est la laronidase.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [21211680](https://pubmed.ncbi.nlm.nih.gov/21211680/) | 2010 | Revue | La Revue de médecine interne | Revue générale des thérapies enzymatiques substitutives dans les maladies de surcharge lysosomale (Gaucher, Fabry, etc.) ; contexte indirect uniquement, sans données propres au syndrome de Hurler |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62616337 | CEREZYME 400 U, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SANOFI (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-imiglucerase-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CEREZYME 400 U, poudre pour solution à diluer pour perfusion (code CIS 62616337), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> L’utilisation de Cerezyme (imiglucérase) est indiquée comme traitement enzymatique substitutif au long cours chez des patients ayant un diagnostic confirmé de maladie de Gaucher non neuronopathique (type 1) ou neuronopathique chronique (type 3) et présentant des manifestations non neurologiques cliniquement significatives de la maladie.
> Les manifestations non neurologiques de la maladie de Gaucher comprennent un ou plusieurs des troubles suivants :
> • Anémie, après exclusion de toute autre cause telle qu’une carence en fer
> • Thrombocytopénie
> • Anomalies osseuses, après exclusion de toute autre cause telle qu’une carence en vitamine D
> • Hépatomégalie ou splénomégalie

Source : [CEREZYME 400 U, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cerezyme-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62616337 ; date d'AMM : 2000-01-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-imiglucerase-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : une interaction de niveau **modéré** est rapportée avec le **miglustat** (source : DDInter).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations de sécurité.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (score élevé) sans essai clinique ni donnée spécifique ; l'imiglucérase et le syndrome de Hurler impliquent des enzymes et des substrats différents, et un traitement spécifique (laronidase) existe déjà.

<!-- review:begin fr-lic-20261106-imiglucerase-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (score élevé) sans essai clinique ni donnée spécifique ; l'imiglucérase et le syndrome de Hurler impliquent des enzymes et des substrats différents, et un traitement spécifique (laronidase) existe déjà. De plus, l'unique AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-imiglucerase-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications de la notice ANSM (bloquant pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (via DrugBank)
- Données précliniques démontrant un effet de l'imiglucérase sur l'accumulation de substrats dans la MPS I
- Éléments de compatibilité de voie d'administration et de similarité avec l'indication d'origine

---

*Note : les autres prédictions du modèle (syndrome de Scheie, néoplasme bénin de la surrénale, syndrome ichtyosique autosomique à évolution fatale, maladie de stockage des esters de cholestéryle) présentent un niveau de preuve L4 à L5, sans essai clinique, et sont également en statut Hold.*

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'unique AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CEREZYME 400 U, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [CEREZYME 400 U, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cerezyme-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

