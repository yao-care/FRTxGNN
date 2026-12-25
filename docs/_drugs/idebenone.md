---
layout: default
title: Idebenone
parent: Prédiction du modèle uniquement (L5)
nav_order: 387
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "idebenone"
predicted_indications: ["hepatic porphyria", "primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "hepatopulmonary syndrome", "immune-mediated necrotizing myopathy", "osteogenesis imperfecta-retinopathy-seizures-intellectual disability syndrome", "antisynthetase syndrome", "focal myositis"]
description: "Idebenone : nouvelle indication prédite, Porphyrie hépatique (hepatic porphyria) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Idebenone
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

## Idebenone: Porphyrie hépatique (hepatic porphyria)
{: .text-alpha }

## Résumé en Une Phrase

L'idébénone (RAXONE 150 mg, comprimé pelliculé) était initialement utilisée pour le traitement de la neuropathie optique héréditaire de Leber.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **porphyrie hépatique**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Porphyrie hépatique (hepatic porphyria) |
| Score de Prédiction TxGNN | 0.9992 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Idebenone est (traduction non officielle) : « Antioxydant et transporteur d'électrons mitochondrial ». Texte original en anglais : "Antioxidant and mitochondrial electron carrier" ([ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, l'idébénone est un analogue synthétique de la benzoquinone à chaîne courte, apparenté à la coenzyme Q10. Elle agit comme antioxydant et transporteur d'électrons dans la chaîne respiratoire mitochondriale. Son efficacité dans la neuropathie optique héréditaire de Leber, une maladie mitochondriale, est l'indication de référence du médicament.

Un lien avec la porphyrie hépatique reste spéculatif : le stress oxydant et le dysfonctionnement mitochondrial pourraient intervenir dans les troubles de la synthèse de l'hème. Cette hypothèse n'est étayée par aucune donnée compilée pour ce rapport.

Le score élevé (0,9992) doit être interprété avec prudence. Il provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Plusieurs autres maladies hépatiques et portales présentent des scores identiques ou quasi identiques, ce qui ne suggère pas un signal propre à la maladie.

**Autres indications prédites (toutes de niveau L5, sans essai ni publication, décision Hold) :**

| Rang | Maladie | Score TxGNN |
|------|------|------|
| 2 | Thrombose portale primitive | 0,9992 |
| 3 | Hypertension portale non cirrhotique familiale à début précoce | 0,9992 |
| 4 | Cirrhose idiopathique associée au cuivre | 0,9992 |
| 5 | Sclérose hépatoportale | 0,9992 |
| 6 | Syndrome hépatopulmonaire | 0,9992 |
| 7 | Myopathie nécrosante à médiation immunitaire | 0,9976 |
| 8 | Syndrome ostéogenèse imparfaite-rétinopathie-convulsions-déficience intellectuelle | 0,9975 |
| 9 | Syndrome des antisynthétases | 0,9975 |
| 10 | Myosite focale | 0,9974 |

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
| 62612837 | RAXONE 150 mg, comprimé pelliculé | Comprimé pelliculé | CHIESI FARMACEUTICI | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-idebenone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RAXONE 150 mg, comprimé pelliculé (code CIS 62612837), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Raxone est indiqué dans le traitement des troubles de la vision chez les patients adolescents et adultes atteints de neuropathie optique héréditaire de Leber (NOHL) (voir rubrique 5.1).

Source : [RAXONE 150 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/raxone-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62612837 ; date d'AMM : 2015-09-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-idebenone-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Les mises en garde et contre-indications de la notice n'ont pas pu être exploitées, et aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, avec une plausibilité mécanistique faible à spéculative.
- Les données de sécurité de la notice sont absentes, ce qui bloque le passage à l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-idebenone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La seule AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque le passage à l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-idebenone-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications)
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Réaliser une recherche ciblée dans la littérature et les registres d'essais sur l'idébénone dans la porphyrie hépatique
- Vérifier si les scores identiques observés pour plusieurs maladies hépatiques reflètent des similarités apprises par le modèle TxGNN (deep learning) entre maladies apparentées plutôt qu'une preuve biologique
- Évaluer la faisabilité d'une voie d'administration, la compatibilité n'ayant pas été établie
- Clarifier le statut réglementaire

<!-- review:begin fr-lic-20261106-idebenone-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire, l'AMM étant annulée » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-idebenone-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « a seule AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « l'AMM étant annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RAXONE 150 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [RAXONE 150 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/raxone-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

