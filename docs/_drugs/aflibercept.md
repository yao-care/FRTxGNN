---
layout: default
title: Aflibercept
parent: Prédiction du modèle uniquement (L5)
nav_order: 29
evidence_level: L5
indication_count: 1
monitor_inn: "AFLIBERCEPT"
predicted_indications: ["esotropia"]
last_modified_at: 2026-12-25
description: "Aflibercept : nouvelle indication prédite, Ésotropie (esotropia) (niveau de preuve L5). En France, AMM dans la BDPM : 19 (valides : 19)"
---

# Aflibercept
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Aflibercept : antagoniste du VEGF (piège à VEGF-A/VEGF-B/PlGF) → Ésotropie (esotropia)
{: .text-alpha }

## Résumé en Une Phrase

L'aflibercept est une protéine « piège » qui capte les facteurs de croissance VEGF-A, VEGF-B et PlGF ; il est utilisé en oncologie et en ophtalmologie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**Ésotropie (esotropia)**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Ésotropie (esotropia) |
| Score de Prédiction TxGNN | 0.9938 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 19 sur 19) |
| Nombre d'AMM | 19 (valides : 19) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Aflibercept (traduction non officielle) : « Le facteur de croissance de l'endothélium vasculaire A (VEGF-A) et le facteur de croissance placentaire (PlGF) sont des membres de la famille VEGF des facteurs angiogéniques, qui peuvent agir comme facteurs mitogènes, chimiotactiques et de perméabilité vasculaire pour les cellules endothéliales. Le VEGF agit par l'intermédiaire de deux récepteurs à activité tyrosine kinase, VEGFR-1 et VEGFR-2, présents à la surface des cellules endothéliales. […] Les produits à base d'aflibercept agissent comme un récepteur leurre soluble qui lie le VEGF-A et le PlGF, et peuvent ainsi inhiber la liaison et l'activation de ces récepteurs apparentés du VEGF. » Texte original en anglais : "Vascular endothelial growth factor-A (VEGF-A) and placental growth factor (PlGF) are members of the VEGF family of angiogenic factors that can act as mitogenic, chemotactic, and vascular permeability factors for endothelial cells. VEGF acts via two receptor tyrosine kinases, VEGFR-1 and VEGFR-2, present on the surface of endothelial cells. […] Aflibercept products act as a soluble decoy receptor that binds VEGF - A and PlGF, and thereby can inhibit the binding and activation of these cognate VEGF receptors." ([DailyMed: Pavblu (aflibercept-ayyh) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c61062f3-80ec-4a20-8c28-46e468592a06), version du 2026-10-29 ; consulté le 2026-11-19). D'après les connaissances générales, l'aflibercept se fixe sur VEGF-A, VEGF-B et PlGF et bloque leur action sur les vaisseaux sanguins.

Le lien avec l'ésotropie reste très incertain. L'ésotropie est un trouble de l'alignement oculaire, lié aux muscles oculomoteurs, au contrôle nerveux ou à des facteurs réfractifs et accommodatifs. Aucune voie mécanistique directe entre l'inhibition du VEGF et ce trouble n'est documentée dans les données disponibles.

Une explication indirecte possible : les anti-VEGF sont utilisés dans des maladies rétiniennes, comme la rétinopathie du prématuré, où le strabisme est une séquelle fréquente. Le score élevé pourrait donc refléter une simple co-occurrence entre maladies, et non un effet thérapeutique réel. Il s'agit d'une hypothèse uniquement. De plus, des injections intravitréennes d'anti-VEGF ont été associées à la survenue de strabisme chez certains enfants, ce qui va plutôt à l'encontre d'un rôle thérapeutique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

L'aflibercept est commercialisé en France. Les AMM recensées (tableau ci-dessous) sont toutes des solutions injectables ou à diluer pour perfusion (notamment Zaltrap, Eylea, Pavblu, Afqlir). Le texte d'indication approuvée n'est pas renseigné dans ces enregistrements.

<!-- review:begin fr-lic-20261124-aflibercept-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les données compilées recensent 8 autorisations, toutes pour des solutions injectables ou à diluer pour perfusion (Zaltrap, Eylea, Pavblu, Afqlir). » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-aflibercept-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60089217 | ZALTRAP 25 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | SANOFI WINTHROP INDUSTRIE | Active |
| 67140625 | EYLEA 114,3 mg/mL, solution injectable en seringue préremplie | Solution injectable | BAYER AG (ALLEMAGNE) | Active |
| 69166985 | EYLEA 114,3 mg/mL, solution injectable | Solution injectable | BAYER AG (ALLEMAGNE) | Active |
| 61858889 | PAVBLU 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | AMGEN TECHNOLOGY (IRELAND) | Active |
| 69613703 | EYLEA 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | BAYER AG (ALLEMAGNE) | Active |
| 68795701 | EYLEA 40 mg/mL, solution injectable en flacon | Solution injectable | BAYER AG (ALLEMAGNE) | Active |
| 64621151 | PAVBLU 40 mg/mL, solution injectable en flacon | Solution injectable | AMGEN TECHNOLOGY (IRELAND) | Active |
| 63409366 | AFQLIR 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | SANDOZ (AUTRICHE) | Active |
| 60174895 | OPUVIZ 40 mg/mL, solution injectable en flacon | Solution injectable | SAMSUNG BIOEPIS NL (PAYS-BAS) | Active |
| 62494424 | AHZANTIVE 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | FORMYCON (ALLEMAGNE) | Active |
| 62969013 | BAIAMA 40 mg/ml, solution injectable en seringue préremplie | Solution injectable | FORMYCON (ALLEMAGNE) | Active |
| 64127028 | EYDENZELT 40 mg/mL, solution injectable en flacon | Solution injectable | CELLTRION HEALTHCARE HUNGARY (HONGRIE) | Active |
| 65262071 | AFIVEG 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | STADA ARZNEIMITTEL AG | Active |
| 65318552 | MYNZEPLI 40 mg/ml, solution injectable en flacon | Solution injectable | ADVANZ PHARMA LIMITED | Active |
| 65865920 | YESAFILI 40 mg/ml, solution injectable en seringue préremplie | Solution injectable | BIOSIMILAR COLLABORATIONS IRELAND (IRLANDE) | Active |
| 66742664 | YESAFILI 40 mg/mL, solution injectable en flacon | Solution injectable | BIOSIMILAR COLLABORATIONS IRELAND (IRLANDE) | Active |
| 67516821 | EYDENZELT 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | CELLTRION HEALTHCARE HUNGARY (HONGRIE) | Active |
| 68262660 | MYNZEPLI 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | ADVANZ PHARMA LIMITED | Active |
| 68819732 | OPUVIZ 40 mg/mL, solution injectable en seringue préremplie | Solution injectable | SAMSUNG BIOEPIS NL (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-aflibercept-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZALTRAP 25 mg/ml, solution à diluer pour perfusion (code CIS 60089217), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ZALTRAP en association avec la chimiothérapie irinotécan/5-fluorouracile/acide folinique(FOLFIRI) est indiqué chez les adultes atteints d’un cancer colorectal métastatique (CCRM) résistant ou ayant progressé après un traitement à base d’oxaliplatine.

Source : [ZALTRAP 25 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zaltrap-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60089217 ; date d'AMM : 2013-02-01 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-aflibercept-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 78 interactions sont recensées. Parmi celles listées, les interactions de niveau majeur concernent notamment la défériprone, le samarium (153Sm) lexidronam, l'adalimumab, le baricitinib, le certolizumab pegol, la cladribine et la clozapine. Des interactions de niveau modéré concernent entre autres le chloramphénicol, la zidovudine, l'azathioprine, l'anakinra, l'alemtuzumab et plusieurs vaccins.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le score du modèle (0.9938), sans essai clinique ni publication, et sans mécanisme plausible démontré. Une possible association avec le strabisme chez l'enfant après injection d'anti-VEGF plaide même contre un effet bénéfique.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action
- Revue de la littérature sur le lien entre anti-VEGF et strabisme/ésotropie, pour distinguer effet thérapeutique et simple co-occurrence
- Mises en garde et contre-indications issues de la notice officielle (ANSM)
- Toute étude, même précoce, portant directement sur l'ésotropie

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Pavblu (aflibercept-ayyh) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c61062f3-80ec-4a20-8c28-46e468592a06) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZALTRAP 25 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [ZALTRAP 25 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zaltrap-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

