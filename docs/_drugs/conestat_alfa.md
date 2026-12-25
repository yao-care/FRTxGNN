---
layout: default
title: Conestat Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 197
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "CONESTAT ALFA"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "fetal and neonatal alloimmune thrombocytopenia"]
description: "Conestat Alfa : nouvelle indication prédite, Serpinopathy with toxic serpin polymerization (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Conestat Alfa
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Conestat Alfa: Serpinopathy with toxic serpin polymerization
{: .text-alpha }

## Résumé en Une Phrase

Conestat alfa est un inhibiteur de la C1 estérase humain recombinant, initialement utilisé pour traiter l'angioedème héréditaire.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **déficit en inhibiteur de C1**, avec **4 essais cliniques** et **9 publications** soutenant cette direction.
Il faut toutefois noter que cette prédiction recoupe en pratique l'indication d'origine du médicament : il ne s'agit pas d'un repositionnement au sens strict.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Serpinopathy with toxic serpin polymerization |
| Score de Prédiction TxGNN | 1.0000 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Conestat Alfa est (traduction non officielle) : « Protéine exogène inhibitrice de la protéase plasmatique C1 ». Texte original en anglais : "Plasma protease C1 inhibitor exogenous protein" ([ChEMBL CHEMBL2108350 (conestat alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108350), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, conestat alfa est une forme recombinante de l'inhibiteur de la C1 estérase (C1-INH), produite chez des lapins transgéniques. Son efficacité dans les crises d'angioedème héréditaire a été démontrée par des essais randomisés contrôlés par placebo.

Le déficit en C1-INH est la cause même de l'angioedème héréditaire de type I et II. Conestat alfa remplace la protéine fonctionnelle manquante ou dysfonctionnelle. Il rétablit ainsi le contrôle des voies du complément, de contact et de la kallikréine-kinine, ce qui réduit la production de bradykinine, médiateur principal de l'œdème.

La prédiction est donc cohérente sur le plan mécanistique, mais elle correspond à l'indication d'origine.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00262301](https://clinicaltrials.gov/study/NCT00262301) | Phase 3 | Terminé | 75 | Essai randomisé, en double aveugle, contre placebo : efficacité et sécurité de C1-INH recombinant dans les crises aiguës d'angioedème héréditaire |
| [NCT00225147](https://clinicaltrials.gov/study/NCT00225147) | Phase 2/3 | Terminé | 77 | Étude randomisée, en double aveugle, contre placebo : sécurité, efficacité et pharmacocinétique/pharmacodynamie dans les crises aiguës |
| [NCT02247739](https://clinicaltrials.gov/study/NCT02247739) | Phase 2 | Terminé | 32 | Étude croisée à 3 périodes, contre placebo : prophylaxie des crises d'angioedème héréditaire |
| [NCT04414631](https://clinicaltrials.gov/study/NCT04414631) | Phase 2 | Arrêté | 80 | Prévention des formes sévères de COVID-19 hospitalisés ; indication différente, lien seulement indirect |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [30021471](https://pubmed.ncbi.nlm.nih.gov/30021471/) | 2018 | ECR (classification des données) | Expert Rev Clin Immunol | Conestat alfa en prophylaxie des crises chez l'adulte et l'adolescent ; enregistré en Europe pour les crises aiguës |
| [23420425](https://pubmed.ncbi.nlm.nih.gov/23420425/) | 2013 | Revue systématique | Pneumonol Alergol Pol | Comparaison de l'efficacité de conestat alfa, du C1-INH humain et de l'icatibant dans les crises aiguës |
| [22946752](https://pubmed.ncbi.nlm.nih.gov/22946752/) | 2012 | Revue | BioDrugs | Efficacité démontrée dans deux essais randomisés similaires, en double aveugle, contre placebo |
| [24801469](https://pubmed.ncbi.nlm.nih.gov/24801469/) | 2014 | Cohorte | Allergy Asthma Proc | Traitement à domicile de 65 épisodes chez deux patientes : efficacité et sécurité en conditions réelles |
| [24556385](https://pubmed.ncbi.nlm.nih.gov/24556385/) | 2014 | Cohorte | Eur J Dermatol | Utilisation chez des patients avec crises résistantes ou fréquentes d'angioedème héréditaire ou acquis |
| [39675680](https://pubmed.ncbi.nlm.nih.gov/39675680/) | 2025 | Cohorte | J Allergy Clin Immunol | Réponse clinique et voies transcriptomiques sanguines avant/après traitement des prodromes |
| [29357215](https://pubmed.ncbi.nlm.nih.gov/29357215/) | 2018 | Revue | Skin Therapy Lett | Nouveaux traitements de l'angioedème héréditaire, dont le C1-INH recombinant |
| [23776358](https://pubmed.ncbi.nlm.nih.gov/23776358/) | 2010 | Revue | Appl Clin Genet | Traitement des crises abdominales et faciales, focus sur le C1-INH |
| [19093699](https://pubmed.ncbi.nlm.nih.gov/19093699/) | 2008 | Revue | Drugs | Prise en charge actuelle et émergente de l'angioedème héréditaire aux États-Unis |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61253153 | RUCONEST 2100 U, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | PHARMING GROUP (PAYS-BAS) | Active |
| 60634703 | RUCONEST 2100 U, poudre pour solution injectable | Poudre pour solution injectable | PHARMING GROUP (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-conestat_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RUCONEST 2100 U, poudre pour solution injectable (code CIS 60634703), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Ruconest est indiqué dans le traitement des crises aiguës d’angiœdème chez les adultes, les adolescents et les enfants (âgés de 2 ans et plus) présentant un angiœdème héréditaire (AOH) en raison d’un déficit en inhibiteur de la C1 estérase.

Source : [RUCONEST 2100 U, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ruconest-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60634703 ; date d'AMM : 2010-10-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-conestat_alfa-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 41 interactions sont recensées. Une est de niveau **majeur** (carfilzomib). Les autres listées sont de niveau modéré, notamment :
  - androgènes et apparentés : oxandrolone, oxymétholone, stanozolol, testostérone, danazol, énanthate de prastérone ;
  - œstrogènes et apparentés : éthinylestradiol, estradiol, œstrogènes conjugués, œstrogènes estérifiés, diéthylstilbestrol, drospirénone ;
  - thrombolytiques : altéplase, anistreplase ;
  - agents stimulant l'érythropoïèse : darbépoétine alfa, érythropoïétine.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais randomisés contrôlés par placebo (dont un essai de phase 3 terminé) soutiennent l'efficacité dans l'angioedème héréditaire par déficit en C1-INH.

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications issues de la notice de l'ANSM (donnée bloquante pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action
- Clarification du statut réglementaire actuel et de la disponibilité du produit en France
- Texte des indications approuvées pour les AMM concernées
- Examen des interactions de niveau majeur et modéré avant toute utilisation

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL2108350 (conestat alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108350) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RUCONEST 2100 U, poudre pour solution injectable est citée | Section sourcée ajoutée | [RUCONEST 2100 U, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ruconest-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

