---
layout: default
title: Galcanezumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 355
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Galcanezumab : nouvelle indication prédite, Déficit en cofacteur II de l'héparine (niveau de preuve L5). Indication d'origine : Migraine (avec ou sans aura)"
monitor_inn: "galcanezumab"
predicted_indications: ["heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
---

# Galcanezumab
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Galcanezumab : De la migraine au déficit en cofacteur II de l'héparine
{: .text-alpha }

## Résumé en Une Phrase

Galcanezumab est un anticorps monoclonal qui neutralise le peptide lié au gène de la calcitonine (CGRP). Il était initialement utilisé pour le traitement de la migraine (avec ou sans aura).
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **déficit en cofacteur II de l'héparine**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction. Elle repose uniquement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Migraine (avec ou sans aura) |
| Nouvelle Indication Prédite | Déficit en cofacteur II de l'héparine |
| Score de Prédiction TxGNN | 0,9950 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Galcanezumab (traduction non officielle) : « Le galcanézumab-gnlm est un anticorps monoclonal humanisé qui se lie au ligand du peptide relié au gène de la calcitonine (CGRP) et bloque sa liaison au récepteur. » Texte original en anglais : "Galcanezumab-gnlm is a humanized monoclonal antibody that binds to calcitonin gene-related peptide (CGRP) ligand and blocks its binding to the receptor." ([DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0), version du 2026-06-05 ; consulté le 2026-11-19). Sur la base des informations connues, galcanezumab est un anticorps monoclonal dirigé contre le CGRP, dont l'efficacité dans la migraine passe par la voie trigémino-vasculaire.

**Cette prédiction n'est pas étayée sur le plan mécanistique.** Le déficit en cofacteur II de l'héparine est une thrombophilie héréditaire, liée à une inhibition réduite de la thrombine par le cofacteur II de l'héparine (SERPIND1). La signalisation du CGRP n'est pas connue pour réguler ce cofacteur ni la cascade de coagulation.

Le score élevé (0,9950) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, non une preuve biologique. Les deux autres prédictions les mieux classées (déficit en antithrombine de type 2, excès de facteur V avec thrombose spontanée) sont aussi des thrombophilies avec des scores identiques (0,9941). Cela suggère un regroupement systématique de maladies apparentées plutôt qu'un signal indépendant.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69972332 | EMGALITY 120 mg, solution injectable en stylo pré-rempli | Solution injectable | ELI LILLY NEDERLAND BV (PAY-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-galcanezumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de EMGALITY 120 mg, solution injectable en stylo pré-rempli (code CIS 69972332), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Emgality est indiqué dans la prophylaxie de la migraine chez l’adulte ayant au moins 4 jours de migraine par mois.

Source : [EMGALITY 120 mg, solution injectable en stylo pré-rempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/emgality-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 69972332 ; date d'AMM : 2018-11-14 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-galcanezumab-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Remarque : les données compilées pour ce rapport n'incluent aucune interaction médicamenteuse recensée. Cela ne signifie pas l'absence d'interactions. Dans un contexte de risque thrombotique, la prudence s'impose, car les médicaments agissant sur la voie du CGRP ont fait l'objet de signalements d'événements vasculaires (hypertension, événements de type Raynaud) après commercialisation.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication. Aucun lien mécanistique crédible n'a été identifié entre le blocage du CGRP et la coagulation.
- Le score élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises entre maladies apparentées, non une preuve biologique.

<!-- review:begin fr-lic-20261201s-galcanezumab-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le score élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises entre maladies apparentées, non une preuve biologique ; la seule AMM française est valide. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-galcanezumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données sur le mécanisme d'action, afin de confirmer l'absence de lien avec la voie de la coagulation
- Les mises en garde et contre-indications de la notice de l'ANSM (données bloquantes pour le criblage de sécurité)
- Une revue de la littérature et des registres d'essais, pour confirmer l'absence de signal
- Une évaluation des similarités apprises par le modèle TxGNN (deep learning) entre thrombophilies, qui peuvent refléter des maladies apparentées plutôt qu'une preuve biologique, avant d'envisager toute étude
- Une réévaluation des indications prédites alternatives, ayant une plausibilité biologique plus forte

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Emgality (galcanezumab-gnlm) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33a147be-233a-40e8-a55e-e40936e28db0) |
| 2026-12-01 | « la seule AMM française est valide » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de EMGALITY 120 mg, solution injectable en stylo pré-rempli est citée | Section sourcée ajoutée | [EMGALITY 120 mg, solution injectable en stylo pré-rempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/emgality-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

