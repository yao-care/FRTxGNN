---
layout: default
title: Fosfomycin
parent: Prédiction du modèle uniquement (L5)
nav_order: 348
evidence_level: L5
indication_count: 8
monitor_inn: "fosfomycin"
predicted_indications: ["uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "epiglottitis", "urogenital tuberculosis", "laryngitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "pyelitis"]
last_modified_at: 2026-12-25
description: "Fosfomycin : nouvelle indication prédite, Uterine inflammatory disease (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Fosfomycin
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

## Fosfomycin: Uterine inflammatory disease
{: .text-alpha }

## Résumé en une phrase

La fosfomycine est un antibiotique dont l'usage d'origine est le traitement de l'infection urinaire, relation enregistrée dans le graphe de connaissances du modèle.
Le modèle TxGNN prédit qu'elle pourrait être utile dans la **maladie inflammatoire de l'utérus**.
Cette direction repose sur **2 essais cliniques** et **1 publication**, mais aucun de ces travaux n'étudie directement cette maladie : la prédiction reste donc essentiellement théorique.

---

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données locales |
| Nouvelle indication prédite | Uterine inflammatory disease |
| Score de prédiction TxGNN | 0.9998 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision recommandée | Hold |

---

## Pourquoi cette prédiction est-elle raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Fosfomycin (traduction non officielle) : « CONTEPO est un médicament antibactérien. […] La fosfomycine est un médicament antibactérien de type époxyde qui perturbe la synthèse de la paroi cellulaire bactérienne en se liant de manière covalente à la phosphoénolpyruvate transférase (MurA) et en l'inhibant, bloquant ainsi la synthèse du peptidoglycane. La fosfomycine est bactéricide contre les Enterobacterales. » Texte original en anglais : "CONTEPO is an antibacterial drug. […] Fosfomycin is an epoxide antibacterial drug that disrupts bacterial cell wall synthesis by covalently binding and inhibiting phosphoenolpyruvate transferase (MurA), thereby blocking the synthesis of peptidoglycan. Fosfomycin is bactericidal against Enterobacterales." ([DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94), version du 2025-11-04 ; consulté le 2026-11-19). D'après les connaissances générales sur cet antibiotique, la fosfomycine inhibe MurA, une enzyme impliquée dans la synthèse de la paroi bactérienne. Elle est active sur de nombreuses bactéries à Gram négatif et à Gram positif. Ce mécanisme explique qu'elle soit utilisée contre les bactéries responsables d'infections urinaires.

Une inflammation de l'utérus d'origine bactérienne (infection du tractus génital) pourrait théoriquement relever d'un antibiotique à large spectre. Le lien avec l'infection urinaire est donc plausible, car des germes communs peuvent être en cause. Il reste toutefois indirect.

Aucune des données disponibles ne montre que la fosfomycine a été évaluée dans l'inflammation utérine.

---

## Preuves d'essais cliniques

| Numéro d'essai | Phase | Statut | Inscription | Résultats principaux |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Terminé | 3520 | Étude pharmacocinétique pédiatrique de médicaments peu étudiés, administrés selon les soins courants. Non spécifique à la fosfomycine ni à la maladie prédite ; aucun signal d'efficacité. |
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | En recrutement | 5000 | Plateforme pharmacocinétique, pharmacodynamique et de sécurité chez l'enfant et le jeune adulte. Non spécifique à une indication ; aucun signal d'efficacité. |

---

## Preuves de la littérature

| PMID | Année | Type | Revue | Résultats principaux |
|------|-----|------|------|---------|
| [35653789](https://pubmed.ncbi.nlm.nih.gov/35653789/) | 2022 | Cohorte | J Obstet Gynaecol | Étude de la cystite liée au dienogest chez des femmes atteintes d'endométriose après chirurgie par laparoscopie. Elle ne porte pas sur l'inflammation utérine ni sur un traitement par fosfomycine. |

---

## Informations de marché en France

Les AMM de fosfomycine recensées concernent des produits mono-substance ; leur statut à jour figure dans l'Aperçu rapide et dans le tableau ci-dessous. Il s'agit surtout de granulés pour solution buvable en sachet (3 g), ainsi que de poudres pour perfusion ou injection. Le texte des indications approuvées n'est pas renseigné dans les données compilées.

<!-- review:begin fr-lic-20261201s-fosfomycin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « La fosfomycine est commercialisée en France sous 19 AMM valides, toutes pour des produits mono-substance. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-fosfomycin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61935264 | FOSFOMYCINE VIATRIS ADULTES 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | VIATRIS SANTE | Active |
| 66430643 | FOSFOMYCINE ARROW 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | ARROW GENERIQUES | Active |
| 65164104 | FOMICYT 4 g I.V., poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | INFECTOPHARM ARZNEIMITTEL UND CONSILIUM (ALLEMAGNE) | Active |
| 62884890 | FOSFOMYCINE CRISTERS PHARMA ADULTES 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | CRISTERS | Active |
| 61334559 | FOSFOMYCINE TEVA SANTE ADULTES 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | TEVA SANTE | Active |
| 63322018 | FOSFOMYCINE PANPHARMA 4 g, poudre pour solution injectable | Poudre pour solution injectable | PANPHARMA | Active |
| 62832018 | FOMICYT 2 g I.V., poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | INFECTOPHARM ARZNEIMITTEL UND CONSILIUM (ALLEMAGNE) | Active |
| 63197358 | FOSFOMYCINE SUBSTIPHARM 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | SUBSTIPHARM | Active |
| 61567061 | FOSFOPHARM ADULTES 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | MEDYNEX | Active |
| 66789799 | FOSFOMYCINE PANPHARMA 1 g, poudre pour solution injectable | Poudre pour solution injectable | PANPHARMA | Active |
| 66806921 | FOSFOMYCINE BIOGARAN 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | BIOGARAN | Active |
| 64062783 | FOSFOMYCINE EVOLUGEN 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | EVOLUPHARM | Active |
| 67972426 | MONURIL 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | DIFARMED (ESPAGNE) | Active |
| 69138306 | FOSFOMYCINE ZENTIVA ADULTES 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | ZENTIVA FRANCE | Active |
| 67951706 | MONURIL 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | ZAMBON FRANCE | Active |
| 69907338 | FOSFOMYCINE EG ADULTES 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 62670616 | FOSFOMYCINE ZYDUS 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | ZYDUS FRANCE | Active |
| 65951045 | FOSFOMYCINE SANDOZ ADULTES 3 g, granulés pour solution buvable en sachet | Granulés pour solution buvable | SANDOZ | Active |
| 64971365 | FOSFOMYCINE CRISTERS 3 g ADULTES, granulés pour solution buvable en sachet | Granulés pour solution buvable | CRISTERS | Active |
| 60150232 | FOSFOCINE 4 g I.V., poudre pour solution pour perfusion | Poudre pour solution pour perfusion | SANOFI AVENTIS FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-fosfomycin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FOSFOMYCINE TEVA SANTE ADULTES 3 g, granulés pour solution buvable en sachet (code CIS 61334559), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> FOSFOMYCINE TEVA SANTE ADULTES est indiqué dans le traitement de la cystite aiguë non compliquée chez les femmes et les adolescentes (voir rubrique 5.1).
> Il convient de tenir compte des recommandations officielles concernant l’utilisation appropriée des antibactériens.

Source : [FOSFOMYCINE TEVA SANTE ADULTES 3 g, granulés pour solution buvable en sachet — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61334559/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61334559 ; date d'AMM : 2009-11-04 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fosfomycin-1 -->

## Considérations de sécurité

- **Contre-indications issues du graphe de connaissances** (relations du graphe, pas le texte de la notice) : maladie rénale, pyo-uretère, colite à *Clostridium difficile*, entérocolite nécrosante périnatale.
- **Interactions médicamenteuses** (3 identifiées) :
  - balsalazide : modérée ;
  - acide picosulfurique : modérée ;
  - métoclopramide : mineure.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

---

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- Aucun essai ni aucune publication ne porte directement sur la maladie inflammatoire de l'utérus. Les deux essais sont des études pharmacocinétiques pédiatriques générales, et l'article concerne la cystite chez des femmes atteintes d'endométriose. Le niveau de preuve est donc L5, c'est-à-dire une prédiction du modèle seule.

**Pour avancer, les éléments suivants sont nécessaires :**
- Des études cliniques ou microbiologiques évaluant la fosfomycine dans les infections utérines ou génitales hautes (germes en cause, sensibilité, pénétration tissulaire).
- Des données détaillées sur le mécanisme d'action et sur les mises en garde et contre-indications de la notice.
- Une évaluation de la voie d'administration adaptée (orale ou intraveineuse).
- Une priorité à donner à des candidates mieux étayées pour ce médicament, comme la pyélite, plus proche de l'usage connu en infection urinaire et appuyée par des essais sur la fosfomycine injectable dans les infections urinaires compliquées.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94) |
| 2026-12-01 | « 19 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FOSFOMYCINE TEVA SANTE ADULTES 3 g, granulés pour solution buvable en sachet est citée | Section sourcée ajoutée | [FOSFOMYCINE TEVA SANTE ADULTES 3 g, granulés pour solution buvable en sachet — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61334559/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

