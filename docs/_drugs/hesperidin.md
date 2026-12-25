---
layout: default
title: Hesperidin
parent: Prédiction du modèle uniquement (L5)
nav_order: 378
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Hesperidin : nouvelle indication prédite, Néoplasie myéloproliférative (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées"
monitor_inn: "hesperidin"
predicted_indications: ["myeloproliferative neoplasm", "monocytic leukemia", "spermatocytic seminoma", "tubular variant testicular seminoma", "gestational trophoblastic neoplasm"]
---

# Hesperidin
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

## Hespéridine : D'une indication non documentée à la néoplasie myéloproliférative
{: .text-alpha }

## Résumé en Une Phrase

L'hespéridine est un flavonoïde (flavanone glycosylée) commercialisé en France sous forme de comprimés pelliculés (FLAVONOIDES ZENTIVA CONSEIL). Les données compilées ne précisent aucune indication d'origine.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **néoplasie myéloproliférative**, mais **aucun essai clinique** et **une seule publication** (étude in silico) soutiennent actuellement cette direction.

<!-- review:begin fr-lic-20261106-hesperidin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les données compilées ne précisent aucune indication d'origine, et ces autorisations sont aujourd'hui annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-hesperidin-1 -->

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées |
| Nouvelle Indication Prédite | Néoplasie myéloproliférative |
| Score de Prédiction TxGNN | 0,9947 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, l'hespéridine est un flavonoïde de la classe des flavanones glycosylées. Son indication d'origine n'est pas renseignée dans les autorisations françaises compilées, et l'applicabilité mécanistique à la nouvelle indication reste à démontrer.

La seule publication associée est une étude de docking moléculaire *in silico* (2019) portant sur le domaine kinase de BCR-ABL dans la leucémie myéloïde chronique (LMC), une néoplasie myéloproliférative apparentée mais distincte. Elle suggère un possible effet inhibiteur de kinase, sans aucune validation expérimentale ou clinique.

Il faut aussi relever une limite pharmacologique : l'hespéridine a une faible biodisponibilité orale, de sorte qu'atteindre des concentrations systémiques efficaces au niveau d'une cible kinase est incertain. Le score élevé de TxGNN (0,9947) reste une prédiction de modèle, non corroborée par des preuves réelles.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31759365](https://pubmed.ncbi.nlm.nih.gov/31759365/) | 2019 | Étude in silico | Asian Pacific Journal of Cancer Prevention | Repositionnement de médicaments par méthodes informatiques pour cibler le domaine kinase de BCR dans la LMC, afin de contourner la résistance aux inhibiteurs de tyrosine kinase via Grb-2 |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69840366 | FLAVONOIDES ZENTIVA CONSEIL 500 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 66701450 | FLAVONOIDES ZENTIVA CONSEIL 1000 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-hesperidin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FLAVONOIDES ZENTIVA CONSEIL 1000 mg, comprimé pelliculé (code CIS 66701450), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> FLAVONOIDES ZENTIVA CONSEIL est indiqué chez l’adulte pour :
> Le traitement de l’insuffisance chronique veineuse des membres inférieurs, en cas de développement des symptômes fonctionnels suivants :
> · jambes lourdes et gonflement ;
> · douleur ;
> · crampes nocturnes des membres inférieurs.

Source : [FLAVONOIDES ZENTIVA CONSEIL 1000 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66701450/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66701450 ; date d'AMM : 2023-06-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-hesperidin-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle TxGNN (niveau L5) et sur une seule étude in silico, sans essai clinique. Les informations de sécurité sont absentes, ce qui empêche de passer au criblage de sécurité.

<!-- review:begin fr-lic-20261106-hesperidin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les autorisations françaises sont annulées et les informations de sécurité sont absentes, ce qui empêche de passer au criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-hesperidin-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications), point bloquant
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Obtenir une validation expérimentale *in vitro* sur des modèles de néoplasie myéloproliférative
- Évaluer la biodisponibilité et la faisabilité d'atteindre des concentrations efficaces par voie orale
- Clarifier l'indication d'origine

<!-- review:begin fr-lic-20261106-hesperidin-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier l'indication d'origine et la raison de l'annulation des AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-hesperidin-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et ces autorisations sont aujourd'hui annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « es autorisations françaises sont annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et la raison de l'annulation des AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FLAVONOIDES ZENTIVA CONSEIL 1000 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [FLAVONOIDES ZENTIVA CONSEIL 1000 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66701450/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

