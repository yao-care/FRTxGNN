---
layout: default
title: Dextromethorphan
parent: Prédiction du modèle uniquement (L5)
nav_order: 233
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "dextromethorphan"
predicted_indications: ["nasal cavity disease", "faucial diphtheria", "trigeminal autonomic cephalalgia", "cervical disc degenerative disorder", "allergic urticaria"]
description: "Dextromethorphan : nouvelle indication prédite, Maladie de la cavité nasale (nasal cavity disease) (niveau de preuve L5). En France, AMM dans la BDPM : 7 (valides : 6)"
---

# Dextromethorphan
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

## Dextromethorphan: Maladie de la cavité nasale (nasal cavity disease)
{: .text-alpha }

## Résumé en Une Phrase

Le dextrométhorphane est un antitussif central, initialement associé dans la base de connaissances aux affections des voies respiratoires hautes (rhinite allergique, rhinite vasomotrice, pharyngite, rhume, rhinopharyngite) et aux céphalées.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **maladie de la cavité nasale**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Maladie de la cavité nasale (nasal cavity disease) |
| Score de Prédiction TxGNN | 0.9998 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 6 sur 7) |
| Nombre d'AMM | 7 (valides : 6) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour dextromethorphan hydrobromide, bupropion hydrochloride (association contenant Dextromethorphan) (traduction non officielle) : « Le dextrométhorphane est un antagoniste non compétitif du récepteur NMDA (un récepteur ionotrope du glutamate) et un agoniste du récepteur sigma-1. Le mécanisme du dextrométhorphane dans le traitement du TDM et de l'agitation associée à la démence due à la maladie d'Alzheimer n'est pas élucidé. » Texte original en anglais : "Dextromethorphan is an uncompetitive antagonist of the NMDA receptor (an ionotropic glutamate receptor) and a sigma-1 receptor agonist. The mechanism of dextromethorphan in the treatment of MDD and agitation associated with dementia due to Alzheimer’s disease is unclear." ([DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79), version du 2026-08-17 ; consulté le 2026-11-19). Sur la base des informations connues, le dextrométhorphane agit principalement au niveau central, comme agoniste des récepteurs sigma-1 et antagoniste NMDA dans le centre de la toux. Aucun mécanisme direct sur le tissu de la cavité nasale n'est établi.

Les indications originales incluent déjà la rhinite allergique, la rhinite vasomotrice, la rhinite et la rhinopharyngite. Le score très élevé reflète donc probablement un chevauchement avec ces indications des voies respiratoires hautes, plutôt qu'une véritable nouvelle opportunité de repositionnement.

Il s'agit d'une prédiction issue du modèle TxGNN (apprentissage profond), sans preuve clinique à l'appui ; le score peut refléter des similitudes apprises par le modèle entre maladies proches, et non une preuve biologique.

### Autres prédictions du modèle (à titre indicatif)

| Maladie prédite | Score TxGNN | Évaluation |
|------|------|------|
| Laryngopharyngite aiguë | 0,9998 | Probablement proche d'indications existantes (pharyngite, rhume) ; soulagement symptomatique de la toux seulement |
| Diphtérie faucale | 0,9936 | Aucune justification biologique (pas d'activité antibactérienne ni antitoxine) ; le score du modèle TxGNN (apprentissage profond) peut refléter des similitudes apprises entre maladies proches, et non une preuve biologique |
| Céphalée autonome trigéminale | 0,9932 | Lien spéculatif via l'antagonisme NMDA et la sensibilisation centrale ; plausibilité indirecte |
| Dégénérescence discale cervicale | 0,9930 | Lien faible et indirect (douleur, pas la maladie elle-même) |
| Urticaire allergique | 0,9925 | Aucun mécanisme antiallergique ; bénéfice non attendu |

Toutes ces prédictions sont de niveau L5, sans essai clinique ni publication, avec une recommandation Hold.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66819541 | TUSSIDANE 1,5 mg/ml SANS SUCRE, solution buvable édulcorée au maltitol liquide et à la sa… | Solution buvable | ELERTE | Active |
| 60940109 | TUSSIDANE 1,5 mg/ml, sirop | Sirop | ELERTE | Active |
| 65799705 | DEXTROMETHORPHANE BIOGARAN 1,5 mg/mL SANS SUCRE, solution buvable édulcorée au maltitol l… | Solution buvable | BIOGARAN | Active |
| 66078868 | PULMODEXANE 30 mg, comprimé pelliculé | Comprimé pelliculé | LABORATOIRE BAILLY CREAT | Active |
| 66367100 | PULMODEXANE 300 mg/100 ml SANS SUCRE, solution buvable édulcorée au maltitol liquide et à… | Solution buvable | LABORATOIRE BAILLY CREAT | Active |
| 60133432 | TUSSIDANE 30 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ELERTE | Active |
| 68948990 | NODEX ADULTES, sirop en récipient unidose | Sirop | BROTHIER | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le texte des indications approuvées n'est pas renseigné.

<!-- review:begin fr-lic-20261106-dextromethorphan-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Deux autres AMM annulées existent (NODEX ADULTES, sirop unidose ; TUSSIDANE 30 mg, comprimé pelliculé sécable). Le texte des indications approuvées n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dextromethorphan-1 -->

<!-- review:begin fr-lsmpc-20261225-dextromethorphan-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TUSSIDANE 30 mg, comprimé pelliculé sécable (code CIS 60133432), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de courte durée des toux sèches et des toux d'irritation chez l'adulte et l'adolescent de plus de 15 ans.

Source : [TUSSIDANE 30 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60133432/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60133432 ; date d'AMM : 2011-04-04 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dextromethorphan-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hypertension, syndrome du QT long (y compris familial), torsades de pointes, insuffisance hépatique, épilepsie, bronchopneumopathie chronique obstructive, bronchite, ulcère gastrique ou peptique, maladie rénale, pancréatite, maladie hépatique, maladie de la vésicule biliaire, thrombocytopénie, insuffisance surrénalienne (maladie d'Addison), hypothyroïdie, maladie inflammatoire de l'intestin, diabète et acidocétose diabétique, hyperplasie bénigne de la prostate, trouble hypotensif, entre autres.
- **Interactions médicamenteuses** : 306 interactions recensées. Interactions majeures : dexfenfluramine, dolasétron, fenfluramine, granisétron, lorcasérine, ondansétron, palonosétron, sibutramine. Interactions modérées : bupropion, morphine, cimétidine, dronabinol, éliglustat, métoclopramide, nabilone, opium, phentermine, entre autres. Les interactions sérotoninergiques et via le CYP2D6 appellent une attention particulière.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles, non disponibles dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai ni publication. Elle recoupe probablement des indications déjà existantes.

<!-- review:begin fr-lic-20261106-dextromethorphan-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Elle recoupe probablement des indications déjà existantes. Par ailleurs, le médicament est commercialisé en France : 7 AMM valides sur 7. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dextromethorphan-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (DrugBank) pour évaluer le lien mécanistique
- Mises en garde et contre-indications officielles de la notice (ANSM), actuellement manquantes et bloquantes pour l'évaluation de sécurité
- Revue de la littérature et des registres d'essais pour la maladie de la cavité nasale
- Clarification de la nouveauté réelle de l'indication par rapport aux indications déjà couvertes
- Évaluation de la voie d'administration et du profil d'interactions avant toute étude

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Deux autres AMM annulées existent (NODEX ADULTES, sirop unidose ; TUSSIDANE 30 mg, comprimé pelliculé sécable) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Par ailleurs, le médicament est commercialisé en France : 7 AMM valides sur 7 » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Auvelity (dextromethorphan hydrobromide, bupropion hydrochloride) prescribing information, Axsome Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcefda7c-9a68-278e-e053-2995a90aec79) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TUSSIDANE 30 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [TUSSIDANE 30 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60133432/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

