---
layout: default
title: Trifarotene
parent: Prédiction du modèle uniquement (L5)
nav_order: 788
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Trifarotene : nouvelle indication prédite, Élévation du zinc plasmatique (niveau de preuve L5). Indication d'origine : Acné"
monitor_inn: "trifarotene"
predicted_indications: ["zinc, elevated plasma", "pyogenic arthritis-pyoderma gangrenosum-acne syndrome"]
---

# Trifarotene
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

## Trifarotène : De l'Acné à l'Élévation du Zinc Plasmatique
{: .text-alpha }

## Résumé en Une Phrase

Le trifarotène est un rétinoïde topique (crème) initialement utilisé pour le traitement de l'acné.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**élévation du zinc plasmatique**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Acné |
| Nouvelle Indication Prédite | Élévation du zinc plasmatique |
| Score de Prédiction TxGNN | 0,9940 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Trifarotene (traduction non officielle) : « Le trifarotène est un agoniste des récepteurs de l'acide rétinoïque (RAR), avec une activité particulière sur le sous-type gamma des RAR. La stimulation des RAR entraîne une modulation de gènes cibles associés à divers processus, notamment la différenciation cellulaire et la médiation de l'inflammation. » Texte original en anglais : "Trifarotene is an agonist of retinoic acid receptors (RAR), with particular activity at the gamma subtype of RAR. Stimulation of RAR results in modulation of target genes which are associated with various processes, including cell differentiation and mediation of inflammation." ([DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc), version du 2024-09-16 ; consulté le 2026-11-19). D'après les informations pharmacologiques disponibles, le trifarotène est un agoniste des récepteurs de l'acide rétinoïque (RAR), avec une activité décrite sur les sous-types alpha, bêta et gamma (RARA, RARB, RARG), et il est considéré comme sélectif du sous-type gamma. Son efficacité dans l'acné a été démontrée lors d'essais de phase 3, dont une étude de sécurité à long terme (NCT02189629). Il a été approuvé aux États-Unis en octobre 2019 sous forme de crème à 0,005 %.

**Aucun lien mécanistique établi** n'existe avec l'élévation du zinc plasmatique. Il s'agit d'une anomalie biologique/métabolique et non d'une affection dermatologique pilotée par la signalisation des rétinoïdes. De plus, le trifarotène est très instable sur le plan métabolique, ce qui laisse supposer une exposition systémique limitée en usage topique ; un effet systémique sur le zinc plasmatique paraît donc peu plausible.

Le score TxGNN élevé (0,9940) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ; il n'y a pas de soutien mécanistique, clinique ou bibliographique dans les données disponibles.

### Seconde prédiction (pour information)

Le syndrome PAPA (arthrite pyogène, pyoderma gangrenosum et acné ; score de 0,9932) est également prédit. Son volet cutané acnéique chevauche l'indication d'origine, ce qui peut expliquer le score. Cependant, il s'agit d'une maladie auto-inflammatoire (mutations de PSTPIP1, activation de l'inflammasome pyrine, excès d'IL-1β) que le trifarotène topique ne traiterait pas. Au mieux, il pourrait être envisagé en appoint pour les lésions cutanées acnéiformes, sans aucun test à ce jour. Aucun essai ni publication n'est disponible.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63631908 | AKLIEF 50 microgrammes/g, crème | Crème | GALDERMA INTERNATIONAL | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-trifarotene-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de AKLIEF 50 microgrammes/g, crème (code CIS 63631908), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> AKLIEF est indiqué dans le traitement cutané de l’acné vulgaire du visage et/ou du tronc en présence de nombreux comédons, papules et pustules, chez les patients âgés de 12 ans et plus.

Source : [AKLIEF 50 microgrammes/g, crème — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63631908/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63631908 ; date d'AMM : 2020-02-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-trifarotene-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : aucune interaction médicamenteuse cliniquement caractérisée n'a été identifiée. Les 3 entrées retrouvées correspondent à des interactions pharmacologiques avec des cibles (récepteurs de l'acide rétinoïque alpha, bêta et gamma), sans niveau de gravité attribué.
- **Exposition systémique** : le trifarotène étant métaboliquement très instable, une exposition systémique limitée est attendue en application topique.

Veuillez consulter la notice pour les informations complètes de sécurité (mises en garde et contre-indications).

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai, aucune publication et aucun lien mécanistique plausible ne la soutiennent. L'usage topique avec exposition systémique minimale rend un effet sur le zinc plasmatique improbable.

<!-- review:begin fr-lic-20261106-trifarotene-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'usage topique avec exposition systémique minimale rend un effet sur le zinc plasmatique improbable, et l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-trifarotene-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir la notice de l'ANSM (mises en garde et contre-indications), indispensable avant tout examen de sécurité
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank)
- Démontrer un lien biologique plausible entre la signalisation RAR et le métabolisme du zinc
- Rechercher des données précliniques ou observationnelles étayant l'indication prédite
- Évaluer la compatibilité de la voie d'administration (topique) avec l'indication visée
- Clarifier le statut réglementaire en France

<!-- review:begin fr-lic-20261106-trifarotene-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire en France (AMM annulée) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-trifarotene-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de AKLIEF 50 microgrammes/g, crème est citée | Section sourcée ajoutée | [AKLIEF 50 microgrammes/g, crème — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63631908/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

