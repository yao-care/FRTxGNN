---
layout: default
title: Sevoflurane
parent: Prédiction du modèle uniquement (L5)
nav_order: 702
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Sevoflurane : nouvelle indication prédite, Angor de Prinzmetal (niveau de preuve L5). Indication d'origine : Non renseignée dans l'AMM (anesthésie générale par inhalation d'après…"
monitor_inn: "sevoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "migraine disorder", "inclusion body myositis"]
---

# Sevoflurane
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

## Sévoflurane : De l'anesthésie générale à l'angor de Prinzmetal
{: .text-alpha }

## Résumé en Une Phrase

Le sévoflurane est un anesthésique halogéné administré par inhalation. Il est utilisé en anesthésie générale, mais aucun texte d'indication n'est renseigné dans l'AMM française recensée.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**angor de Prinzmetal**, mais **aucun essai clinique** ni **aucune publication** ne soutient cette direction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans l'AMM (anesthésie générale par inhalation d'après la nature du produit) |
| Nouvelle Indication Prédite | Angor de Prinzmetal |
| Score de Prédiction TxGNN | 0,9978 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Sevoflurane est (traduction non officielle) : « Modulateur positif du récepteur de la glycine (alpha-1/bêta) ; récepteur GABA-A ; modulateur allostérique positif de canal anionique ; ouvreur du membre 10 de la sous-famille K des canaux potassiques ; ouvreur du membre 18 de la sous-famille K des canaux potassiques ». Texte original en anglais : "Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener" ([ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le sévoflurane est un anesthésique volatil, dont l'effet repose notamment sur la modulation de canaux ioniques, en particulier les récepteurs GABA-A.

Le sévoflurane exerce un effet vasodilatateur sur le muscle lisse vasculaire, ce qui pourrait, en théorie, être lié au vasospasme coronarien à l'origine de l'angor de Prinzmetal. Ce lien reste toutefois **spéculatif** : aucune donnée fournie ne l'établit, et le score élevé du modèle ne constitue pas une preuve.

Par ailleurs, un anesthésique volatil est peu adapté à la prise en charge chronique d'une maladie telle que l'angor de Prinzmetal.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement pour l'angor de Prinzmetal.

À titre d'information, pour d'autres indications prédites, seuls des articles indirects (gestion anesthésique, études périopératoires) ont été identifiés. Ils ne démontrent aucun bénéfice thérapeutique : fibromyalgie (1 cas clinique), tendinite (9 publications d'anesthésie périopératoire), migraine (1 série rétrospective d'IRM pédiatrique) et myosite à inclusions (1 cas clinique).

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67329056 | SEVOFLURANE BAXTER 1 ml/ml, liquide pour inhalation par vapeur | Liquide pour inhalation par vapeur | BAXTER | Active |
| 60654271 | SOJOURN 100%, liquide pour inhalation par vapeur | Liquide pour inhalation par vapeur | PIRAMAL CRITICAL CARE (PAYS-BAS) | Active |
| 66282739 | SEVORANE, liquide pour inhalation par vapeur | Liquide pour inhalation par vapeur | ABBVIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-sevoflurane-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SOJOURN 100%, liquide pour inhalation par vapeur (code CIS 60654271), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Induction et entretien d’une anesthésie générale chez l’adulte et l’enfant de tout âge, y compris le nouveau-né à terme (voir rubrique 4.2 pour les détails relatifs à l’âge).

Source : [SOJOURN 100%, liquide pour inhalation par vapeur — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60654271/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60654271 ; date d'AMM : 2019-11-12 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sevoflurane-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie de PrimeKG, et non texte de notice) : épilepsie, maladie rénale, pyo-uretère, maladie hépatique, maladie de la vésicule biliaire, troubles hypotensifs, hyperthermie maligne de l'anesthésie, hyperthermie maligne d'effort, pseudotumeur cérébrale, hypertension intracrânienne, dystrophie musculaire de Duchenne, dystrophie musculaire (dont Becker) et protéinurie.
- **Interactions médicamenteuses** : 146 interactions recensées. Parmi celles analysées, les interactions de niveau **majeur** concernent :
  - l'épinéphrine
  - le dolasétron
  - le cisapride

  Des interactions de niveau modéré figurent également (famotidine, morphine, clarithromycine, lévofloxacine, ondansétron, palonosétron, exénatide, laxatifs, etc.) ainsi qu'une interaction mineure (métronidazole).

Les mises en garde et contre-indications issues de la notice ANSM n'ont pas pu être récupérées. Veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle, sans essai clinique ni publication directe, et sans mécanisme établi.
- Un anesthésique volatil est impraticable pour un traitement chronique, et plusieurs contre-indications issues du graphe (dont l'hypotension) sont préoccupantes dans un contexte cardiovasculaire.

<!-- review:begin fr-lic-20261106-sevoflurane-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le score du modèle, sans essai clinique ni publication directe, et sans mécanisme établi ; l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sevoflurane-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), élément bloquant pour le criblage de sécurité
- Obtenir les données sur le mécanisme d'action (via DrugBank)
- Études précliniques ou de mécanisme sur le vasospasme coronarien
- Évaluer la compatibilité de la voie d'administration avec l'indication visée
- Clarifier le statut réglementaire et l'indication d'origine

<!-- review:begin fr-lic-20261106-sevoflurane-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire (AMM annulée) et l'indication d'origine » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sevoflurane-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SOJOURN 100%, liquide pour inhalation par vapeur est citée | Section sourcée ajoutée | [SOJOURN 100%, liquide pour inhalation par vapeur — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60654271/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

