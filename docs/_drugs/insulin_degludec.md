---
layout: default
title: Insulin Degludec
parent: Prédiction du modèle uniquement (L5)
nav_order: 400
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "insulin degludec"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome"]
description: "Insulin Degludec : nouvelle indication prédite, Autoimmune oophoritis (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Insulin Degludec
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **5** 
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

## Insulin Degludec: Autoimmune oophoritis
{: .text-alpha }

## Résumé en Une Phrase

L'insuline dégludec est une insuline basale analogue à action ultra-longue, initialement utilisée pour le traitement du diabète sucré (et de l'acidocétose diabétique selon la base de connaissances du modèle).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **diabète de type 1**, avec **41 essais cliniques** et **20 publications** soutenant actuellement cette direction.
Il s'agit en pratique d'une indication très proche de l'usage établi du médicament plutôt que d'un repositionnement au sens strict.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Autoimmune oophoritis |
| Score de Prédiction TxGNN | 0.9923 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Insulin Degludec (traduction non officielle) : « L'activité principale de l'insuline, y compris TRESIBA, est la régulation du métabolisme du glucose. L'insuline et ses analogues diminuent la glycémie en stimulant la captation périphérique du glucose, notamment par les muscles squelettiques et le tissu adipeux, et en inhibant la production hépatique de glucose. » Texte original en anglais : "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), version du 2024-02-22 ; consulté le 2026-11-19). Sur la base des informations connues, l'insuline dégludec est une insuline basale analogue à action ultra-longue qui se lie au récepteur de l'insuline et abaisse la glycémie. Son efficacité dans le diabète sucré est établie.

Le diabète de type 1 se caractérise par une carence absolue en insuline : un remplacement par insuline basale constitue donc un usage direct, conforme au mécanisme. La prédiction du modèle est cohérente avec les preuves cliniques, mais elle reflète l'indication déjà établie du médicament plutôt qu'une véritable nouvelle utilisation.

Les autres indications prédites (ovarite auto-immune, opsismodysplasie, syndrome répondant à la thiamine, syndrome de la personne raide classique et focal) n'ont aucun essai ni publication. Leurs scores élevés reflètent probablement une proximité dans le réseau de connaissances (comorbidités auto-immunes ou voies de signalisation) et non un mécanisme thérapeutique plausible. Elles restent en attente (Hold).

---

## Preuves d'Essais Cliniques

Parmi les essais enregistrés, voici les plus pertinents (les essais de phase 3 et ceux impliquant directement la dégludec sont privilégiés) :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT05463744](https://clinicaltrials.gov/study/NCT05463744) | Phase 3 | Terminé | 692 | Efsitora alfa hebdomadaire comparée à la dégludec dans le diabète de type 1 (schéma multi-injections) |
| [NCT02034513](https://clinicaltrials.gov/study/NCT02034513) | Phase 3 | Terminé | 501 | SWITCH 1 : dégludec vs glargine en cross-over, avec aspart aux repas, diabète de type 1 |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Phase 3 | Terminé | 1108 | Aspart à action rapide vs NovoRapid®, tous deux avec dégludec, chez l'adulte |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Phase 3 | Terminé | 834 | Aspart à action rapide vs NovoRapid® avec dégludec chez l'enfant et l'adolescent |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Phase 3 | Terminé | 362 | Dégludec/aspart vs détémir + aspart chez l'enfant et l'adolescent |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Phase 3 | Terminé | 548 | BOOST T1 : dégludec/aspart vs détémir + aspart sur 26 semaines et extension |
| [NCT03952130](https://clinicaltrials.gov/study/NCT03952130) | Phase 3 | Terminé | 354 | LY900014 vs lispro, associés à la glargine ou à la dégludec (preuve indirecte) |
| [NCT04075513](https://clinicaltrials.gov/study/NCT04075513) | Phase 4 | Terminé | 343 | Toujeo® vs Tresiba® : contrôle glycémique et variabilité par mesure continue du glucose |
| [NCT00612040](https://clinicaltrials.gov/study/NCT00612040) | Phase 2 | Terminé | 178 | Deux formulations de dégludec vs glargine en schéma basal/bolus, 16 semaines |
| [NCT02392117](https://clinicaltrials.gov/study/NCT02392117) | N/A | Terminé | 1262 | Étude observationnelle en vie réelle : sécurité et efficacité de la dégludec (diabète de type 1 et 2) |

Les données compilées recensent au total 41 essais, majoritairement de phase 1 (pharmacodynamique et pharmacocinétique) ; les plus informatifs sont listés ci-dessus.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | ECR | Lancet | ONWARDS 6 : insuline icodec hebdomadaire vs dégludec quotidienne dans le diabète de type 1 (phase 3a) |
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | ECR | Lancet Diabetes Endocrinol | EXPECT : dégludec vs détémir chez les femmes enceintes avec diabète de type 1 (non-infériorité) |
| [39270686](https://pubmed.ncbi.nlm.nih.gov/39270686/) | 2024 | ECR | Lancet | QWINT-5 : efsitora alfa hebdomadaire vs dégludec quotidienne dans le diabète de type 1 |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Méta-analyse | Clin Ther | Efficacité et tolérance de la dégludec vs glargine et détémir (diabète de type 1 et 2) |
| [40627908](https://pubmed.ncbi.nlm.nih.gov/40627908/) | 2025 | Méta-analyse | J Diabetes Complications | Dégludec vs efsitora dans la prise en charge du diabète |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Revue systématique | Cochrane Database Syst Rev | Insulines analogues (ultra-)longue durée d'action dans le diabète de type 1 |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Revue systématique / méta-analyse en réseau | Value Health | Schémas d'insuline basale chez l'adulte avec diabète de type 1 |
| [40903851](https://pubmed.ncbi.nlm.nih.gov/40903851/) | 2025 | Étude clinique | Diabetes Obes Metab | Dégludec précoce associée à la perfusion d'insuline IV dans l'acidocétose diabétique |
| [35147781](https://pubmed.ncbi.nlm.nih.gov/35147781/) | 2022 | Observationnelle | Acta Diabetol | Issues de grossesse chez les femmes avec diabète de type 1 sous dégludec |
| [23620200](https://pubmed.ncbi.nlm.nih.gov/23620200/) | 2013 | Revue | Drugs | Revue de l'usage de la dégludec et de la dégludec/aspart dans le diabète |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60791754 | TRESIBA FLEXTOUCH 200 unités/ml, solution injectable en stylo prérempli | Solution injectable | NOVO NORDISK (DANEMARK) | Active |
| 69786114 | TRESIBA PENFILL 100 unités/ml, solution injectable en cartouche | Solution injectable | NOVO NORDISK (DANEMARK) | Active |
| 60480810 | XULTOPHY 100 unités/ml + 3,6 mg/ml, solution injectable | Solution injectable | NOVO NORDISK (DANEMARK) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-insulin_degludec-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TRESIBA FLEXTOUCH 200 unités/ml, solution injectable en stylo prérempli (code CIS 60791754), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement du diabète de l’adulte, de l’adolescent et de l’enfant à partir de l’âge de 1 an.

Source : [TRESIBA FLEXTOUCH 200 unités/ml, solution injectable en stylo prérempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tresiba-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60791754 ; date d'AMM : 2013-01-21 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-insulin_degludec-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 351 interactions sont recensées. Les principales, de niveau modéré, concernent :
  - les sympathomimétiques et bronchodilatateurs bêta-2 : phényléphrine, épinéphrine, pseudoéphédrine, salbutamol, formotérol ;
  - les bêta-bloquants : acébutolol ;
  - les autres antidiabétiques : metformine, pioglitazone, alogliptine, albiglutide ;
  - les hormones et corticoïdes : hydrocortisone, estradiol, noréthistérone, lévonorgestrel ;
  - d'autres : doxycycline, éthanol, hydrochlorothiazide, alpélisib.

  Des interactions mineures sont également signalées avec des corticoïdes topiques (hydrocortisone, alclométasone).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais de phase 3 et des ECR publiés soutiennent l'usage de la dégludec dans le diabète de type 1, ce qui correspond au niveau de preuve L1.
- Les cinq autres indications prédites n'ont aucune preuve (niveau L5) et doivent rester en attente (Hold).

**Pour avancer, les éléments suivants sont nécessaires :**
- Vérifier le statut réglementaire actuel en France auprès de l'ANSM.
- Récupérer les mises en garde et contre-indications de la notice officielle.
- Obtenir les données détaillées sur le mécanisme d'action (via DrugBank).
- Confirmer le rôle de la dégludec (traitement évalué ou simple traitement de fond) dans les essais dont les titres sont tronqués ou indirects.

<!-- review:begin fr-lic-20261106-insulin_degludec-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier le statut réglementaire actuel en France (le statut « annulé » peut refléter un problème de qualité des données ou un changement d'AMM) auprès de l'ANSM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-insulin_degludec-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (le statut « annulé » peut refléter un problème de qualité des données ou un changement d'AMM) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TRESIBA FLEXTOUCH 200 unités/ml, solution injectable en stylo prérempli est citée | Section sourcée ajoutée | [TRESIBA FLEXTOUCH 200 unités/ml, solution injectable en stylo prérempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tresiba-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

