---
layout: default
title: Vestronidase Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 811
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "VESTRONIDASE ALFA"
predicted_indications: ["Scheie syndrome", "Hurler syndrome", "Sanfilippo syndrome", "camptodactyly, myopia, and fibrosis of the medial rectus muscle of eye", "ptosis-vocal cord paralysis syndrome", "ptosis-strabismus-ectopic pupils syndrome", "ptosis-upper ocular movement limitation-absence of lacrimal punctum syndrome", "congenital Horner syndrome (disease)"]
description: "Vestronidase Alfa : nouvelle indication prédite, Syndrome de Scheie (Scheie syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Vestronidase Alfa
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Vestronidase Alfa: Syndrome de Scheie (Scheie syndrome)
{: .text-alpha }

## Résumé en une phrase

Vestronidase alfa est une bêta-glucuronidase humaine recombinante, utilisée comme enzyme de remplacement dans les mucopolysaccharidoses.
Le modèle TxGNN prédit qu'elle pourrait être utile dans le **syndrome de Scheie (Scheie syndrome)**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction.

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données locales |
| Nouvelle indication prédite | Syndrome de Scheie (Scheie syndrome) |
| Score de prédiction TxGNN | 0.9990 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision recommandée | Hold |

## Pourquoi cette prédiction est-elle raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Vestronidase Alfa (traduction non officielle) : « La mucopolysaccharidose de type VII (MPS VII ou syndrome de Sly) est une maladie lysosomale caractérisée par un déficit en GUS entraînant une accumulation de GAG dans les cellules de tout l'organisme, conduisant à des lésions tissulaires et organiques multisystémiques. La vestronidase alfa-vjbk est une forme recombinante de la GUS humaine et est destinée à fournir l'enzyme GUS exogène en vue de sa captation dans les lysosomes cellulaires. » Texte original en anglais : "Mucopolysaccharidosis VII (MPS VII or Sly syndrome) is a lysosomal disorder characterized by the deficiency of GUS that results in GAG accumulation in cells throughout the body leading to multisystem tissue and organ damage. Vestronidase alfa-vjbk is a recombinant form of human GUS and is intended to provide exogenous GUS enzyme for uptake into cellular lysosomes." ([DailyMed: Mepsevii (vestronidase alfa) prescribing information, Ultragenyx Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=925d4e21-fd98-474d-a34d-a0b3558ed750), version du 2026-10-26 ; consulté le 2026-11-19). D'après les informations connues, la vestronidase alfa est une bêta-glucuronidase (GUSB) recombinante, enzyme qui dégrade des glycosaminoglycanes (GAG) tels que le dermatane sulfate, l'héparane sulfate et la chondroïtine sulfate.

Le syndrome de Scheie (forme atténuée de la MPS I) est dû à un déficit en alpha-L-iduronidase (IDUA), entraînant l'accumulation de dermatane sulfate et d'héparane sulfate. Le partage de ces substrats offre un argument biologique plausible, mais indirect.

Cet argument reste toutefois fragile : les enzymes sont distinctes et la bêta-glucuronidase ne remplace pas l'étape manquante d'IDUA. Le score élevé reflète vraisemblablement une proximité au sein de la famille des mucopolysaccharidoses plutôt qu'un mécanisme direct. Par ailleurs, une enzymothérapie spécifique de l'IDUA (laronidase) existe déjà.

## Preuves d'essais cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la littérature

Aucune littérature associée disponible actuellement.

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61759695 | MEPSEVII 2 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | ULTRAGENYX GERMANY (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

La vestronidase alfa est présente dans la BDPM (MEPSEVII, laboratoire ULTRAGENYX GERMANY, Allemagne) ; le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261201s-vestronidase_alfa-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « La vestronidase alfa est commercialisée en France ; l'unique AMM recensée (laboratoire ULTRAGENYX GERMANY, Allemagne) est valide. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-vestronidase_alfa-1 -->

## Considérations de sécurité

Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle : aucune étude clinique ni publication ne concerne le syndrome de Scheie, et l'enzyme administrée ne remplace pas l'enzyme déficiente (IDUA).

**Pour avancer, les éléments suivants sont nécessaires :**
- Données précises sur le mécanisme d'action
- Données de sécurité issues de la notice (mises en garde, contre-indications)
- Données précliniques ou études de mécanisme montrant un effet de la bêta-glucuronidase sur les GAG accumulés dans le syndrome de Scheie
- Comparaison avec l'enzymothérapie spécifique de l'IDUA déjà disponible

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Mepsevii (vestronidase alfa) prescribing information, Ultragenyx Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=925d4e21-fd98-474d-a34d-a0b3558ed750) |
| 2026-12-01 | « unique AMM valide » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

