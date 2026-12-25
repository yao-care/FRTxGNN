---
layout: default
title: Isoflurane
parent: Prédiction du modèle uniquement (L5)
nav_order: 414
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Isoflurane : nouvelle indication prédite, Angor de Prinzmetal (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "ISOFLURANE"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "manic bipolar affective disorder", "trichotillomania", "dysthymic disorder", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder"]
---

# Isoflurane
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

## Isoflurane : De l'anesthésie générale à l'angor de Prinzmetal
{: .text-alpha }

## Résumé en Une Phrase

L'isoflurane est un anesthésique général volatil administré par inhalation. Les données d'indication originale ne figurent pas dans les autorisations françaises compilées.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**angor de Prinzmetal**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Angor de Prinzmetal |
| Score de Prédiction TxGNN | 0,9967 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Isoflurane est (traduction non officielle) : « Modulateur positif du récepteur de la glycine (alpha-1/bêta) ; récepteur GABA-A ; modulateur allostérique positif de canal anionique ; ouvreur du membre 10 de la sous-famille K des canaux potassiques ; ouvreur du membre 18 de la sous-famille K des canaux potassiques ». Texte original en anglais : "Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener" ([ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations générales, l'isoflurane fait partie des anesthésiques volatils halogénés, utilisés pour l'induction et l'entretien de l'anesthésie générale.

Les anesthésiques volatils ont des effets vasodilatateurs et interagissent avec les canaux calciques, ce qui pourrait théoriquement avoir un lien avec le vasospasme coronarien à l'origine de l'angor de Prinzmetal. Cette hypothèse reste toutefois **spéculative** et n'est étayée par aucune donnée compilée pour ce rapport.

Il faut aussi noter que l'isoflurane a été discuté dans le contexte du « vol coronarien » (redistribution du flux sanguin au détriment de zones ischémiques), ce qui constitue une préoccupation de sécurité plutôt qu'un argument thérapeutique. De plus, une administration par inhalation d'anesthésique général se prête mal à une maladie chronique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour l'angor de Prinzmetal.

*À titre indicatif, pour d'autres indications prédites (non retenues comme indication principale) :*
- **Migraine** (score TxGNN 0,9906, niveau L4, orientation « question de recherche ») : une étude préclinique de 1996 (PMID [8665587](https://pubmed.ncbi.nlm.nih.gov/8665587/)) rapporte que les anesthésiques inhalés inhibent la dépression corticale envahissante, corrélat de l'aura migraineuse. Deux publications de 2015 ([26323741](https://pubmed.ncbi.nlm.nih.gov/26323741/), [26363696](https://pubmed.ncbi.nlm.nih.gov/26363696/), doublon en langue non anglaise) décrivent un cas d'état de mal migraineux traité par anesthésie générale. Les preuves restent précliniques et au niveau de cas isolés.
- **Trouble bipolaire maniaque** (score 0,9957, niveau L4, Hold) : une étude ouverte de 1993 (PMID [8462536](https://pubmed.ncbi.nlm.nih.gov/8462536/)) a comparé l'anesthésie à l'isoflurane en burst-suppression à l'électroconvulsivothérapie chez 12 patients atteints de dépression sévère. Les preuves sont trop limitées et anciennes.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61070419 | ISOFLURANE BELAMONT, liquide pour inhalation par vapeur | Liquide pour inhalation par vapeur | PIRAMAL CRITICAL CARE (PAYS-BAS) | Active |
| 63498500 | AERRANE, liquide pour inhalation par vapeur | Liquide pour inhalation par vapeur | BAXTER | Active |
| 65849318 | CEDACONDA 100 % V/V, liquide pour inhalation par vapeur | Liquide pour inhalation par vapeur | SEDANA MEDICAL (SUEDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-isoflurane-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ISOFLURANE BELAMONT, liquide pour inhalation par vapeur (code CIS 61070419), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Anesthésie générale par inhalation, utilisable en induction et entretien.

Source : [ISOFLURANE BELAMONT, liquide pour inhalation par vapeur — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61070419/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61070419 ; date d'AMM : 1992-03-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-isoflurane-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie, et non texte de notice) : maladie du foie, maladie de la vésicule biliaire, troubles hypotensifs, hyperthermie maligne de l'anesthésie, hyperthermie maligne d'effort, dystrophie musculaire de Duchenne, dystrophie musculaire de Becker et dystrophies musculaires en général.
- **Interactions médicamenteuses** : 38 interactions recensées. La plus importante est de niveau **majeur** avec l'**épinéphrine**. Deux interactions de niveau **modéré** concernent la **morphine** et l'**opium**. Les autres (atropine, hydrocortisone, mannitol, pantoprazole, oméprazole, vancomycine, etc.) sont de niveau non déterminé.
- **Point d'attention propre à l'indication prédite** : le risque de vol coronarien est préoccupant chez des patients présentant une maladie coronarienne.

Les mises en garde et contre-indications de la notice n'ont pas pu être obtenues : veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication. Le profil de sécurité soulève des signaux défavorables (vol coronarien, hypotension, interaction majeure avec l'épinéphrine), et l'usage d'un anesthésique général inhalé est peu réaliste pour un angor chronique.

<!-- review:begin fr-lic-20261106-isoflurane-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le profil de sécurité soulève des signaux défavorables (vol coronarien, hypotension, interaction majeure avec l'épinéphrine), et l'usage d'un anesthésique général inhalé est peu réaliste pour un angor chronique. Les AMM françaises sont toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-isoflurane-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice officielle (mises en garde et contre-indications) via le site de l'ANSM, qui constitue actuellement un point bloquant pour le criblage de sécurité
- Données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Études précliniques et mécanistiques sur le vasospasme coronarien
- Évaluation de la faisabilité de la voie d'administration et de la population cible
- Si une piste doit être poursuivie, la migraine réfractaire (niveau L4) constitue une question de recherche plus étayée que l'angor de Prinzmetal

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les AMM françaises sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ISOFLURANE BELAMONT, liquide pour inhalation par vapeur est citée | Section sourcée ajoutée | [ISOFLURANE BELAMONT, liquide pour inhalation par vapeur — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61070419/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

