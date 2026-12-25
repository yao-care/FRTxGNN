---
layout: default
title: Corifollitropin Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 198
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Corifollitropin Alfa : nouvelle indication prédite, Gastroduodénite (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées (texte d'indication vide po…"
monitor_inn: "corifollitropin alfa"
predicted_indications: ["gastroduodenitis", "migraine disorder", "peptic ulcer disease", "migraine with brainstem aura", "Raynaud disease", "pulmonary hypertension", "kyphoscoliotic heart disease"]
---

# Corifollitropin Alfa
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Corifollitropine alfa : De l'indication originale (non renseignée) à la gastroduodénite
{: .text-alpha }

## Résumé en Une Phrase

La corifollitropine alfa est un analogue recombinant de la FSH à longue durée d'action (sous-unité bêta de la FSH fusionnée au peptide C-terminal de l'hCG), commercialisée sous le nom ELONVA. Le modèle TxGNN la prédit comme potentiellement efficace pour la **gastroduodénite**, avec un score élevé. Cependant, **aucun essai clinique et aucune publication** ne soutiennent actuellement cette prédiction, qui repose uniquement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées (texte d'indication vide pour les AMM) |
| Nouvelle Indication Prédite | Gastroduodénite |
| Score de Prédiction TxGNN | 0,9965 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Corifollitropin Alfa est (traduction non officielle) : « Agoniste des récepteurs de l'hormone folliculo-stimulante ». Texte original en anglais : "Follicle stimulating hormone receptor agonist" ([ChEMBL CHEMBL2108185 (corifollitropin alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108185), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances générales, la corifollitropine alfa agit sur les récepteurs de la FSH dans les gonades. Elle est utilisée en stimulation ovarienne contrôlée en procréation médicalement assistée, mais cette indication n'est pas confirmée par les textes d'AMM disponibles.

**Aucun lien mécanistique crédible n'a été identifié** entre la stimulation du récepteur de la FSH et la maladie gastroduodénale. La muqueuse gastroduodénale n'est pas connue pour dépendre de la signalisation de ce récepteur. Le score élevé (0,9965) reflète très probablement une proximité dans le réseau de connaissances plutôt qu'une réalité biologique.

**Autres prédictions du modèle** (toutes de niveau L5, sans essai ni publication, toutes en Hold) :

| Maladie prédite | Score TxGNN | Commentaire |
|------|------|------|
| Migraine | 0,9963 | Lien hormonal indirect et spéculatif ; la stimulation ovarienne pourrait aggraver une migraine hormono-sensible |
| Ulcère peptique | 0,9961 | Aucun mécanisme identifié ; le score provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, non une preuve biologique |
| Migraine avec aura du tronc cérébral | 0,9959 | Sous-type rare lié à des canalopathies ; aucun lien plausible |
| Maladie de Raynaud | 0,9959 | Lien purement prédictif |
| Hypertension pulmonaire | 0,9944 | Aucun mécanisme établi ; risques thromboemboliques et de déplacements liquidiens (SHSO) possibles |
| Cardiopathie cyphoscoliotique | 0,9936 | Aucune justification biologique |

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64036190 | ELONVA 150 microgrammes, solution injectable | Solution injectable | ORGANON (HOLLANDE) | Active |
| 66844562 | ELONVA 100 microgrammes, solution injectable | Solution injectable | ORGANON (HOLLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Titulaire : ORGANON (Pays-Bas).

<!-- review:begin fr-lsmpc-20261225-corifollitropin_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ELONVA 150 microgrammes, solution injectable (code CIS 64036190), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Elonva est indiqué dans la stimulation ovarienne contrôlée (SOC) en association avec un antagoniste de la Gonadotrophin Releasing Hormone (GnRH) pour induire le développement de follicules multiples chez les femmes traitées dans le cadre d’un programme d’assistance médicale à la procréation (AMP).
> Elonva est indiqué pour le traitement des hommes adolescents (âgés de 14 ans et plus) atteints d’hypogonadisme hypogonadotrope (HH), en association avec la Gonadotrophine Chorionique humaine (hCG).

Source : [ELONVA 150 microgrammes, solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/elonva-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 64036190 ; date d'AMM : 2010-01-25 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-corifollitropin_alfa-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

À titre de contexte, deux prédictions appellent une vigilance particulière : dans la migraine, la stimulation ovarienne pourrait aggraver une forme hormono-sensible ; dans l'hypertension pulmonaire, le syndrome d'hyperstimulation ovarienne et les risques thromboemboliques constitueraient une préoccupation de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la gastroduodénite repose uniquement sur le modèle (L5), sans essai clinique, sans publication ni lien mécanistique plausible.
- Les informations de sécurité de la notice ne sont pas disponibles.

<!-- review:begin fr-lic-20261106-corifollitropin_alfa-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les deux AMM françaises sont annulées et les informations de sécurité de la notice ne sont pas disponibles. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-corifollitropin_alfa-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération de la notice de l'ANSM (mises en garde et contre-indications), point bloquant pour toute évaluation de sécurité
- Données détaillées sur le mécanisme d'action (via DrugBank)
- Confirmation de l'indication originale de la corifollitropine alfa
- Preuves précliniques ou observationnelles étayant un lien entre la signalisation FSH et la pathologie gastroduodénale, avant toute réévaluation

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es deux AMM françaises sont annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL2108185 (corifollitropin alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108185) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ELONVA 150 microgrammes, solution injectable est citée | Section sourcée ajoutée | [ELONVA 150 microgrammes, solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/elonva-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

