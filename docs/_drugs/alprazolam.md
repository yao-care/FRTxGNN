---
layout: default
title: Alprazolam
parent: Preuves modérées (L3-L4)
nav_order: 46
evidence_level: L4
indication_count: 2
last_modified_at: 2026-12-25
description: "Alprazolam : nouvelle indication prédite, Insomnie (niveau de preuve L4). Indication d'origine : Trouble anxieux, anxiété…"
monitor_inn: "ALPRAZOLAM"
predicted_indications: ["insomnia (disease)", "benign paroxysmal torticollis of infancy"]
---

<!-- review:begin fr-lic-20261201s-alprazolam-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « , et le médicament est commercialisé en France avec 20 AMM valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-alprazolam-2 -->

# Alprazolam
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **2** 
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

## Alprazolam : De l'anxiété à l'insomnie
{: .text-alpha }

## Résumé en Une Phrase

Alprazolam est une benzodiazépine, initialement utilisée pour le traitement des troubles anxieux et du trouble anxieux et dépressif mixte.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**insomnie**, mais **aucun essai clinique** n'est enregistré et la littérature disponible (**17 publications**) est essentiellement indirecte.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Trouble anxieux, anxiété, trouble anxieux et dépressif mixte (texte d'indication des AMM non renseigné) |
| Nouvelle Indication Prédite | Insomnie |
| Score de Prédiction TxGNN | 0,9981 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Alprazolam (traduction non officielle) : « L'alprazolam est une 1,4 benzodiazépine. L'alprazolam exerce son effet dans le traitement du trouble panique en se liant au site des benzodiazépines des récepteurs de l'acide gamma‑aminobutyrique de type A (GABA A ) dans le cerveau et renforce l'inhibition synaptique médiée par le GABA. » Texte original en anglais : "Alprazolam is a 1,4 benzodiazepine. Alprazolam exerts its effect for the treatment of panic disorder through binding to the benzodiazepine site of gamma‑aminobutyric acid-A (GABA A ) receptors in the brain and enhances GABA-mediated synaptic inhibition." ([DailyMed: Alprazolam Xr (alprazolam) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1338d1c9-7c75-42ed-95f3-9eb1b6fc51d3), version du 2025-02-11 ; consulté le 2026-11-19). Sur la base des informations connues, l'alprazolam fait partie de la classe des benzodiazépines. Ces molécules renforcent la signalisation du récepteur GABA-A, ce qui produit des effets sédatifs et anxiolytiques. Son efficacité dans les troubles anxieux est établie.

Sur le plan mécanistique, un effet sédatif pourrait raccourcir le délai d'endormissement. Cela explique en partie le score élevé du modèle. L'anxiété et l'insomnie sont d'ailleurs fréquemment associées en pratique clinique.

Ce lien repose toutefois uniquement sur la pharmacologie générale de la classe. Le score TxGNN est une prédiction computationnelle, sans essai clinique pour la confirmer. Les risques bien documentés des benzodiazépines (dépendance, tolérance, chutes, troubles cognitifs, notamment chez les personnes âgées) pèsent contre cette indication.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune publication ne teste directement l'alprazolam contre l'insomnie dans un essai contrôlé. Les références les plus pertinentes sont listées ci-dessous.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39183410](https://pubmed.ncbi.nlm.nih.gov/39183410/) | 2024 | Étude clinique rétrospective | Medicine | Moxibustion et acupuncture auriculaire associées à l'alprazolam chez des patients coronariens insomniaques ; l'effet de l'alprazolam n'est pas isolé |
| [36692463](https://pubmed.ncbi.nlm.nih.gov/36692463/) | 2023 | Méta-analyse / observationnelle | Acta Pharm | Tranquillisants chez les personnes âgées atteintes de maladies chroniques : dose, résultats et effets indésirables |
| [23330992](https://pubmed.ncbi.nlm.nih.gov/23330992/) | 2013 | Revue | Expert Opin Drug Metab Toxicol | Pharmacocinétique des anxiolytiques |
| [7484706](https://pubmed.ncbi.nlm.nih.gov/7484706/) | 1995 | Revue | Am Fam Physician | Revue sur le trouble panique (indirecte) |
| [37984023](https://pubmed.ncbi.nlm.nih.gov/37984023/) | 2024 | Modèle prédictif / économique | Value Health Reg Issues | Usage des benzodiazépines en Croatie ; pertes de mémoire, dépendance, chutes et risque d'accident associés à l'usage prolongé |
| [35493764](https://pubmed.ncbi.nlm.nih.gov/35493764/) | 2022 | Cohorte | JHEP Reports | Déprescription du zolpidem chez les patients cirrhotiques : moins de chutes et de fractures (ne concerne pas l'alprazolam) |
| [37801512](https://pubmed.ncbi.nlm.nih.gov/37801512/) | 2023 | Préclinique (souris) | Aging | Dysfonction mitochondriale et altération de la consolidation de la mémoire après administrations répétées d'alprazolam |
| [15341891](https://pubmed.ncbi.nlm.nih.gov/15341891/) | 2004 | Étude de prescriptions | Sleep Med | Profils de prescription des « hypnotiques » dans une population de soins gérés |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61736700 | ALPRAZOLAM BIOGARAN 0,25 mg, comprimé sécable | Comprimé sécable | BIOGARAN | Active |
| 63143645 | ALPRAZOLAM ZENTIVA 0,25 mg, comprimé sécable | Comprimé sécable | ZENTIVA FRANCE | Active |
| 66925605 | ALPRAZOLAM ARROW LAB 0,50 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 64275767 | ALPRAZOLAM ARROW 0,50 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 61200859 | ALPRAZOLAM VIATRIS 0,50 mg, comprimé sécable | Comprimé sécable | VIATRIS SANTE | Active |
| 67446077 | ALPRAZOLAM VIATRIS 0,25 mg, comprimé sécable | Comprimé sécable | VIATRIS SANTE | Active |
| 60994320 | ALPRAZOLAM EVOLUGEN PHARMA 0,25 mg, comprimé | Comprimé | EVOLUPHARM | Active |
| 65868763 | ALPRAZOLAM CRISTERS 0,50 mg, comprimé sécable | Comprimé sécable | CRISTERS | Active |
| 63372551 | ALPRAZOLAM ARROW LAB 0,25 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 66184743 | ALPRAZOLAM SANDOZ 0,25 mg, comprimé sécable | Comprimé sécable | SANDOZ | Active |
| 63113171 | ALPRAZOLAM TEVA 0,25 mg, comprimé sécable | Comprimé sécable | TEVA SANTE | Active |
| 68318486 | ALPRAZOLAM HCS 0,5 mg, comprimé | Comprimé | HCS (BELGIQUE) | Active |
| 68461089 | ALPRAZOLAM EG 0,25 mg, comprimé sécable | Comprimé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 60647049 | XANAX 0,50 mg, comprimé sécable | Comprimé sécable | VIATRIS UP | Active |
| 65589692 | ALPRAZOLAM BIOGARAN 0,50 mg, comprimé sécable | Comprimé sécable | BIOGARAN | Active |
| 69666086 | ALPRAZOLAM ZYDUS FRANCE 0,5 mg, comprimé | Comprimé | ZYDUS FRANCE | Active |
| 65317895 | ALPRAZOLAM ARROW 0,25 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 69847791 | XANAX 0,25 mg, comprimé sécable | Comprimé sécable | VIATRIS UP | Active |
| 68425029 | ALPRAZOLAM TEVA 0,50 mg, comprimé sécable | Comprimé sécable | TEVA SANTE | Active |
| 67904496 | ALPRAZOLAM ZENTIVA 0,50 mg, comprimé sécable | Comprimé sécable | ZENTIVA FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

Le statut à jour des AMM recensées figure dans l'Aperçu rapide et dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261201s-alprazolam-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Au total, 20 AMM valides sont recensées. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-alprazolam-1 -->

---

<!-- review:begin fr-lsmpc-20261225-alprazolam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de XANAX 0,50 mg, comprimé sécable (code CIS 60647049), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> XANAX est indiqué dans le traitement symptomatique de courte durée des manifestations anxieuses chez l’adulte.
> XANAX est indiqué uniquement si les symptômes sont sévères, handicapants ou exposant l’individu à une détresse extrême.

Source : [XANAX 0,50 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60647049/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60647049 ; date d'AMM : 1982-06-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-alprazolam-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : trouble anxieux, trouble névrotique, trouble dysthymique, maladie rénale, maladie hépatique, maladie de la vésicule biliaire, glaucome à angle ouvert, glaucome à angle fermé, obésité, syndrome d'apnée du sommeil (dont l'apnée obstructive), syndrome d'hypoventilation centrale congénitale, troubles liés à l'usage de substances et dépendance.
- **Interactions Médicamenteuses** (100 interactions recensées ; principales) :
  - **Majeures** : morphine, morphine liposomale (risque de dépression respiratoire et de sédation profonde).
  - **Modérées** : aprépitant, bupropion, cimétidine, clarithromycine, clotrimazole, dronabinol, eliglustat, phénylbutyrate de glycérol, métoclopramide, miconazole.
  - **Mineures** : antiacides (hydroxyde d'aluminium, carbonate de calcium, magaldrate, composés de magnésium), bétaméthasone, dexaméthasone.
- **Autres signaux issus de la littérature** : risques de dépendance, de syndrome de sevrage, de chutes et d'altération cognitive, en particulier chez les personnes âgées.

Les mises en garde et contre-indications de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle et sur la pharmacologie de classe : aucun essai clinique n'est enregistré et la littérature est indirecte. Les risques connus des benzodiazépines pèsent contre cette indication.

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données sur le mécanisme d'action (DrugBank).
- Les mises en garde et contre-indications de la notice ANSM, nécessaires au dépistage de sécurité.
- Des essais contrôlés randomisés évaluant l'alprazolam dans l'insomnie, comparés aux traitements de référence.
- Une évaluation du rapport bénéfice/risque (dépendance, sevrage, chutes, cognition) et de la situation réglementaire des produits (la plupart des AMM sont actives ; certaines sont abrogées ou archivées).

<!-- review:begin fr-lic-20261115-alprazolam-1 -->

> **Correction de vérification (2026-11-15)**: Texte initial : « de la situation réglementaire des produits (AMM annulées). » D’après la BDPM complète (CIS_bdpm et CIS_COMPO_bdpm, 2026-11-15), les spécialités contenant ALPRAZOLAM comptent 29 AMM, dont 28 actives et 1 abrogées ou archivées. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt).

<!-- review:end fr-lic-20261115-alprazolam-1 -->

**Note sur les autres indications prédites :**
- **Torticolis paroxystique bénin du nourrisson** (score 0,9961, niveau L5) : aucune donnée clinique, et l'usage des benzodiazépines chez le nourrisson soulève des préoccupations de sécurité majeures (dépression respiratoire, effets sur le neurodéveloppement). Hold.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-15 | « de la situation réglementaire des produits (AMM an » → « de la situation réglementaire des produits (la plu » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Alprazolam Xr (alprazolam) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1338d1c9-7c75-42ed-95f3-9eb1b6fc51d3) |
| 2026-12-01 | « 20 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « commercialisé, 20 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de XANAX 0,50 mg, comprimé sécable est citée | Section sourcée ajoutée | [XANAX 0,50 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60647049/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

