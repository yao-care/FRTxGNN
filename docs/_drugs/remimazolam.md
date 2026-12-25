---
layout: default
title: Remimazolam
parent: Prédiction du modèle uniquement (L5)
nav_order: 660
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Remimazolam : nouvelle indication prédite, Insomnie (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "remimazolam"
predicted_indications: ["insomnia (disease)", "alcohol withdrawal delirium"]
drugbank_id: DB12404
---

# Remimazolam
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

## Remimazolam : De la sédation procédurale à l'insomnie
{: .text-alpha }

## Résumé en Une Phrase

Remimazolam est une benzodiazépine d'action ultra-courte, administrée par voie intraveineuse pour la sédation procédurale et l'anesthésie.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**insomnie**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Insomnie |
| Score de Prédiction TxGNN | 0,9991 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Remimazolam (traduction non officielle) : « BYFAVO est une benzodiazépine. BYFAVO se lie aux sites benzodiazépiniques cérébraux (récepteurs de l'acide gamma-aminobutyrique de type A [GABA A ]), tandis que son métabolite acide carboxylique (CNS7054) présente une affinité 300 fois plus faible pour le récepteur. » Texte original en anglais : "BYFAVO is a benzodiazepine. BYFAVO binds to brain benzodiazepine sites (gamma amino butyric acid type A [GABA A ] receptors), while its carboxylic acid metabolite (CNS7054) has a 300 times lower affinity for the receptor." ([DailyMed: Byfavo (remimazolam besylate) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e1838f2-b999-41a7-a761-d94f09aa531f), version du 2025-02-20 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques générales, le remimazolam est un modulateur allostérique positif du récepteur GABA-A, comme les benzodiazépines hypnotiques établies. Un lien mécanistique avec l'insomnie est donc plausible.

Cependant, plusieurs éléments limitent cette plausibilité. Son hydrolyse très rapide par les estérases tissulaires (principalement la carboxylestérase 1) donne une durée d'action trop courte pour maintenir le sommeil. De plus, il n'existe que sous forme intraveineuse, destinée à la sédation procédurale et à l'anesthésie. Le score très élevé de TxGNN (0,9991) reflète probablement une similarité de classe avec les hypnotiques GABAergiques plutôt qu'une preuve propre à ce médicament.

Une seconde indication prédite, le **delirium de sevrage alcoolique** (score 0,9930), est également plausible sur le plan biologique : les benzodiazépines sont le traitement de référence du sevrage alcoolique. L'apparition et la disparition rapides de l'effet pourraient permettre une titration fine en réanimation, mais cela reste théorique. Ce syndrome nécessite souvent de fortes doses cumulées sur plusieurs jours, et une demi-vie très courte pourrait provoquer des symptômes de rupture. La population est en outre à risque (dépression respiratoire, instabilité hémodynamique). Cette prédiction est aussi classée L5, avec une décision Hold.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68722379 | BYFAVO 20 mg, poudre pour solution injectable | Poudre pour solution injectable | PAION PHARMA (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-remimazolam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de BYFAVO 20 mg, poudre pour solution injectable (code CIS 68722379), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Le rémimazolam est indiqué chez l’adulte pour la sédation procédurale.

Source : [BYFAVO 20 mg, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/byfavo-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 68722379 ; date d'AMM : 2021-03-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-remimazolam-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 54 interactions ont été identifiées. Parmi celles présentées dans les données compilées :
  - **Majeures** : morphine, morphine liposomale, codéine, hydrocodone (risque d'addition des effets dépresseurs du système nerveux central et respiratoires).
  - **Modérées** : bupropion, dronabinol, nabilone, métoclopramide, opium, sibutramine, éthanol, diazoxide, phentolamine, prométhazine, disulfirame, lidocaïne, chlorphéniramine, cétirizine, azélastine (nasale), dextrométhorphane.

Les informations sur les mises en garde et contre-indications de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai clinique ni publication. La durée d'action ultra-courte ainsi que la voie exclusivement intraveineuse rendent l'usage dans l'insomnie peu réaliste. Les données de sécurité de la notice sont absentes, ce qui bloque le criblage de sécurité.

<!-- review:begin fr-lic-20261106-remimazolam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée, et la durée d'action ultra-courte ainsi que la voie exclusivement intraveineuse rendent l'usage dans l'insomnie peu réaliste. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-remimazolam-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice auprès de l'ANSM (lacune bloquante).
- Compléter les données sur le mécanisme d'action (DrugBank).
- Rechercher des études précliniques ou cliniques sur l'insomnie et le delirium de sevrage alcoolique.
- Évaluer la compatibilité de la voie d'administration (intraveineuse uniquement) et de la pharmacocinétique avec ces indications.
- Clarifier le statut réglementaire en France et l'indication d'origine.

<!-- review:begin fr-lic-20261106-remimazolam-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire en France (AMM annulée) et l'indication d'origine. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-remimazolam-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Byfavo (remimazolam besylate) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e1838f2-b999-41a7-a761-d94f09aa531f) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de BYFAVO 20 mg, poudre pour solution injectable est citée | Section sourcée ajoutée | [BYFAVO 20 mg, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/byfavo-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

