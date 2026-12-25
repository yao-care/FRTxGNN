---
layout: default
title: Delamanid
parent: Prédiction du modèle uniquement (L5)
nav_order: 223
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "delamanid"
predicted_indications: ["allergic urticaria"]
description: "Delamanid : nouvelle indication prédite, Allergic urticaria (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Delamanid
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Delamanid: Allergic urticaria
{: .text-alpha }

## Résumé en Une Phrase

Delamanid est un antituberculeux de la famille des nitroimidazoles, initialement utilisé pour le traitement de la tuberculose multirésistante.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **tuberculose bovine**, mais aucun essai clinique n'est enregistré pour cette indication et **1 seule publication** (une étude génomique indirecte) est disponible.
La prédiction repose donc essentiellement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Allergic urticaria |
| Score de Prédiction TxGNN | 0.9956 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Delamanid est (traduction non officielle) : « Inhibiteur de Mycobacterium tuberculosis H37Rv ». Texte original en anglais : "Mycobacterium tuberculosis H37Rv inhibitor" ([ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances générales, delamanid est un promédicament nitroimidazolé qui inhibe la synthèse des acides mycoliques chez *Mycobacterium tuberculosis*. Son efficacité dans la tuberculose multirésistante est établie.

*Mycobacterium bovis*, agent de la tuberculose bovine et de la tuberculose zoonotique humaine, appartient au même complexe *M. tuberculosis*. Une activité est donc plausible sur le plan mécanistique. Toutefois, la sensibilité de *M. bovis* à delamanid n'a pas été établie dans les données disponibles.

Le score élevé du modèle reflète surtout la proximité avec l'indication tuberculeuse déjà approuvée. La seule publication disponible est une étude de diversité génétique et de résistance de *M. bovis* par séquençage du génome entier. Elle n'a pas testé delamanid et ne constitue qu'une preuve indirecte.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39487429](https://pubmed.ncbi.nlm.nih.gov/39487429/) | 2024 | Cohorte | BMC Genomics | Séquençage du génome entier d'isolats de *M. bovis* issus de tuberculose zoonotique : diversité génétique et caractéristiques de résistance aux médicaments. Delamanid n'est pas évalué. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64639797 | DELTYBA 50 mg, comprimé pelliculé | Comprimé pelliculé | OTSUKA NOVEL PRODUCTS (ALLEMAGNE) | Active |
| 62314890 | DELTYBA 25 mg, comprimés dispersibles | Comprimé dispersible | OTSUKA NOVEL PRODUCTS (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-delamanid-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DELTYBA 25 mg, comprimés dispersibles (code CIS 62314890), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Deltyba est indiqué dans le cadre d’une association appropriée avec d’autres médicaments dans le traitement de la tuberculose pulmonaire multirésistante (TB-MR) chez les adultes, les adolescents, les enfants et les nourrissons ayant un poids corporel supérieur ou égal à 10 kg, lorsque l’utilisation d’un autre schéma thérapeutique efficace est impossible pour des raisons de résistance ou d’intolérance (voir rubriques 4.2, 4.4 et 5.1).
> Il convient de tenir compte des recommandations officielles concernant l’utilisation appropriée des antibactériens.

Source : [DELTYBA 25 mg, comprimés dispersibles — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/deltyba-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62314890 ; date d'AMM : 2021-09-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-delamanid-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose sur le score du modèle et sur une seule étude génomique indirecte, sans essai clinique ni donnée de sensibilité à delamanid.
- Les données de sécurité de la notice ne sont pas disponibles.

<!-- review:begin fr-lic-20261106-delamanid-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les deux AMM françaises sont annulées et les données de sécurité de la notice ne sont pas disponibles. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-delamanid-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données de sensibilité *in vitro* de *M. bovis* à delamanid (CMI)
- Données détaillées sur le mécanisme d'action
- Mises en garde et contre-indications issues de la notice ANSM
- Précisions sur la situation réglementaire actuelle de delamanid en France

---

## Annexe : Autres indications prédites (à titre informatif)

Le même modèle a prédit d'autres indications, toutes sans preuve solide.

| Indication prédite | Score TxGNN | Niveau de preuve | Décision | Commentaire |
|------|------|------|------|------|
| Urticaire allergique | 0,9956 | L5 | Hold | Aucun lien mécanistique plausible ; probable artefact du modèle |

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es deux AMM françaises sont annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DELTYBA 25 mg, comprimés dispersibles est citée | Section sourcée ajoutée | [DELTYBA 25 mg, comprimés dispersibles — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/deltyba-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

