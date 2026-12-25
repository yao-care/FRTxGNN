---
layout: default
title: Safinamide
parent: Prédiction du modèle uniquement (L5)
nav_order: 689
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "safinamide"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration"]
description: "Safinamide : nouvelle indication prédite, Encéphalite subaiguë de Rasmussen (Rasmussen subacute encephalitis) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Safinamide
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Safinamide: Encéphalite subaiguë de Rasmussen (Rasmussen subacute encephalitis)
{: .text-alpha }

## Résumé en Une Phrase

Safinamide est un inhibiteur réversible de la MAO-B, initialement utilisé dans le traitement de la maladie de Parkinson.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**encéphalite subaiguë de Rasmussen**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : la prédiction repose uniquement sur le score du modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Encéphalite subaiguë de Rasmussen (Rasmussen subacute encephalitis) |
| Score de Prédiction TxGNN | 0.9963 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Safinamide (traduction non officielle) : « Le mécanisme précis par lequel XADAGO exerce ses effets thérapeutiques dans la MP est inconnu. XADAGO est un inhibiteur de la monoamine oxydase B (MAO-B). On pense que l'inhibition de l'activité de la MAO-B, en bloquant le catabolisme de la dopamine, entraîne une augmentation des taux de dopamine et, par la suite, une augmentation de l'activité dopaminergique dans le cerveau. » Texte original en anglais : "The precise mechanism by which XADAGO exerts its therapeutic effects in PD is unknown. XADAGO is an inhibitor of monoamine oxidase B (MAO-B). Inhibition of MAO-B activity, by blocking the catabolism of dopamine, is thought to result in an increase in dopamine levels and a subsequent increase in dopaminergic activity in the brain." ([DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2), version du 2026-10-05 ; consulté le 2026-11-19). D'après les connaissances générales, safinamide est un inhibiteur réversible de la MAO-B qui bloque aussi les canaux sodiques voltage-dépendants et réduit la libération de glutamate. Ces propriétés pourraient, en théorie, être pertinentes pour les crises épileptiques et les lésions excitotoxiques ou neuro-inflammatoires de l'encéphalite de Rasmussen.

Le lien reste toutefois spéculatif. L'encéphalite de Rasmussen est principalement due à une destruction auto-immune médiée par les lymphocytes T, et aucun lien direct entre safinamide et ce processus n'a été démontré. La seule base de cette prédiction est le score élevé de TxGNN.

À titre de comparaison, deux autres indications prédites présentent des liens encore plus faibles ou différents : la **myélite** (score 0,9946), pour laquelle l'effet neuroprotecteur du médicament ne répond pas aux causes inflammatoires ou infectieuses sous-jacentes, et la **neurodégénérescence associée à PLA2G6** (score 0,9922), la plus plausible biologiquement en raison de ses manifestations parkinsoniennes, mais seulement pour un bénéfice symptomatique moteur, sans effet sur le défaut sous-jacent. Aucune de ces trois prédictions ne dispose de preuves cliniques.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61882445 | XADAGO 50 mg, comprimé pelliculé | Comprimé pelliculé | ZAMBON (ITALIE) | Active |
| 66932795 | XADAGO 100 mg, comprimé pelliculé | Comprimé pelliculé | ZAMBON (ITALIE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-safinamide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de XADAGO 50 mg, comprimé pelliculé (code CIS 61882445), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Xadago est indiqué en association à une dose stable de lévodopa (L-dopa) seule ou en association avec d’autres médicaments antiparkinsoniens chez des patients adultes atteints d’une maladie de Parkinson (MP) idiopathique fluctuant à un stade intermédiaire ou avancé de la maladie.

Source : [XADAGO 50 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/xadago-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61882445 ; date d'AMM : 2015-02-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-safinamide-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 110 interactions ont été identifiées. Parmi celles listées :
  - **Majeure** : bupropion.
  - **Modérée** : isométheptène, diéthylpropione, phentermine, métoclopramide, ainsi que plusieurs antidiabétiques (chlorpropamide, empagliflozine, glimépiride, natéglinide, répaglinide, acétohexamide), diverses insulines (asparte, dégludec, détémir, glargine, glulisine, humaine isophane, humaine régulière, humaine inhalée à action rapide) et la rosuvastatine.

Les mises en garde et contre-indications de la notice n'étant pas disponibles, veuillez consulter la notice pour ces informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique ni publication, avec un lien mécanistique spéculatif. De plus, les données de sécurité de la notice sont manquantes.

<!-- review:begin fr-lic-20261106-safinamide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « De plus, le médicament n'a plus d'AMM en vigueur en France et les données de sécurité de la notice sont manquantes. » Supprimé : l'affirmation contredisait les données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-safinamide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications), préalable indispensable à toute évaluation de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (par ex. via DrugBank)
- Réaliser une revue de la littérature préclinique sur safinamide dans l'encéphalite de Rasmussen
- Clarifier la situation réglementaire et la faisabilité d'une voie d'accès au médicament
- Si une piste est poursuivie, envisager en priorité la neurodégénérescence associée à PLA2G6 pour un usage symptomatique, la plus plausible biologiquement

<!-- review:begin fr-lic-20261106-safinamide-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire (AMM annulées) et la faisabilité d'une voie d'accès au médicament » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-safinamide-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « le médicament n'a plus d'AMM en vigueur en France et » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de XADAGO 50 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [XADAGO 50 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/xadago-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

