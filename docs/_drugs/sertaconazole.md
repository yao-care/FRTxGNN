---
layout: default
title: Sertaconazole
parent: Prédiction du modèle uniquement (L5)
nav_order: 701
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "sertaconazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
description: "Sertaconazole : nouvelle indication prédite, Ectothrix infectious disease (niveau de preuve L5). En France, AMM dans la BDPM : 4 (valides : 4)"
---

# Sertaconazole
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

## Sertaconazole: Ectothrix infectious disease
{: .text-alpha }

## Résumé en Une Phrase

Le sertaconazole est un antifongique imidazolé, initialement utilisé pour le traitement de la teigne du pied (tinea pedis).
avec **0 essai clinique enregistré** et **20 publications** recensées actuellement, dont plusieurs études comparatives (sertaconazole contre terbinafine, clotrimazole, éberconazole, etc.).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Ectothrix infectious disease |
| Score de Prédiction TxGNN | 0.9959 |
| Niveau de Preuve | L5 (attribution prudente : phase et conception des études non confirmées) |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Proceed with Guardrails |

Remarque : la première indication prédite par rang TxGNN est la dermatophytose de l'aine et de la région périanale (niveau L4, Hold, aucune littérature spécifique). La teigne du corps a été retenue ici comme indication principale car elle est la mieux documentée.

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Sertaconazole (traduction non officielle) : « Le nitrate de sertaconazole est un antifongique azolé. […] Le sertaconazole, un agent antifongique azolé, inhibe l'enzyme 14 alpha-lanostérol déméthylase fongique dépendante du cytochrome P-450. Cette enzyme a pour fonction de convertir le lanostérol en ergostérol. L'ergostérol est un composant clé des membranes cellulaires fongiques et l'absence de ce composant entraîne une lésion de la cellule fongique par fuite hors de la cellule de constituants clés du cytoplasme. » Texte original en anglais : "Sertaconazole nitrate is an azole antifungal. […] Sertaconazole, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. Ergosterol is a key component of fungal cell membranes and lack of this component leads to fungal cell injury by leakage of key constituents in the cytoplasm from the cell." ([DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96), version du 2026-04-07 ; consulté le 2026-11-19). Sur la base des informations connues dans la littérature, le sertaconazole est un antifongique imidazolé qui inhibe la synthèse de l'ergostérol (via la lanostérol 14-alpha-déméthylase). Son noyau benzothiophène pourrait en outre exercer une action directe sur la membrane fongique, augmentant sa perméabilité et entraînant la mort cellulaire à concentration élevée.

La teigne du pied et la teigne du corps sont toutes deux des dermatophytoses superficielles causées par les mêmes genres de champignons (*Trichophyton*, *Epidermophyton*, *Microsporum*). Des données in vitro montrent une activité fongicide et fongistatique du sertaconazole contre *T. rubrum*, *T. mentagrophytes* et *E. floccosum*. Une revue publiée dans *Drugs* (2009) indique que, dans l'Union européenne, le sertaconazole est indiqué dans les dermatophytoses, y compris la teigne du corps, la teigne de l'aine (tinea cruris) et la teigne du pied.

L'extension vers la teigne du corps est donc très proche de l'indication d'origine, ce qui rend le risque faible. Le score TxGNN élevé reflète cette similarité.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Les publications les plus pertinentes pour la teigne du corps (priorité aux études comparatives, puis aux revues) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [35068526](https://pubmed.ncbi.nlm.nih.gov/35068526/) | 2021 | ECR comparatif | Indian J Dermatol | Efficacité et sécurité de l'éberconazole contre le sertaconazole dans les teignes localisées |
| [28066103](https://pubmed.ncbi.nlm.nih.gov/28066103/) | 2016 | Étude randomisée en aveugle observateur | Indian J Pharmacol | Sertaconazole contre terbinafine topique dans les dermatophytoses localisées (teigne du corps ou de l'aine) |
| [30409926](https://pubmed.ncbi.nlm.nih.gov/30409926/) | 2019 | ECR en double aveugle | Indian J Dermatol Venereol Leprol | Amorolfine 0,25 % contre sertaconazole 2 % dans les dermatophytoses limitées |
| [24249897](https://pubmed.ncbi.nlm.nih.gov/24249897/) | 2013 | Étude randomisée ouverte | Indian J Dermatol | Sertaconazole 2 % contre butenafine 1 % : efficacité, sécurité et coût dans les teignes cutanées |
| [34760651](https://pubmed.ncbi.nlm.nih.gov/34760651/) | 2021 | Étude randomisée ouverte | Perspect Clin Res | Sertaconazole contre luliconazole en crème dans les dermatophytoses |
| [23372210](https://pubmed.ncbi.nlm.nih.gov/23372210/) | 2013 | Étude pilote comparative | Indian J Dermatol | Sertaconazole, terbinafine et luliconazole en crème dans les dermatophytoses |
| [25386455](https://pubmed.ncbi.nlm.nih.gov/25386455/) | 2014 | Étude observationnelle comparative | J Clin Diagn Res | Sertaconazole contre clotrimazole topiques dans la teigne du corps |
| [19275277](https://pubmed.ncbi.nlm.nih.gov/19275277/) | 2009 | Revue | Drugs | Utilisation du sertaconazole dans les mycoses superficielles en dermatologie et gynécologie ; indications européennes incluant la teigne du corps |

Ces études sont pour la plupart de petite taille, ouvertes ou régionales ; leur phase et leur conception ne peuvent être confirmées à partir des seuls titres.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63090616 | CANDAZOL 300 mg, ovule | Ovule | BESINS HEALTHCARE FRANCE | Active |
| 66726382 | MONAZOL, ovule | Ovule | FERRER INTERNACIONAL (ESPAGNE) | Active |
| 66910838 | MONAZOL 2 %, crème | Crème | FERRER INTERNACIONAL (ESPAGNE) | Active |
| 65436593 | SERTACONAZOLE SUBSTIPHARM 300 mg, ovule | Ovule | SUBSTIPHARM | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Aucun produit n'est actuellement autorisé en France.

<!-- review:begin fr-lic-20261106-sertaconazole-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les quatre AMM sont annulées ; aucun produit n'est actuellement autorisé en France. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sertaconazole-1 -->

<!-- review:begin fr-lsmpc-20261225-sertaconazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CANDAZOL 300 mg, ovule (code CIS 63090616), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement local des infections à Candida de la muqueuse vaginale.
> · En l'absence d'une symptomatologie clinique évocatrice, la seule constatation d'une levure (Candida...) sur la muqueuse vaginale ne peut constituer en soi une indication.

Source : [CANDAZOL 300 mg, ovule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63090616/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63090616 ; date d'AMM : 2019-11-14 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sertaconazole-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- La teigne du corps est une extension étroite de l'indication dermatophytique d'origine, avec plusieurs études comparatives publiées et un mécanisme plausible.
- Ces dernières nécessitent généralement un traitement systémique. La candidose cutanée et les mycoses superficielles (L2) sont en grande partie couvertes par l'indication d'origine et les entités déjà évaluées.

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice de l'ANSM (mises en garde et contre-indications), indispensable avant tout dépistage de sécurité
- Données détaillées sur le mécanisme d'action
- Confirmation de la phase et de la conception des études comparatives, avec lecture des textes complets
- Données d'interactions médicamenteuses (aucune trouvée à ce jour)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les quatre MM sont annulées ; a » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CANDAZOL 300 mg, ovule est citée | Section sourcée ajoutée | [CANDAZOL 300 mg, ovule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63090616/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

