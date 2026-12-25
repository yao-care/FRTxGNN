---
layout: default
title: Inotersen
parent: Prédiction du modèle uniquement (L5)
nav_order: 398
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Inotersen : nouvelle indication prédite, Porphyrie aiguë intermittente (niveau de preuve L5). Indication d'origine : Non renseignée dans l'AMM française"
monitor_inn: "inotersen"
predicted_indications: ["acute intermittent porphyria", "appendicitis", "IgG4-related pachymeningitis", "IgG4-related retroperitoneal fibrosis", "non-infectious meningitis", "peritonitis", "infectious meningitis", "IgG4-related mesenteritis", "IgG4-related mediastinitis", "eosinophilic angiocentric fibrosis"]
---

# Inotersen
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

## Inotersen : De l'amylose héréditaire à transthyrétine à la Porphyrie Aiguë Intermittente
{: .text-alpha }

## Résumé en Une Phrase

Inotersen est un oligonucléotide antisens ciblant l'ARN messager de la transthyrétine (TTR). Dans les données compilées pour ce report, aucune indication d'origine n'est renseignée dans l'AMM française.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **Porphyrie Aiguë Intermittente**, mais **aucun essai clinique** n'est enregistré et **une seule publication** (une revue générale) y est associée : la prédiction repose essentiellement sur le modèle.

<!-- review:begin fr-lic-20261106-inotersen-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Dans les données compilées pour ce report, aucune indication d'origine n'est renseignée dans l'AMM française, et la spécialité (TEGSEDI) n'y figure plus qu'à l'état d'AMM annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-inotersen-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans l'AMM française |
| Nouvelle Indication Prédite | Porphyrie aiguë intermittente |
| Score de Prédiction TxGNN | 0,9992 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Inotersen est (traduction non officielle) : « Inhibiteur antisens de l'ARNm de la transthyrétine ». Texte original en anglais : "Transthyretin mRNA antisense inhibitor" ([ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537), CC BY-SA 3.0 ; consulté le 2026-12-01). D'après les connaissances générales, inotersen est un oligonucléotide antisens qui cible l'ARNm de la TTR afin de réduire la production de la protéine, ce qui est la logique appliquée dans l'amylose héréditaire à transthyrétine (hATTR) avec polyneuropathie.

La porphyrie aiguë intermittente est un trouble hépatique de la biosynthèse de l'hème (déficit en HMBS) avec des manifestations neuropathiques. Le seul lien identifié est une revue générale sur les maladies neuromusculaires génétiques et les thérapies à base d'oligonucléotides, qui traite à la fois des neuropathies héréditaires et des traitements ciblant l'ARN.

Aucun lien mécanistique direct entre l'inhibition de la TTR et la physiopathologie de la porphyrie n'est établi. Le score élevé du modèle reflète probablement une proximité dans le réseau de connaissances via des phénotypes de neuropathie partagés, plutôt qu'un véritable mécanisme thérapeutique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [30847674](https://pubmed.ncbi.nlm.nih.gov/30847674/) | 2019 | Revue | Neurological Sciences | Revue des maladies neuromusculaires génétiques et des nouvelles thérapies des neuropathies périphériques, dont l'amylose hATTR ; aucune donnée directe sur la porphyrie aiguë intermittente |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60789511 | TEGSEDI 284 mg, solution injectable en seringue préremplie | Solution injectable | AKCEA THERAPEUTICS IRELAND (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-inotersen-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TEGSEDI 284 mg, solution injectable en seringue préremplie (code CIS 60789511), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Tegsedi est indiqué dans le traitement de la polyneuropathie de stade 1 ou de stade 2 chez les patients adultes atteints d’amylose à transthyrétine héréditaire (hATTR).

Source : [TEGSEDI 284 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tegsedi-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60789511 ; date d'AMM : 2018-07-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-inotersen-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : thrombopénie, glomérulonéphrite. Ces deux risques sont à prendre au sérieux, notamment dans les pathologies pouvant atteindre le rein.
- **Interactions Médicamenteuses** : 132 interactions recensées. Principales interactions de niveau majeur :
  - Amphotéricine B (y compris formes lipidiques, liposomale et sulfate de cholestéryle)
  - Acide acétylsalicylique
  - Mésalazine, balsalazide, olsalazine, sulfasalazine
  - Aminosides : kanamycine, néomycine, streptomycine
  - Vancomycine, polymyxine B
  - Acide iothalamique
  - Interactions de niveau modéré : dexfenfluramine, fenfluramine, exénatide, naltrexone, sibutramine

Veuillez consulter la notice pour les mises en garde et contre-indications officielles ; ces informations n'ont pas pu être récupérées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle, sans essai clinique ni donnée directe, avec un lien mécanistique non établi. Les données de sécurité officielles manquent, ce qui bloque l'évaluation de sécurité.
- Les neuf autres indications prédites (appendicite, méningites, péritonite, atteintes liées aux IgG4, etc.) sont de niveau L5 et également en Hold.

<!-- review:begin fr-lic-20261106-inotersen-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée et les données de sécurité officielles manquent, ce qui bloque l'évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-inotersen-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde, contre-indications) auprès de l'ANSM
- Obtenir les données sur le mécanisme d'action via DrugBank
- Démontrer un lien biologique plausible entre la réduction de la TTR et la porphyrie (études précliniques)
- Évaluer le profil de risque (thrombopénie, glomérulonéphrite) au regard de l'indication visée

<!-- review:begin fr-lic-20261106-inotersen-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Évaluer le profil de risque (thrombopénie, glomérulonéphrite) au regard de l'indication visée / Clarifier le statut réglementaire de l'AMM annulée » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-inotersen-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et la spécialité (TEGSEDI) n'y figure plus qu'à l'état d'AMM annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « 'AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarifier le statut réglementaire de l'AMM annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL4297537 (inotersen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297537) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TEGSEDI 284 mg, solution injectable en seringue préremplie est citée | Section sourcée ajoutée | [TEGSEDI 284 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tegsedi-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

