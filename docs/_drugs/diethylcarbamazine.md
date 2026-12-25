---
layout: default
title: Diethylcarbamazine
parent: Prédiction du modèle uniquement (L5)
nav_order: 239
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Diethylcarbamazine : nouvelle indication prédite, Lymphœdème syndromique (niveau de preuve L5). Indication d'origine : Filariose lymphatique, éléphantiasis, loase…"
monitor_inn: "diethylcarbamazine"
predicted_indications: ["syndromic lymphedema", "primary lymphedema"]
---

# Diethylcarbamazine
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

## Diéthylcarbamazine : De la filariose lymphatique au lymphœdème syndromique
{: .text-alpha }

## Résumé en Une Phrase

La diéthylcarbamazine est un antifilarien, initialement utilisé pour traiter les filarioses (filariose lymphatique, loase, onchocercose) et leurs complications telles que l'éléphantiasis et la pneumonie à éosinophiles.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **lymphœdème syndromique**, mais **aucun essai clinique** ne soutient cette direction et la littérature recueillie concerne la filariose, pas le lymphœdème syndromique.
Il s'agit d'une prédiction du modèle seule, sans validation réelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Filariose lymphatique, éléphantiasis, loase, onchocercose (texte d'indication de l'AMM non renseigné) |
| Nouvelle Indication Prédite | Lymphœdème syndromique |
| Score de Prédiction TxGNN | 0,9959 |
| Niveau de Preuve | L5 (prédiction du modèle uniquement pour l'indication ciblée ; le système source indiquait L4) |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Diethylcarbamazine est (traduction non officielle) : « Modulateur positif du récepteur GABA-A des nématodes ». Texte original en anglais : "Nematode GABA-A receptor positive modulator" ([ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937), CC BY-SA 3.0 ; consulté le 2026-12-01). D'après les connaissances générales, la diéthylcarbamazine est un microfilaricide : elle agit sur le système neuromusculaire des parasites et favorise la cytotoxicité à médiation immunitaire de l'hôte (voie de l'acide arachidonique notamment).

Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, comme le lymphœdème syndromique et les lymphœdèmes filariens, qui font déjà partie des indications d'origine. Il ne constitue pas une preuve biologique d'un effet validé sur les lymphœdèmes d'origine génétique.

Le lymphœdème syndromique résulte de défauts de développement ou génétiques du système lymphatique (voies VEGFR3, FOXC2, GJC2, par exemple), alors que le médicament cible le parasite. Aucun lien mécanistique plausible avec la pathologie sous-jacente n'a été établi. Tout bénéfice serait indirect et spéculatif.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Deux publications ont été rattachées à l'indication prédite. Elles portent sur des atteintes filariennes, non sur le lymphœdème syndromique.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [1580599](https://pubmed.ncbi.nlm.nih.gov/1580599/) | 1992 | Revue | Annual Review of Medicine | Éosinophilie pulmonaire tropicale : hyperréactivité immunitaire aux filaires (*W. bancrofti*, *B. malayi*), avec toux nocturne, dyspnée et éosinophilie sanguine |
| [24772754](https://pubmed.ncbi.nlm.nih.gov/24772754/) | 2013 | Rapport de cas | J Assoc Physicians India | Chylurie et protéinurie néphrotique secondaires à une filariose, traitées par sclérothérapie et diéthylcarbamazine ; patiente asymptomatique à 19 mois |

Pour le lymphœdème primaire (2e prédiction, score 0,9925), 19 publications ont été recueillies. Elles portent presque exclusivement sur la filariose lymphatique, l'onchocercose ou l'éosinophilie pulmonaire tropicale (épidémiologie, programmes d'élimination, revues sur les antifilariens, une méta-analyse en réseau de 2025 et un essai randomisé sur des associations à base de moxidectine en 2025). Elles soutiennent l'usage dans la maladie filarienne, pas dans le lymphœdème primaire.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63411794 | NOTEZINE 100 mg, comprimé sécable | Comprimé sécable | SANOFI WINTHROP INDUSTRIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-diethylcarbamazine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NOTEZINE 100 mg, comprimé sécable (code CIS 63411794), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement des filarioses à Wüchereria bancrofti, Brugia malayi, Brugia timori, Loa loa,

Source : [NOTEZINE 100 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63411794/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63411794 ; date d'AMM : 1997-05-02 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-diethylcarbamazine-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées. La littérature rappelle néanmoins que la diéthylcarbamazine peut provoquer des événements oculaires graves chez les personnes atteintes d'onchocercose, ce qui limite son usage dans certaines zones (Afrique subsaharienne).

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le score élevé du modèle semble refléter la proximité avec les lymphœdèmes filariens déjà connus, sans effet démontré sur les lymphœdèmes syndromiques ou primaires d'origine génétique. Aucun essai clinique n'existe, aucun lien mécanistique n'est établi.

<!-- review:begin fr-lic-20261106-diethylcarbamazine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Aucun essai clinique n'existe, aucun lien mécanistique n'est établi, et l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-diethylcarbamazine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (DrugBank) et analyse d'un éventuel lien avec les voies lymphatiques génétiques
- Mises en garde et contre-indications de la notice ANSM (bloquant pour l'évaluation de sécurité)
- Données précliniques ou études observationnelles sur le lymphœdème non filarien
- Clarification du statut réglementaire

<!-- review:begin fr-lic-20261106-diethylcarbamazine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire, l'AMM étant annulée et sans indication renseignée » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-diethylcarbamazine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « l'AMM étant annulée et sans indication renseignée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NOTEZINE 100 mg, comprimé sécable est citée | Section sourcée ajoutée | [NOTEZINE 100 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63411794/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

