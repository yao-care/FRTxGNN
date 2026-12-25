---
layout: default
title: Allopurinol
parent: Prédiction du modèle uniquement (L5)
nav_order: 42
evidence_level: L5
indication_count: 10
monitor_inn: "ALLOPURINOL"
predicted_indications: ["hepatic porphyria", "primitive portal vein thrombosis", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "early-onset familial noncirrhotic portal hypertension", "hepatopulmonary syndrome", "disorder of phenylalanine metabolism", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "inflammatory myopathy with abundant macrophages"]
last_modified_at: 2026-12-25
description: "Allopurinol : nouvelle indication prédite, Porphyrie hépatique (hepatic porphyria) (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Allopurinol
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

## Allopurinol : inhibiteur de la xanthine oxydase → Porphyrie hépatique (hepatic porphyria)
{: .text-alpha }

## Résumé en Une Phrase

L'allopurinol est un inhibiteur de la xanthine oxydase, utilisé de longue date en France sous forme de comprimés.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **porphyrie hépatique (hepatic porphyria)**,
mais seules **2 publications** indirectes (une hypothèse théorique et une étude chez le rat portant sur un autre médicament) sont associées, et **aucun essai clinique** n'a été enregistré.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Porphyrie hépatique (hepatic porphyria) |
| Score de Prédiction TxGNN | 0,9995 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 18) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Allopurinol (traduction non officielle) : « L'allopurinol est un analogue structural de la base purique naturelle, l'hypoxanthine. L'allopurinol et son métabolite, l'oxypurinol, inhibent la xanthine oxydase, l'enzyme responsable de la conversion de l'hypoxanthine en xanthine et de la xanthine en acide urique, le produit final du métabolisme des purines chez l'homme. » Texte original en anglais : "Allopurinol is a structural analogue of the natural purine base, hypoxanthine. Allopurinol and its oxypurinol metabolite inhibitor xanthine oxidase, the enzyme responsible for the conversion of hypoxanthine to xanthine and of xanthine to uric acid, the end product of purine metabolism in humans." ([DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449), version du 2022-02-18 ; consulté le 2026-11-19). Sur la base des informations connues, l'allopurinol est un inhibiteur de la xanthine oxydase, enzyme impliquée dans la production d'acide urique.

Le lien avec la porphyrie hépatique reste indirect et spéculatif. Une hypothèse publiée en 2019 propose de cibler l'enzyme 5-aminolévulinate synthase (ALAS1), enzyme limitante de la biosynthèse de l'hème, dans les porphyries aiguës. Cependant, rien n'établit que l'allopurinol agisse sur cette voie. Des données anciennes évoquent même un effet de l'allopurinol sur le renouvellement hépatique de l'hème et du cytochrome P450, ce qui pourrait constituer un risque théorique plutôt qu'un bénéfice chez les patients atteints de porphyrie.

Le score élevé du modèle reflète donc une proximité statistique dans les données d'apprentissage, et non une démonstration mécanistique ou clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune de ces publications n'étudie l'allopurinol chez des patients atteints de porphyrie.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31443750](https://pubmed.ncbi.nlm.nih.gov/31443750/) | 2019 | Hypothèse/Revue | Medical Hypotheses | Propose de cibler l'ALAS1 hépatique via le tryptophane ou l'inhibition de la tryptophane 2,3-dioxygénase comme piste thérapeutique des porphyries hépatiques aiguës |
| [1567472](https://pubmed.ncbi.nlm.nih.gov/1567472/) | 1992 | Préclinique (animal) | Biochemical Pharmacology | Chez le rat, la carbamazépine à très faible dose perturbe le métabolisme de l'hème et aggrave les porphyries ; l'allopurinol n'est pas étudié |

## Informations de Marché en France

Le texte d'indication n'est pas renseigné dans les données locales.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61060033 | ALLOPURINOL ZENTIVA 100 mg, comprimé | Comprimé | ZENTIVA FRANCE | Active |
| 66363543 | ALLOPURINOL SANDOZ 100 mg, comprimé | Comprimé | SANDOZ | Active |
| 64661021 | ALLOPURINOL ARROW LAB 100 mg, comprimé | Comprimé | ARROW GENERIQUES | Active |
| 69235513 | ALLOPURINOL CRISTERS 100 mg, comprimé | Comprimé | CRISTERS | Active |
| 65936584 | ALLOPURINOL ZENTIVA 300 mg, comprimé | Comprimé | ZENTIVA FRANCE | Active |
| 65670322 | ALLOPURINOL SANDOZ 200 mg, comprimé | Comprimé | SANDOZ | Active |
| 61473085 | ALLOPURINOL CRISTERS 300 mg, comprimé | Comprimé | CRISTERS | Active |
| 60470499 | ZYLORIC 300 mg, comprimé | Comprimé | ASPEN PHARMA TRADING (IRLANDE) | Active |
| 63056731 | ALLOPURINOL BIOGARAN 100 mg, comprimé | Comprimé | BIOGARAN | Active |
| 66603383 | ALLOPURINOL BIOGARAN 200 mg, comprimé | Comprimé | BIOGARAN | Active |
| 65481357 | ALLOPURINOL ARROW LAB 200 mg, comprimé | Comprimé | ARROW GENERIQUES | Active |
| 66000321 | ALLOPURINOL TEVA 300 mg, comprimé | Comprimé | TEVA SANTE | Active |
| 60208251 | ALLOPURINOL EG 300 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67353961 | ALLOPURINOL CRISTERS 200 mg, comprimé | Comprimé | CRISTERS | Active |
| 63026574 | ALLOPURINOL TEVA 200 mg, comprimé | Comprimé | TEVA SANTE | Active |
| 69273791 | ALLOPURINOL ARROW LAB 300 mg, comprimé | Comprimé | ARROW GENERIQUES | Active |
| 68822550 | ALLOPURINOL ZENTIVA 200 mg, comprimé | Comprimé | ZENTIVA FRANCE | Active |
| 62194918 | ALLOPURINOL SANDOZ 300 mg, comprimé | Comprimé | SANDOZ | Active |
| 63215258 | ALLOPURINOL SUN 300 mg, comprimé | Comprimé | SUN PHARMA FRANCE | Abrogée |
| 62674422 | ALLOPURINOL ARROW 200 mg, comprimé | Comprimé | ARROW GENERIQUES | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-allopurinol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZYLORIC 300 mg, comprimé (code CIS 60470499), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement des hyperuricémies symptomatiques primitives ou secondaires (hémopathies, néphropathies, hyperuricémie iatrogène).
> · Traitement de la goutte : goutte tophacée, crise de goutte récidivante, arthropathie uratique même lorsqu'elle s'accompagne d'hyperuraturie, de lithiase urique ou d'insuffisance rénale.

Source : [ZYLORIC 300 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60470499/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60470499 ; date d'AMM : 1978-10-05 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-allopurinol-1 -->

## Considérations de Sécurité

Les données issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité.

- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Modérées : hydroxyde d'aluminium, attapulgite, kaolin, magaldrate, sucralfate
  - Mineures : amoxicilline, chlorpropamide
  - Niveau non précisé : calcitriol, vitamine A, pantoprazole, glimépiride, mésalazine, doxycycline, métformine, oméprazole, morphine, entre autres
- **Points d'attention théoriques** : l'allopurinol pourrait interférer avec le métabolisme hépatique de l'hème, ce qui est préoccupant en cas de porphyrie. Il peut aussi être associé à des réactions d'hypersensibilité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle, sans essai clinique ni étude directe de l'allopurinol dans la porphyrie hépatique. Le mécanisme n'est pas établi et un risque théorique existe pour ces patients.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action et sur son lien éventuel avec la voie de l'hème
- Études précliniques évaluant l'effet de l'allopurinol sur l'ALAS1 et sur le métabolisme hépatique de l'hème
- Examen approfondi de la sécurité dans la porphyrie (notice ANSM, risque de crise porphyrique)
- Données cliniques ou observationnelles chez des patients atteints de porphyrie

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZYLORIC 300 mg, comprimé est citée | Section sourcée ajoutée | [ZYLORIC 300 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60470499/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

