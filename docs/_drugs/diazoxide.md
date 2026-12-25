---
layout: default
title: Diazoxide
parent: Prédiction du modèle uniquement (L5)
nav_order: 235
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "DIAZOXIDE"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "hypertrichosis (disease)", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality"]
description: "Diazoxide : nouvelle indication prédite, Hypotrichose simple du cuir chevelu (hypotrichosis simplex of the scalp) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Diazoxide
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Diazoxide: Hypotrichose simple du cuir chevelu (hypotrichosis simplex of the scalp)
{: .text-alpha }

## Résumé en Une Phrase

Diazoxide est un ouvrir de canaux KATP, initialement utilisé pour traiter les hypoglycémies hyperinsulinémiques (insulinome, hyperinsulinisme congénital).
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypotrichose simple du cuir chevelu** (première prédiction) ; la seule indication de la liste dotée de données précliniques est l'**alopécie** (rang 4).
Aucun **essai clinique** n'est enregistré pour ces indications ; la littérature se limite à des études précliniques, des revues et des rapports de cas.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hypotrichose simple du cuir chevelu (hypotrichosis simplex of the scalp) |
| Score de Prédiction TxGNN | 0.9996 |
| Niveau de Preuve | L5 (L4 pour l'alopécie) |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Diazoxide (traduction non officielle) : « PROGLYCEM produit une augmentation dose-dépendante de la glycémie, due principalement à une inhibition de la libération d'insuline par le pancréas, ainsi qu'à un effet extrapancréatique. L'effet hyperglycémiant de PROGLYCEM commence dans l'heure et ne dure généralement pas plus de 8 heures en présence d'une fonction rénale normale. » Texte original en anglais : "PROGLYCEM produces a dose-related increase in blood glucose, due primarily to an inhibition of insulin release from the pancreas, and also to an extrapancreatic effect. The hyperglycemic effect of PROGLYCEM begins within an hour and generally lasts no more than 8 hours in the presence of normal renal function." ([DailyMed: Proglycem (diazoxide) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b16c7832-2fd9-49af-b923-1dc0d91fd6e2), version du 2026-10-06 ; consulté le 2026-11-19). D'après les connaissances de la littérature, le diazoxide ouvre les canaux potassiques sensibles à l'ATP (KATP). Dans le pancréas, cela supprime la libération d'insuline, d'où son usage dans l'hyperinsulinisme.

La prédiction pour les affections capillaires s'explique très probablement par un effet indésirable connu : l'hypertrichose. Comme le minoxidil, le diazoxide agit sur les canaux KATP des follicules pileux. Chez le macaque à queue courte, modèle préclinique standard de l'alopécie, l'application topique de diazoxide a stimulé la repousse sur le cuir chevelu dégarni (PMID 2085505). Il s'agit d'un soutien indirect et préclinique.

Ce lien reste fragile. Pour l'alopécie areata, le diazoxide ne traiterait pas la cause auto-immune. Pour les affections caractérisées par un excès de pilosité (hypertrichose, syndrome d'Ambras), la prédiction est contradictoire et probablement un faux positif. Pour les autres prédictions (malformations dentaires, syndrome de Dandy-Walker, anomalies de la tige pilaire), aucun lien mécanistique n'est identifié. L'hyperinsulinisme dû à un déficit en Kir6.2 relève de l'indication d'origine, et non d'un véritable repositionnement.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Publications relatives à l'alopécie (indication ayant des données) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [2085505](https://pubmed.ncbi.nlm.nih.gov/2085505/) | 1990 | Étude animale (primate) | J Dermatol Sci | Le diazoxide topique (5 %) a favorisé la repousse sur le cuir chevelu dégarni du macaque à queue courte, avec surveillance des effets systémiques |
| [8326148](https://pubmed.ncbi.nlm.nih.gov/8326148/) | 1993 | Revue | J Invest Dermatol | Minoxidil et diazoxide topiques ont induit une repousse significative chez le macaque (alopécie androgénétique) |
| [8018303](https://pubmed.ncbi.nlm.nih.gov/8018303/) | 1994 | Revue | Drug Saf | Chute et croissance des cheveux d'origine médicamenteuse : incidence, prise en charge, prévention |
| [37042338](https://pubmed.ncbi.nlm.nih.gov/37042338/) | 2023 | Rapport de cas | Pediatr Dermatol | Hypertrichose chez un enfant exposé au minoxidil topique ; le diazoxide est cité parmi les médicaments responsables (lien indirect) |

Publications relatives à l'hypertrichose (indication prédite en rang 7), qui montrent que le diazoxide induit cette affection plutôt qu'il ne la traite :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [36726424](https://pubmed.ncbi.nlm.nih.gov/36726424/) | 2023 | Rapport de cas | Clin Med Insights Case Rep | Hypertrichose induite par le diazoxide chez un nouveau-né avec hyperinsulinisme transitoire |
| [30083030](https://pubmed.ncbi.nlm.nih.gov/30083030/) | 2018 | Enquête post-commercialisation | Clin Pediatr Endocrinol | 384 patients ; 30,5 % avec au moins un effet indésirable ; hypertrichose la plus fréquente (8,6 %) ; rétention hydrique 8,3 % et insuffisance cardiaque 3,4 % |
| [2764841](https://pubmed.ncbi.nlm.nih.gov/2764841/) | 1989 | Revue | Aust Paediatr J | Hyperinsulinisme du nourrisson : effets indésirables dont hypertrichose, insuffisance rénale aiguë, rétention hydrique et insuffisance cardiaque |
| [33483452](https://pubmed.ncbi.nlm.nih.gov/33483452/) | 2021 | Cohorte | Pediatrics | Entérocolite nécrosante chez des nouveau-nés traités par diazoxide pour hypoglycémie hyperinsulinémique |
| [12223963](https://pubmed.ncbi.nlm.nih.gov/12223963/) | 2002 | Revue | Ann Dermatol Venereol | L'hypertrichose de l'adulte est souvent iatrogène (minoxidil, ciclosporine, diazoxide, corticoïdes) |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62678246 | PROGLICEM 25 mg, gélule | Gélule | MSD FRANCE | Active |
| 66800719 | PROGLICEM 100 mg, gélule | Gélule | MSD FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-diazoxide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PROGLICEM 25 mg, gélule (code CIS 62678246), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Chez le nourrisson et l'enfant
> · Les hypoglycémies par hyperinsulinisme persistant, en particulier ceux débutant chez le nourrisson,
> · Les hypoglycémies sensibles à la leucine,
> · Certaines hypoglycémies survenant au cours des glycogénoses.

Source : [PROGLICEM 25 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62678246/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62678246 ; date d'AMM : 1997-12-29 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-diazoxide-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hypotension orthostatique, atrophie multisystématisée, syndrome de tachycardie orthostatique posturale, insuffisance cardiaque congestive, maladie coronarienne, accident cérébrovasculaire, maladie rénale, insuffisance rénale, urémie, maladie hépatique, maladie de la vésicule biliaire, hyperglycémie, diabète, acidocétose diabétique, goutte et hyperuricémie, carence en potassium.
- **Interactions médicamenteuses** (100 interactions recensées, les 20 premières, toutes de niveau modéré) : antidiabétiques (acarbose, metformine, pioglitazone, chlorpropamide, acétohexamide, albiglutide, dulaglutide, alogliptine, canagliflozine, dapagliflozine, empagliflozine, ertugliflozine), corticoïdes (hydrocortisone, triamcinolone, dexaméthasone, bétaméthasone, budésonide), bupropion, morphine et dronabinol. L'effet hyperglycémiant du diazoxide s'oppose aux antidiabétiques.
- **Effets indésirables décrits dans la littérature** : hypertrichose, rétention hydrique, insuffisance cardiaque, hyperglycémie, insuffisance rénale aiguë, entérocolite nécrosante chez le nouveau-né.
- Les mises en garde et contre-indications issues de la notice française n'ont pas pu être obtenues. Veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les prédictions sont à fort score mais reposent surtout sur une association de phénotype (l'hypertrichose, effet indésirable). Aucun essai clinique n'existe ; le seul signal favorable est préclinique (macaque, alopécie, niveau L4). Pour l'hypertrichose et le syndrome d'Ambras, la prédiction est contradictoire et représente plutôt un signal de sécurité. Le profil de sécurité systémique est défavorable.

<!-- review:begin fr-lic-20261106-diazoxide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le profil de sécurité systémique est défavorable et les AMM françaises sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-diazoxide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour l'examen de sécurité)
- Les données détaillées sur le mécanisme d'action (MOA) via DrugBank
- Si l'alopécie est poursuivie : une formulation topique uniquement, avec des études précliniques de pénétration cutanée et d'exposition systémique, puis un essai de phase 2 chez l'humain
- Pour l'hyperinsulinisme dû à un déficit en Kir6.2 : évaluation par rapport aux données existantes sur l'hyperinsulinisme congénital, car les formes dominantes répondent souvent mal au diazoxide

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et les AMM françaises sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Proglycem (diazoxide) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b16c7832-2fd9-49af-b923-1dc0d91fd6e2) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PROGLICEM 25 mg, gélule est citée | Section sourcée ajoutée | [PROGLICEM 25 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62678246/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

