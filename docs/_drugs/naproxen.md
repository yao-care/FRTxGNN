---
layout: default
title: Naproxen
parent: Prédiction du modèle uniquement (L5)
nav_order: 525
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "naproxen"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome"]
description: "Naproxen : nouvelle indication prédite, Brachydactyly-syndactyly syndrome (niveau de preuve L5). En France, AMM dans la BDPM : 12 (valides : 12)"
---

# Naproxen
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Naproxen: Brachydactyly-syndactyly syndrome
{: .text-alpha }

## Resume en Une Phrase

Le naproxène est un anti-inflammatoire non stéroïdien (AINS) initialement utilisé pour traiter les affections ostéo-articulaires inflammatoires (polyarthrite rhumatoïde, arthrose, spondylarthrite ankylosante), la goutte, les tendinites et les céphalées ou migraines.
Le modèle TxGNN le prédit comme potentiellement efficace pour le **syndrome de brachydactylie-syndactylie**, une malformation congénitale rare des membres.
Aucun essai clinique et aucune publication ne soutiennent actuellement cette prédiction, qui repose uniquement sur le calcul du modèle.

---

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Predite | Brachydactyly-syndactyly syndrome |
| Score de Prediction TxGNN | 0.9935 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 12 sur 12) |
| Nombre d'AMM | 12 (valides : 12) |
| Decision Recommandee | Hold |

---

## Pourquoi Cette Prediction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Naproxen (traduction non officielle) : « Le naproxène possède des propriétés analgésiques, anti-inflammatoires et antipyrétiques. Le mécanisme d'action de NAPRELAN, comme celui des autres AINS, n'est pas entièrement élucidé, mais implique une inhibition de la cyclooxygénase (COX-1 et COX-2). » Texte original en anglais : "Naproxen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of NAPRELAN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893), version du 2026-01-08 ; consulté le 2026-11-19). D'après les connaissances générales, le naproxène est un inhibiteur non sélectif des cyclooxygénases (COX), dont l'efficacité a été établie dans les douleurs et les maladies inflammatoires de l'appareil locomoteur. Ce point n'est toutefois pas documenté dans les données compilées pour ce rapport.

Le syndrome de brachydactylie-syndactylie est une malformation congénitale rare des membres, d'origine vraisemblablement développementale et génétique. Les effets anti-inflammatoires et antalgiques de l'inhibition des COX n'ont pas de pertinence évidente pour sa physiopathologie. Le seul lien concevable, le soulagement symptomatique de douleurs musculo-squelettiques, ne modifierait pas l'évolution de la maladie et n'est pas étayé ici.

Le score élevé du modèle (0,9935) est donc une prédiction purement computationnelle. En l'état, aucun lien mécanistique n'est soutenu par les données disponibles.

D'autres candidats prédits présentent le même profil (niveau L5, sans essai ni publication) : le syndrome de microphtalmie colobomateuse-dysplasie rhizomélique (0.9922), la dysplasie acromésomélique de type Hunter-Thompson (0.9917) et le syndrome de brachyolmie-amélogenèse imparfaite (0.9906).

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Litterature

Aucune littérature associée disponible actuellement.

---

## Informations de Marche en France

Le texte des indications approuvées n'est pas renseigné.

<!-- review:begin fr-lic-20261106-naproxen-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 12 AMM du naproxène en France sont toutes annulées. Le texte des indications approuvées n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-naproxen-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61990606 | NAPROXENE SODIQUE ARROW 550 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ARROW GENERIQUES | Active |
| 62237910 | ALEVETABS 220 mg, comprimé pelliculé | Comprimé pelliculé | BAYER HEALTHCARE | Active |
| 69378155 | NAPROSYNE 250 mg, comprimé | Comprimé | LABORATOIRES GRUNENTHAL | Active |
| 67849644 | APRANAX 275 mg, comprimé pelliculé | Comprimé pelliculé | ATNAHS PHARMA NETHERLANDS (PAYS-BAS) | Active |
| 63738842 | APRANAX 550 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ATNAHS PHARMA NETHERLANDS (PAYS-BAS) | Active |
| 62047793 | NAPROXENE SODIQUE EG 550 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 69488210 | ANTALNOX 550 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SUBSTIPHARM | Active |
| 67565882 | APRANAX 750 mg, comprimé | Comprimé | ATNAHS PHARMA NETHERLANDS (PAYS-BAS) | Active |
| 67183480 | NAPROSYNE 500 mg, comprimé | Comprimé | LABORATOIRES GRUNENTHAL | Active |
| 60752908 | NAPROSYNE 1000 mg, comprimé | Comprimé | LABORATOIRES GRUNENTHAL | Active |
| 60947025 | NAPROXENE SODIQUE TEVA 550 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 67435682 | NOMANESIT 85 mg/500 mg comprimé pelliculé | Comprimé pelliculé | ORION CORPORATION | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-naproxen-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NAPROSYNE 1000 mg, comprimé (code CIS 60752908), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Elles procèdent de l'activité anti-inflammatoire du naproxène, de l'importance des manifestations d'intolérance auxquelles le médicament donne lieu et de sa place dans l'éventail des produits anti-inflammatoires actuellement disponibles.
> Elles sont limitées, chez l'adulte (à partir de 15 ans), au traitement symptomatique de courte durée des poussées aiguës des :
> · rhumatismes abarticulaires tels que périarthrites scapulo-humérales, tendinites, bursites,
> · arthroses,
> · lombalgies.

Source : [NAPROSYNE 1000 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60752908/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60752908 ; date d'AMM : 1991-12-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-naproxen-1 -->

## Considerations de Securite

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : hypertension, insuffisance hépatique, maladie hépatique, maladie rénale, insuffisance cardiaque congestive, maladie coronarienne, infarctus du myocarde, accident vasculaire cérébral et infarctus cérébral, troubles de la coagulation, épilepsie, diabète et acidocétose diabétique, ostéoporose, obésité, anémie et hémoglobinopathies, maladie de la vésicule biliaire, hyperplasie bénigne de la prostate, abus ou dépendance aux substances.
- **Interactions médicamenteuses** : 309 interactions recensées, parmi lesquelles des interactions de niveau modéré avec l'acide acétylsalicylique, les corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), la metformine, la chlorpropamide, les anti-H2 et inhibiteurs de la pompe à protons (famotidine, ranitidine, cimétidine, rabéprazole, dexlansoprazole), l'aprépitant, la mésalazine et le balsalazide.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Etapes

**Decision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle, sans essai clinique, sans publication ni lien mécanistique plausible avec une malformation congénitale rare. Le naproxène n'a par ailleurs plus d'AMM valide en France, et les données de sécurité issues de la notice manquent.

**Pour avancer, les elements suivants sont necessaires :**
- Les mises en garde et contre-indications de la notice de l'ANSM (point bloquant pour l'évaluation de la sécurité)
- Les données sur le mécanisme d'action issues de DrugBank
- Une justification biologique reliant l'inhibition des COX à la physiopathologie du syndrome ciblé
- Des données précliniques ou cliniques, ou une revue de la littérature, pour dépasser le niveau L5
- Une évaluation de la compatibilité des voies d'administration et de la situation réglementaire

<!-- review:begin fr-lic-20261106-naproxen-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une évaluation de la compatibilité des voies d'administration et de la situation réglementaire (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-naproxen-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 12 AMM du naproxène en France sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NAPROSYNE 1000 mg, comprimé est citée | Section sourcée ajoutée | [NAPROSYNE 1000 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60752908/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

