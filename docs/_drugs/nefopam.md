---
layout: default
title: Nefopam
parent: Prédiction du modèle uniquement (L5)
nav_order: 529
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "nefopam"
predicted_indications: ["craniostenosis cataract", "immature cataract", "mature cataract", "diabetes mellitus type 2 associated cataract", "tetanic cataract", "nuclear senile cataract", "cortical cataract", "senile cataract", "diabetic cataract", "lumbar spinal stenosis"]
description: "Nefopam : nouvelle indication prédite, Craniostenosis cataract (niveau de preuve L5)."
---

# Nefopam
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

## Nefopam: Craniostenosis cataract
{: .text-alpha }

## Résumé en Une Phrase

Le néfopam est un analgésique d'action centrale non opioïde, commercialisé en France sous la forme injectable (ACUPAN 20 mg/2 mL). L'indication d'origine n'est pas renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **cataracte avec craniosténose** (syndrome rare), avec un score très élevé mais **aucun essai clinique et aucune publication** à l'appui de cette prédiction précise.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Nouvelle Indication Prédite | Craniostenosis cataract |
| Score de Prédiction TxGNN | 0.9998 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 12 sur 12) |
| Nombre d'AMM | 12 (valides : 12) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles dans le dossier source. D'après les connaissances générales, le néfopam est un analgésique d'action centrale qui inhibe la recapture de la sérotonine, de la noradrénaline et de la dopamine, et module les canaux sodiques et calciques voltage-dépendants.

Il n'existe **aucun lien mécanistique connu** entre ce profil pharmacologique et la cataracte avec craniosténose, un syndrome rare associant une atteinte du cristallin et une fusion prématurée des sutures crâniennes.

La prédiction doit donc être considérée comme une **hypothèse purement algorithmique**. Huit autres formes de cataracte (immature, mature, sénile, nucléaire, corticale, diabétique, etc.) reçoivent des scores similaires, sans plus de preuves.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62580656 | ACUPAN 20 mg/2 mL, solution injectable | Solution injectable | BIOCODEX | Active |
| 60325201 | NEFOPAM MEDISOL 20 mg/2 ml, solution injectable | Solution injectable | MEDISOL | Active |
| 60601468 | NEFOPAM PANPHARMA 30 mg, comprimé pelliculé | Comprimé pelliculé | LABORATOIRE CEVIDRA | Active |
| 61120249 | NEFOPAM BIOGARAN 20 mg/2 mL, solution injectable | Solution injectable | BIOCODEX | Active |
| 62227567 | NEFOPAM VIATRIS 20 mg/2 ml, solution injectable | Solution injectable | VIATRIS SANTE | Active |
| 62781958 | NEFOPAM BIOGARAN 30 mg, comprimé pelliculé | Comprimé pelliculé | BIOCODEX | Active |
| 65879902 | NEFOPAM PANPHARMA 20 mg/2 mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | PANMEDICA | Active |
| 66446117 | NEFOPAM TEVA 20 mg/2 mL, solution injectable | Solution injectable | TEVA (PAYS-BAS) | Active |
| 68701965 | NEFOPAM ARROW 20 mg/2 ml, solution injectable | Solution injectable | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 68943687 | ACUPAN, comprimé | Comprimé | BIOCODEX | Active |
| 69707679 | NEFOPAM VENIPHARM 20 mg/2 mL, solution injectable | Solution injectable | VENIPHARM | Active |
| 67461595 | NEFOPAM EG 20 mg/2 ml, solution injectable | Solution injectable | EG LABO - LABORATOIRES EUROGENERICS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-nefopam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NEFOPAM MEDISOL 20 mg/2 ml, solution injectable (code CIS 60325201), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement symptomatique des affections douloureuses aiguës, notamment des douleurs post opératoires.

Source : [NEFOPAM MEDISOL 20 mg/2 ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60325201/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60325201 ; date d'AMM : 2015-03-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-nefopam-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées, et aucune contre-indication issue du graphe de connaissances n'est répertoriée.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5). Il n'y a ni essai clinique, ni publication, ni mécanisme plausible reliant le néfopam à cette maladie rare.
- Les informations de sécurité issues de la notice sont indisponibles.

<!-- review:begin fr-lic-20261106-nefopam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'unique AMM française est abrogée, et les informations de sécurité issues de la notice sont indisponibles. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-nefopam-1 -->

**Piste alternative à noter :** parmi les prédictions moins bien classées, la **sténose lombaire** (score 0,9997) est la seule qui dispose de publications (4 références, niveau L3). Il s'agit d'études sur le néfopam périopératoire : douleur postopératoire, dysesthésies et épargne des opioïdes en chirurgie du rachis. Elles concernent le contrôle des symptômes et non la modification de la maladie. Une étude randomisée en double aveugle de 2023 (73 patients) pourrait justifier un niveau L2 si son design est confirmé. Un cas de **crises convulsives / état de mal épileptique** attribué au néfopam impose une évaluation attentive de la sécurité. Cette piste, davantage plausible sur le plan pharmacologique, mérite d'être évaluée séparément.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice officielle (ANSM) pour les mises en garde et contre-indications.
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank) pour analyser un éventuel lien mécanistique.
- Pour la cataracte avec craniosténose : une justification biologique préclinique avant tout investissement clinique.
- Pour la sténose lombaire : confirmer le design des études (essai randomisé ou non), puis réaliser une revue de sécurité centrée sur le risque convulsif.

<!-- review:begin fr-lic-20261106-nefopam-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Récupérer la notice officielle (ANSM) pour les mises en garde et contre-indications, et clarifier le statut réglementaire de l'AMM abrogée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-nefopam-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'unique AMM française est abrogée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et clarifier le statut réglementaire de l'AMM abrogée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NEFOPAM MEDISOL 20 mg/2 ml, solution injectable est citée | Section sourcée ajoutée | [NEFOPAM MEDISOL 20 mg/2 ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60325201/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

