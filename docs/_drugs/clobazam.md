---
layout: default
title: Clobazam
parent: Prédiction du modèle uniquement (L5)
nav_order: 181
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "CLOBAZAM"
predicted_indications: ["febrile infection-related epilepsy syndrome", "perioral myoclonia with absences", "photosensitive occipital lobe epilepsy", "atypical childhood epilepsy with centrotemporal spikes", "cryptogenic late-onset epileptic spasms", "childhood onset epileptic encephalopathy", "benign occipital epilepsy", "early-onset epileptic encephalopathy and intellectual disability due to GRIN2A mutation", "restless legs syndrome", "polymicrogyria with optic nerve hypoplasia"]
description: "Clobazam : nouvelle indication prédite, Febrile infection-related epilepsy syndrome (niveau de preuve L5). En France, AMM dans la BDPM : 4 (valides : 4)"
---

# Clobazam
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **10** 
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

## Clobazam: Febrile infection-related epilepsy syndrome
{: .text-alpha }

## Résumé en Une Phrase

Le clobazam est une benzodiazépine (1,5-benzodiazépine) initialement utilisée dans le traitement du syndrome de Lennox-Gastaut.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome d'épilepsie lié à une infection fébrile (FIRES)**,
mais cette prédiction ne repose que sur **2 publications** (séries et rapports de cas) portant sur d'autres médicaments, **sans aucun essai clinique** : il s'agit à ce stade d'une hypothèse de recherche.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Febrile infection-related epilepsy syndrome |
| Score de Prédiction TxGNN | 0.9982 |
| Niveau de Preuve | L5 selon la grille de ce rapport (aucun essai clinique ; seulement 2 cas/séries de cas n'évaluant pas le clobazam) |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Clobazam (traduction non officielle) : « Le mécanisme d'action exact du clobazam, une 1,5-benzodiazépine, n'est pas entièrement élucidé, mais on pense qu'il implique une potentialisation de la neurotransmission GABAergique résultant de la liaison au site des benzodiazépines du récepteur GABA A. » Texte original en anglais : "The exact mechanism of action for clobazam, a 1,5-benzodiazepine, is not fully understood but is thought to involve potentiation of GABAergic neurotransmission resulting from binding at the benzodiazepine site of the GABA A receptor." ([DailyMed: Onfi (clobazam) prescribing information, Lundbeck Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de03bd69-2dca-459c-93b4-541fd3e9571c), version du 2026-10-16 ; consulté le 2026-11-19). Sur la base des informations connues, le clobazam est un modulateur allostérique positif du récepteur GABA-A (benzodiazépine). Son efficacité dans le syndrome de Lennox-Gastaut, une encéphalopathie épileptique sévère, est reconnue.

Le FIRES est une forme d'état de mal épileptique réfractaire d'apparition récente (NORSE) survenant chez des enfants auparavant en bonne santé. Les crises y sont souvent résistantes aux antiépileptiques usuels et nécessitent des anesthésiques à haute dose. Le raisonnement est donc de classe : les agents GABAergiques sont couramment employés dans ces situations.

Il faut toutefois rester prudent : les deux publications retrouvées portent sur le sevrage par lorazépam entéral après midazolam et sur le pérampanel pour réduire la dépendance aux barbituriques. Aucune n'évalue directement le clobazam.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [35770765](https://pubmed.ncbi.nlm.nih.gov/35770765/) | 2022 | Série de cas | Epileptic Disorders | Le lorazépam entéral comme stratégie de sevrage chez des patients FIRES dépendants du midazolam (ne concerne pas le clobazam) |
| [39958143](https://pubmed.ncbi.nlm.nih.gov/39958143/) | 2025 | Rapport de cas | Cureus | Rôle potentiel du pérampanel pour réduire la dépendance aux barbituriques chez un garçon de 13 ans atteint de FIRES (ne concerne pas le clobazam) |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62905911 | URBANYL 10 mg, comprimé sécable | Comprimé sécable | ATNAHS PHARMA FRANCE | Active |
| 65899602 | LIKOZAM 1 mg/ml, suspension buvable | Suspension buvable | TAW PHARMA (IRLANDE) | Active |
| 64630403 | URBANYL 5 mg, gélule | Gélule | ATNAHS PHARMA FRANCE | Active |
| 63470312 | URBANYL 20 mg, comprimé | Comprimé | ATNAHS PHARMA FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-clobazam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de URBANYL 10 mg, comprimé sécable (code CIS 62905911), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> En association à un autre traitement antiépileptique, chez l'adulte et chez l'enfant de plus de 6 ans :
> · Traitement des épilepsies généralisées : crises cloniques, toniques, tonico-cloniques, absences, crises myocloniques, atoniques, spasmes infantiles et syndrome de Lennox-Gastaut,
> · Traitement des épilepsies partielles : crises partielles avec ou sans généralisation secondaire.

Source : [URBANYL 10 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62905911/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62905911 ; date d'AMM : 1987-08-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-clobazam-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 100 interactions sont recensées au total. Parmi celles affichées :
  - **Majeures** : morphine (y compris liposomale), éliglustat
  - **Modérées** : bupropion, aprépitant, oméprazole, ésoméprazole, lansoprazole, cimétidine, clarithromycine, dexfenfluramine, fenfluramine, dronabinol, métoclopramide
  - **Mineures** : antiacides (oxyde de magnésium, hydroxyde d'aluminium, carbonate de calcium, magaldrate, carbonate de magnésium, hydroxyde de magnésium)

Veuillez consulter la notice pour les mises en garde et contre-indications, qui n'ont pas pu être obtenues pour ce rapport.

## Autres Indications Prédites (pour information)

| Rang | Maladie | Score TxGNN | Niveau de preuve | Recommandation |
|---|---|---|---|---|
| 2 | Myoclonies périorales avec absences | 0,9979 | L5 | Hold |
| 3 | Épilepsie photosensible du lobe occipital | 0,9977 | L5 | Hold |
| 4 | Épilepsie atypique de l'enfant à pointes centrotemporales | 0,9977 | L5 | Question de recherche |
| 5 | Spasmes épileptiques tardifs cryptogéniques | 0,9977 | L5 | Hold |
| 6 | Encéphalopathie épileptique de l'enfant | 0,9959 | L5 | Question de recherche |
| 7 | Épilepsie occipitale bénigne | 0,9958 | L5 | Question de recherche |
| 8 | Encéphalopathie épileptique précoce liée à GRIN2A | 0,9940 | L5 | Hold |
| 9 | Syndrome des jambes sans repos | 0,9930 | L5 | Hold |
| 10 | Polymicrogyrie avec hypoplasie du nerf optique | 0,9909 | L5 | Hold |

Ces niveaux sont ceux attribués dans les données compilées. L'encéphalopathie épileptique de l'enfant (rang 6) est la piste la plus proche de l'usage connu (guides et revues sur le syndrome de Lennox-Gastaut), mais elle repose sur des revues et recommandations, sans essai dédié.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Pour le FIRES, la prédiction repose uniquement sur le score du modèle et sur un raisonnement de classe GABAergique. Les deux publications ne concernent pas le clobazam, et il n'existe aucun essai clinique.
- Les 4 AMM françaises du clobazam sur 4 sont valides, mais les données de sécurité issues de la notice sont absentes, ce qui bloque le passage au criblage de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice auprès de l'ANSM
- Obtenir les données sur le mécanisme d'action (DrugBank)
- Rechercher des données spécifiques au clobazam dans le FIRES/NORSE (séries de cas, registres)
- Vérifier le statut réglementaire actuel du clobazam en France et la disponibilité d'autres présentations
- Examiner en priorité la piste « encéphalopathie épileptique de l'enfant », la plus proche de l'indication d'origine

<!-- review:begin fr-lic-20261106-clobazam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier le statut réglementaire actuel du clobazam en France (AMM annulées) et la disponibilité d'autres présentations » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-clobazam-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Onfi (clobazam) prescribing information, Lundbeck Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de03bd69-2dca-459c-93b4-541fd3e9571c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de URBANYL 10 mg, comprimé sécable est citée | Section sourcée ajoutée | [URBANYL 10 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62905911/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

