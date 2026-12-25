---
layout: default
title: Glucarpidase
parent: Prédiction du modèle uniquement (L5)
nav_order: 367
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Glucarpidase : nouvelle indication prédite, Cataracte diabétique (niveau de preuve L5). Indication d'origine : Non renseignée dans les données disponibles"
monitor_inn: "GLUCARPIDASE"
predicted_indications: ["diabetic cataract", "diabetic retinopathy", "craniostenosis cataract", "mature cataract", "tetanic cataract", "diabetes mellitus type 2 associated cataract", "immature cataract", "cortical cataract", "nuclear senile cataract", "senile cataract"]
---

# Glucarpidase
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

## Glucarpidase : D'une indication non documentée à la Cataracte diabétique
{: .text-alpha }

## Résumé en Une Phrase

Glucarpidase est une enzyme recombinante (carboxypeptidase G2) qui hydrolyse le méthotrexate et d'autres folates en métabolites inactifs. Son indication d'origine n'est pas renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **cataracte diabétique**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données disponibles |
| Nouvelle Indication Prédite | Cataracte diabétique |
| Score de Prédiction TxGNN | 0,9985 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Glucarpidase (traduction non officielle) : « La glucarpidase est une enzyme bactérienne recombinante qui hydrolyse le résidu glutamate carboxy-terminal de l'acide folique et des antifolates classiques tels que le méthotrexate. La glucarpidase convertit le méthotrexate en ses métabolites inactifs, l'acide 4-désoxy-4-amino-N 10 -méthylptéroïque (DAMPA) et le glutamate. » Texte original en anglais : "Glucarpidase is a recombinant bacterial enzyme that hydrolyzes the carboxyl- terminal glutamate residue from folic acid and classical antifolates such as methotrexate. Glucarpidase converts methotrexate to its inactive metabolites 4-deoxy-4-amino-N 10 - methylpteroic acid (DAMPA) and glutamate." ([DailyMed: Voraxaze (glucarpidase) prescribing information, BTG International Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acaef5a6-b740-40e3-8ffe-74a75c74745c), version du 2024-11-27 ; consulté le 2026-11-19). D'après les connaissances générales, le glucarpidase est une enzyme bactérienne recombinante qui dégrade le méthotrexate extracellulaire et les folates. Elle est administrée par voie intraveineuse.

**Cette prédiction n'est pas étayée sur le plan mécanistique.** Le glucarpidase n'a aucune action connue sur la voie des polyols, l'aldose réductase, la glycation ni l'opacification du cristallin. Sa taille (grosse enzyme) et sa voie systémique rendent par ailleurs une pénétration oculaire peu plausible.

Le score élevé (0,9985) est à interpréter avec prudence. Plusieurs sous-types de cataracte (mature, immature, tétanique, associée au diabète de type 2, etc.) reçoivent des scores quasi identiques (≈ 0,9983). Ces scores proviennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises par le modèle entre maladies proches, et non des preuves biologiques, plutôt qu'un signal spécifique à la maladie. Les autres prédictions du classement (rétinopathie diabétique, cataractes sénile, corticale, nucléaire, craniosténose avec cataracte) souffrent des mêmes limites : aucun lien mécanistique ni donnée clinique.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60176597 | VORAXAZE 1000 unités, poudre pour solution injectable | Poudre pour solution injectable | SERB | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-glucarpidase-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VORAXAZE 1000 unités, poudre pour solution injectable (code CIS 60176597), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Voraxaze est indiqué pour réduire la concentration plasmatique toxique de méthotrexate chez les adultes et les enfants (à partir de 28 jours) présentant une élimination retardée du méthotrexate ou un risque de toxicité du méthotrexate.

Source : [VORAXAZE 1000 unités, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/voraxaze-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60176597 ; date d'AMM : 2022-01-11 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-glucarpidase-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 8 interactions de niveau modéré identifiées (source : DDInter) :
  - Proguanil
  - Triméthoprime
  - Lévoleucovorine
  - Pémétrexed
  - Pralatrexate
  - Pyriméthamine
  - Leucovorine (acide folinique)
  - Triméthrexate

  Ces interactions concernent principalement des médicaments liés au métabolisme des folates (antifolates et folates).

Veuillez consulter la notice pour les mises en garde et contre-indications.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible.

<!-- review:begin fr-lic-20261106-glucarpidase-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible. De plus, l'AMM française est annulée et les données de sécurité issues de la notice sont manquantes, ce qui bloque l'évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-glucarpidase-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde, contre-indications, indication approuvée)
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Identifier un lien biologique plausible entre l'activité enzymatique et la physiopathologie de la cataracte, avec des études précliniques (niveau L4) avant toute considération clinique
- Évaluer la faisabilité d'une voie d'administration oculaire, la voie intraveineuse actuelle étant peu compatible avec l'indication visée

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et les données de sécurité issues de la notice sont manquantes, ce qui bloque l'évaluation de sécurité » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Voraxaze (glucarpidase) prescribing information, BTG International Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acaef5a6-b740-40e3-8ffe-74a75c74745c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VORAXAZE 1000 unités, poudre pour solution injectable est citée | Section sourcée ajoutée | [VORAXAZE 1000 unités, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/voraxaze-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

