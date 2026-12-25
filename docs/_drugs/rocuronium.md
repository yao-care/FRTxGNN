---
layout: default
title: Rocuronium
parent: Prédiction du modèle uniquement (L5)
nav_order: 677
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Rocuronium : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L5). Indication d'origine : Non disponible dans les données compilées"
monitor_inn: "ROCURONIUM"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
---

# Rocuronium
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Rocuronium : Du Bloc Neuromusculaire à la Migraine (prédiction non étayée)
{: .text-alpha }

## Résumé en Une Phrase

Les données compilées pour ce rapport ne précisent pas l'indication d'origine du rocuronium. Il s'agit d'un myorelaxant non dépolarisant, utilisé en anesthésie.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **migraine** (*migraine disorder*), mais cette prédiction repose uniquement sur le modèle : **1 essai clinique** (pharmacocinétique pédiatrique, non pertinent pour l'efficacité) et **aucune publication** ne la soutiennent.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non disponible dans les données compilées |
| Nouvelle Indication Prédite | Migraine (*migraine disorder*) |
| Score de Prédiction TxGNN | 0,9990 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 9) |
| Nombre d'AMM | 9 (valides : 7) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Rocuronium (traduction non officielle) : « Le bromure de rocuronium injectable est un agent bloquant neuromusculaire non dépolarisant dont le délai d'action est rapide à intermédiaire selon la dose et la durée d'action intermédiaire. Il agit par compétition pour les récepteurs cholinergiques au niveau de la plaque motrice. » Texte original en anglais : "Rocuronium bromide injection is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate." ([DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147), version du 2026-10-01 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, le rocuronium est un myorelaxant non dépolarisant : il agit comme antagoniste compétitif des récepteurs nicotiniques de l'acétylcholine à la jonction neuromusculaire.

Aucun mécanisme établi ne relie cette action à la physiopathologie de la migraine (CGRP, activation trigémino-vasculaire, dépression corticale envahissante). Le score élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies voisines, non une preuve biologique. La toxine botulique, qui réduit aussi la transmission neuromusculaire et s'utilise dans la migraine chronique, agit par un autre mécanisme (inhibition de la libération présynaptique, modulation des nocicepteurs périphériques) : l'analogie est donc faible.

Les autres prédictions du modèle (migraine avec aura du tronc cérébral, syndrome de la queue de cheval, atrophodermie vermiculée, ulérythème ophryogène, vessie neurogène « obsolète », syndrome de l'intestin irritable, neuropathie sciatique, céphalées) ne disposent d'aucune justification mécanistique ni d'aucune preuve clinique solide. Leurs scores proviennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises entre maladies voisines, non une preuve biologique.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Terminé | 3520 | Étude de pharmacocinétique de médicaments peu étudiés chez l'enfant, administrés selon les soins courants. Non conçue pour évaluer l'efficacité dans la migraine ; lien jugé incidentel (pertinence : C). |

## Preuves de la Littérature

Aucune littérature associée à la migraine n'est disponible actuellement.

Pour la prédiction « céphalées » (rang 10), deux publications indirectes existent, sans valeur démonstrative d'efficacité :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [23812022](https://pubmed.ncbi.nlm.nih.gov/23812022/) | 2014 | Étude clinique | J ECT | Comparaison succinylcholine vs rocuronium-sugammadex sur les myalgies et céphalées après électroconvulsivothérapie : la céphalée y est un effet périprocédural, pas une cible thérapeutique. |
| [24196089](https://pubmed.ncbi.nlm.nih.gov/24196089/) | 2013 | Cas clinique | Pediatr Emerg Care | Intubation en séquence rapide chez un enfant à risque d'aspiration avec pression intracrânienne élevée ; sans rapport avec un effet antimigraineux. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63727550 | ROCURONIUM HIKMA 10 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 64544979 | ROCURONIUM B.BRAUN 10 mg/ml, solution injectable | Solution injectable | B BRAUN MELSUNGEN | Active |
| 64634775 | ROCURONIUM VIATRIS 10 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | VIATRIS SANTE | Active |
| 65637913 | ROCURONIUM KABI 10 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | FRESENIUS KABI FRANCE | Active |
| 67527248 | ROCURONIUM AGUETTANT 10 mg/mL, solution injectable en seringue pré-remplie | Solution injectable | AGUETTANT | Active |
| 67801877 | ROCURONIUM NORIDEM 10 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | NORIDEM | Active |
| 68522898 | ROCURONIUM KALCEKS 10 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | AS KALCEKS (LETTONIE) | Active |
| 61475862 | ROCURONIUM HOSPIRA 10 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | PFIZER HOLDING FRANCE | Abrogée |
| 68986795 | ESMERON 10 mg/mL, solution injectable | Solution injectable | MSD FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-rocuronium-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ROCURONIUM HIKMA 10 mg/mL, solution injectable/pour perfusion (code CIS 63727550), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ROCURONIUM HIKMA est indiqué chez les adultes, nouveau-né, enfants et l’adolescent, âgés de 0 à 18 ans comme adjuvant de l’anesthésie générale, pour faciliter l'intubation trachéale pendant l’induction anesthésique de routine et assurer la relaxation musculaire au cours de l’acte chirurgical.
> ROCURONIUM HIKMA est également indiqué chez les adultes comme adjuvant en Unité de Soins Intensifs (USI) (par exemple pour faciliter l’intubation) pour une utilisation de courte durée.

Source : [ROCURONIUM HIKMA 10 mg/mL, solution injectable/pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63727550/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63727550 ; date d'AMM : 2018-03-21 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-rocuronium-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 73 interactions recensées. Parmi celles listées :
  - **Majeures** : paromomycine, kanamycine, néomycine (potentialisation du bloc neuromusculaire par les aminosides).
  - **Modérées** : doxycycline, tétracycline, minocycline, vancomycine, sulfate et chlorure de magnésium, mannitol, métoclopramide, amphotéricine B (y compris complexe lipidique), néomycine topique, corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, prednisone).
  - **Mineure** : ranitidine.

Veuillez consulter la notice pour les mises en garde et contre-indications, non disponibles dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle TxGNN (deep learning, niveau L5) : aucun essai pertinent, aucune publication, aucun mécanisme plausible. Un myorelaxant systémique entraînant une paralysie respiratoire est difficilement envisageable pour une pathologie chronique comme la migraine.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde, contre-indications), qui bloque actuellement le criblage de sécurité.
- Obtenir les données sur le mécanisme d'action et l'indication d'origine.
- Démontrer un mécanisme plausible reliant le bloc nicotinique à la migraine, puis des études précliniques.
- Évaluer la compatibilité des voies d'administration (analyse non encore réalisée).

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ROCURONIUM HIKMA 10 mg/mL, solution injectable/pour perfusion est citée | Section sourcée ajoutée | [ROCURONIUM HIKMA 10 mg/mL, solution injectable/pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63727550/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

