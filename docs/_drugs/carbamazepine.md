---
layout: default
title: Carbamazepine
parent: Prédiction du modèle uniquement (L5)
nav_order: 138
evidence_level: L5
indication_count: 3
monitor_inn: "carbamazepine"
predicted_indications: ["trigeminal nerve neoplasm", "beta-ketothiolase deficiency", "Rett syndrome, congenital variant"]
last_modified_at: 2026-12-25
description: "Carbamazepine : nouvelle indication prédite, Néoplasme du nerf trijumeau (trigeminal nerve neoplasm) (niveau de preuve L5). En France, AMM dans la BDPM : 8 (valides : 8)"
---

# Carbamazepine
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

## Carbamazépine : inhibiteur des canaux sodiques voltage-dépendants → Néoplasme du nerf trijumeau (trigeminal nerve neoplasm)
{: .text-alpha }

## Résumé en Une Phrase

La carbamazépine est un médicament antiépileptique, utilisé notamment dans la prise en charge de la névralgie du trijumeau.
Le modèle TxGNN prédit qu'elle pourrait être utile pour le **néoplasme du nerf trijumeau (trigeminal nerve neoplasm)**, mais **aucun essai clinique** et **aucune publication** n'étudient directement cet effet : la littérature retrouvée décrit surtout des névralgies du trijumeau secondaires à des tumeurs, où la carbamazépine ne sert qu'à soulager la douleur.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Néoplasme du nerf trijumeau (trigeminal nerve neoplasm) |
| Score de Prédiction TxGNN | 1,0000 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 8 sur 8) |
| Nombre d'AMM | 8 (valides : 8) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Carbamazepine (traduction non officielle) : « Tegretol a démontré des propriétés anticonvulsivantes chez le rat et la souris présentant des crises induites électriquement et chimiquement. Il semble agir en réduisant les réponses polysynaptiques et en bloquant la potentialisation post-tétanique. […] Le principal métabolite de Tegretol, le carbamazépine-10,11-époxyde, possède une activité anticonvulsivante, comme l'ont démontré plusieurs modèles animaux in vivo de crises convulsives. » Texte original en anglais : "Tegretol has demonstrated anticonvulsant properties in rats and mice with electrically and chemically induced seizures. It appears to act by reducing polysynaptic responses and blocking the post-tetanic potentiation. […] The principal metabolite of Tegretol, carbamazepine-10,11-epoxide, has anticonvulsant activity as demonstrated in several in vivo animal models of seizures." ([DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053), version du 2026-08-20 ; consulté le 2026-11-19). D'après les connaissances générales, la carbamazépine bloque les canaux sodiques voltage-dépendants, ce qui réduit les décharges neuronales anormales. C'est ce mécanisme qui explique son effet sur la douleur neuropathique du trijumeau.

Le score élevé s'explique vraisemblablement par la proximité, dans le réseau de connaissances du modèle, entre la carbamazépine et la névralgie du trijumeau, plutôt que par un effet antitumoral. La littérature retrouvée porte sur des névralgies secondaires à des tumeurs ou des masses (méningiome, kyste dermoïde, lipome, angiome veineux, lymphome) et sur le contrôle symptomatique de la douleur. Aucune de ces publications ne montre que la carbamazépine agit sur la tumeur elle-même.

Dans plusieurs cas rapportés, la douleur n'était d'ailleurs pas soulagée de façon durable par la carbamazépine, et la tumeur n'a été identifiée qu'ensuite par l'imagerie. Le niveau de preuve est donc limité à la prédiction du modèle (L5).

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Les publications ci-dessous ont été retenues parmi celles compilées. Aucune n'évalue directement l'effet de la carbamazépine sur un néoplasme du nerf trijumeau.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [36824641](https://pubmed.ncbi.nlm.nih.gov/36824641/) | 2022 | Revue | Acta Clin Croat | Options de traitement de la névralgie du trijumeau, qui peut être causée par une compression vasculaire ou un processus tumoral |
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Revue | Expert Rev Neurother | Multiples traitements médicaux et chirurgicaux de la névralgie du trijumeau |
| [30741017](https://pubmed.ncbi.nlm.nih.gov/30741017/) | 2023 | Cas clinique | Br J Neurosurg | Lymphome primitif du nerf trijumeau avec douleur faciale ; carbamazépine sans amélioration des symptômes |
| [25433061](https://pubmed.ncbi.nlm.nih.gov/25433061/) | 2014 | Cas clinique | No Shinkei Geka | Névralgie liée à un lipome de l'angle ponto-cérébelleux ; douleur mal contrôlée par la carbamazépine en raison d'effets indésirables |
| [25142539](https://pubmed.ncbi.nlm.nih.gov/25142539/) | 2014 | Cas clinique | Rinsho Shinkeigaku | Lymphome le long du nerf trijumeau ; amélioration initiale sous carbamazépine, puis inefficacité |
| [15235745](https://pubmed.ncbi.nlm.nih.gov/15235745/) | 2004 | Cas clinique | Arq Neuropsiquiatr | Mélanome primitif du cavum de Meckel ; douleur non soulagée par la carbamazépine |
| [33989821](https://pubmed.ncbi.nlm.nih.gov/33989821/) | 2021 | Cas clinique | World Neurosurg | Méningiome pétroclival responsable d'une névralgie du trijumeau, traité chirurgicalement |
| [3181365](https://pubmed.ncbi.nlm.nih.gov/3181365/) | 1988 | Étude expérimentale (rat) | Exp Neurol | La carbamazépine inhibe l'activité spontanée de névromes expérimentaux (effet sur la décharge neuronale, non antitumoral) |

## Informations de Marché en France

La carbamazépine est commercialisée en France sous plusieurs formes (comprimé sécable, comprimé à libération prolongée, suspension buvable). Le texte d'indication n'est pas renseigné dans les données locales pour ces autorisations.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67655493 | TEGRETOL L.P. 400 mg, comprimé pelliculé sécable à libération prolongée | Comprimé pelliculé sécable à libération prolongée | NOVARTIS PHARMA | Active |
| 61547468 | CARBAMAZEPINE VIATRIS L.P. 200 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | VIATRIS SANTE | Active |
| 65608566 | TEGRETOL 20 mg/ml, suspension buvable | Suspension buvable | NOVARTIS PHARMA | Active |
| 66857620 | CARBAMAZEPINE VIATRIS L.P. 400 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | VIATRIS SANTE | Active |
| 65883338 | CARBAMAZEPINE SANDOZ L.P. 400 mg, comprimé pelliculé sécable à libération prolongée | Comprimé pelliculé sécable à libération prolongée | SANDOZ | Active |
| 65476666 | CARBAMAZEPINE SANDOZ L.P. 200 mg, comprimé pelliculé sécable à libération prolongée | Comprimé pelliculé sécable à libération prolongée | SANDOZ | Active |
| 61009918 | TEGRETOL 200 mg, comprimé sécable | Comprimé sécable | NOVARTIS PHARMA | Active |
| 63045724 | TEGRETOL L.P. 200 mg, comprimé pelliculé sécable à libération prolongée | Comprimé pelliculé sécable à libération prolongée | NOVARTIS PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-carbamazepine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TEGRETOL 200 mg, comprimé sécable (code CIS 61009918), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Epilepsies
> Chez l’adulte
> · soit en monothérapie ;
> · soit en association à un autre traitement antiépileptique ;

Source : [TEGRETOL 200 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61009918/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61009918 ; date d'AMM : 1995-03-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-carbamazepine-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 377 interactions sont recensées. Parmi celles listées, deux sont de niveau majeur : la **clarithromycine** et l'**éliglustat**. De nombreuses interactions de niveau modéré figurent aussi, notamment avec la doxycycline, l'hydrocortisone, la dexaméthasone, la bupropione, la morphine, la cimétidine et le métronidazole. La carbamazépine est un inducteur enzymatique puissant (CYP3A4), ce qui explique ce grand nombre d'interactions.
- **Situations à risque signalées dans les données compilées** (relations médicament-maladie, sans texte de notice) : maladies hépatiques et rénales, troubles hématologiques (neutropénie, agranulocytose, thrombocytopénie, pancytopénie, anémie), troubles de la conduction cardiaque (dont bloc auriculo-ventriculaire), glaucome et hypertension oculaire, syndrome de sécrétion inappropriée d'ADH, et épilepsie à absences.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Aucun essai clinique ni aucune publication n'étudie directement l'effet de la carbamazépine sur le néoplasme du nerf trijumeau. Le score élevé du modèle (1,0000) reflète probablement la proximité avec la névralgie du trijumeau, et non une action antitumorale. Le niveau de preuve est L5.

**Pour avancer, les éléments suivants sont nécessaires :**
- Des données précises sur le mécanisme d'action, et une démonstration d'un effet antitumoral éventuel (études précliniques)
- La notice officielle (mises en garde, contre-indications) pour mener le dépistage de sécurité
- Des études cliniques ciblant spécifiquement les tumeurs du nerf trijumeau, en distinguant le contrôle de la douleur d'un éventuel effet sur la tumeur
- Une évaluation des interactions médicamenteuses, notamment avec les traitements oncologiques

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TEGRETOL 200 mg, comprimé sécable est citée | Section sourcée ajoutée | [TEGRETOL 200 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61009918/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

