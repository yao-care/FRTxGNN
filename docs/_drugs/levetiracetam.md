---
layout: default
title: Levetiracetam
parent: Prédiction du modèle uniquement (L5)
nav_order: 447
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "levetiracetam"
predicted_indications: ["beta-ketothiolase deficiency"]
description: "Levetiracetam : nouvelle indication prédite, Beta-ketothiolase deficiency (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Levetiracetam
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

## Levetiracetam: Beta-ketothiolase deficiency
{: .text-alpha }

## Résumé en Une Phrase

Le lévétiracétam est un antiépileptique initialement utilisé pour le traitement de l'épilepsie partielle.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**état de mal épileptique** (rang 9 des prédictions du modèle, retenu ici car c'est l'indication la mieux soutenue par les preuves), avec **16 essais cliniques** et **20 publications** soutenant actuellement cette direction.

Ce rapport porte donc sur l'état de mal épileptique, qui dispose des preuves les plus solides parmi les 10 indications prédites.*

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Beta-ketothiolase deficiency |
| Score de Prédiction TxGNN | 0.9990 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Levetiracetam (traduction non officielle) : « Le ou les mécanismes précis par lesquels le lévétiracétam exerce son effet antiépileptique sont inconnus. Un site de liaison neuronal saturable et stéréosélectif a été décrit pour le lévétiracétam dans le tissu cérébral de rat. Les données expérimentales indiquent que ce site de liaison est la protéine des vésicules synaptiques SV2A, qui serait impliquée dans la régulation de l'exocytose des vésicules. » Texte original en anglais : "The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis." ([DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e), version du 2026-11-11 ; consulté le 2026-11-19). Sur la base des informations connues, le lévétiracétam se lie à la protéine de la vésicule synaptique SV2A et module la libération des neurotransmetteurs, ce qui réduit l'hyperexcitabilité neuronale.

L'épilepsie partielle et l'état de mal épileptique relèvent du même spectre : une activité épileptique excessive et soutenue. Un médicament qui contrôle les crises dans l'épilepsie partielle peut donc plausiblement interrompre des crises prolongées, notamment en deuxième ligne après les benzodiazépines.

Cette plausibilité est confirmée par des essais de phase 3 (dont NCT01960075 et NCT01150331) et par plusieurs essais de phase 2 chez l'enfant. Les essais comparatifs montrent toutefois que le lévétiracétam n'est pas clairement supérieur aux alternatives (fosphénytoïne, valproate).

## Preuves d'Essais Cliniques

Sélection de 10 essais parmi les 16 enregistrés :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT01960075](https://clinicaltrials.gov/study/NCT01960075) | Phase 3 | Terminé | 478 | Fosphénytoïne vs valproate vs lévétiracétam dans l'état de mal épileptique réfractaire aux benzodiazépines (randomisé, en aveugle) |
| [NCT01150331](https://clinicaltrials.gov/study/NCT01150331) | Phase 3 | Terminé | 203 | Lévétiracétam IV + clonazépam vs clonazépam seul en prise en charge préhospitalière |
| [NCT02920060](https://clinicaltrials.gov/study/NCT02920060) | Phase 2 | Terminé | 80 | Lévétiracétam vs valproate chez l'enfant en état de mal réfractaire |
| [NCT04926844](https://clinicaltrials.gov/study/NCT04926844) | Phase 2 | Terminé | 144 | Lévétiracétam + midazolam chez l'enfant en état de mal convulsif généralisé |
| [NCT07046611](https://clinicaltrials.gov/study/NCT07046611) | Phase 2/3 | En recrutement | 124 | Kétamine + lévétiracétam vs lévétiracétam seul chez l'enfant |
| [NCT06907173](https://clinicaltrials.gov/study/NCT06907173) | Phase 3 | En recrutement | 770 | KESETT : kétamine + lévétiracétam vs lévétiracétam seul |
| [NCT06403150](https://clinicaltrials.gov/study/NCT06403150) | Phase 4 | Terminé | 62 | Lévétiracétam vs fosphénytoïne, essai ouvert |
| [NCT04176887](https://clinicaltrials.gov/study/NCT04176887) | Phase 4 | Inconnu | 60 | Lévétiracétam vs phénytoïne chez l'enfant |
| [NCT07052136](https://clinicaltrials.gov/study/NCT07052136) | Non applicable | Terminé | 138 | Lévétiracétam vs acide valproïque chez l'enfant |
| [NCT00362141](https://clinicaltrials.gov/study/NCT00362141) | Phase 2 | Inconnu | 12 | Sécurité et tolérance du lévétiracétam en ajout dans l'état de mal |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31774955](https://pubmed.ncbi.nlm.nih.gov/31774955/) | 2019 | ECR | N Engl J Med | Essai randomisé comparant trois anticonvulsivants dans l'état de mal réfractaire aux benzodiazépines |
| [32203691](https://pubmed.ncbi.nlm.nih.gov/32203691/) | 2020 | ECR | Lancet | ESETT : lévétiracétam, fosphénytoïne et valproate selon les groupes d'âge |
| [33190679](https://pubmed.ncbi.nlm.nih.gov/33190679/) | 2020 | ECR | Health Technol Assess | EcLiPSE : lévétiracétam comme alternative à la phénytoïne chez l'enfant |
| [35333156](https://pubmed.ncbi.nlm.nih.gov/35333156/) | 2022 | Synthèse des preuves | Health Technol Assess | Traitement préhospitalier et aux urgences de l'état de mal convulsif de l'adulte |
| [38580318](https://pubmed.ncbi.nlm.nih.gov/38580318/) | 2024 | Revue | Semin Neurol | Phénytoïne, valproate et lévétiracétam présentent des profils d'efficacité et de sécurité similaires |
| [38117319](https://pubmed.ncbi.nlm.nih.gov/38117319/) | 2024 | Revue | Intensive Care Med | État de mal épileptique en soins intensifs |
| [38830068](https://pubmed.ncbi.nlm.nih.gov/38830068/) | 2024 | Revue | Continuum | Prise en charge en urgence de l'état de mal épileptique |
| [37391637](https://pubmed.ncbi.nlm.nih.gov/37391637/) | 2023 | Revue | Pediatr Rev | Benzodiazépines, lévétiracétam, fosphénytoïne et valproate peuvent interrompre l'état de mal |
| [34659919](https://pubmed.ncbi.nlm.nih.gov/34659919/) | 2021 | Revue | Cureus | Comparaison phénytoïne vs lévétiracétam |
| [39626562](https://pubmed.ncbi.nlm.nih.gov/39626562/) | 2025 | Recommandations | Brain Dev | Recommandations japonaises 2023 pour l'état de mal pédiatrique |

## Informations de Marché en France

Le texte des indications approuvées n'est pas renseigné. Cinq exemples :

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67174271 | LEVETIRACETAM MEDIPHA SANTE 500 mg, comprimé pelliculé | Comprimé pelliculé | MEDIPHA SANTE | Active |
| 69429557 | LEVETIRACETAM EG 500 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 68138972 | LEVETIRACETAM EG LABO 500 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61196357 | LEVETIRACETAM ACCORD 500 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 68588624 | LEVETIRACETAM STRAGEN 500 mg/100 ml, solution pour perfusion | Solution pour perfusion | STRAGEN-FRANCE | Active |
| 60952937 | LEVETIRACETAM CRISTERS PHARMA 500 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SUN PHARMA FRANCE | Active |
| 60132330 | KEPPRA 100 mg/ml, solution buvable | Solution buvable | UCB PHARMA BELGIQUE | Active |
| 67638743 | LEVETIRACETAM ACCORD 100 mg/ml, solution buvable | Solution buvable | ACCORD HEALTHCARE FRANCE | Active |
| 61407427 | LEVETIRACETAM VIATRIS 1000 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 67390276 | LEVETIRACETAM EG 100 mg/mL, solution buvable | Solution buvable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61276718 | LEVETIRACETAM ZYDUS 500 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 68827490 | LEVETIRACETAM ZYDUS 250 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 67832958 | LEVIDCEN 750 mg, granulés enrobés en sachet | Granulés enrobé | DESITIN ARZNEIMITTEL (ALLEMAGNE) | Active |
| 62303171 | LEVETIRACETAM TEVA 1000 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (PAYS-BAS) | Active |
| 68220693 | LEVETIRACETAM VIATRIS 100 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | VIATRIS SANTE | Active |
| 64164471 | LEVETIRACETAM ZENTIVA 250 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 63387539 | LEVETIRACETAM ACCORD 250 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 61956319 | LEVETIRACETAM ARROW LAB 500 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ARROW GENERIQUES | Active |
| 62926745 | LEVETIRACETAM KRKA 1000 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | KRKA (SLOVENIE) | Active |
| 64736787 | LEPTAX 250 mg, comprimé pelliculé | Comprimé pelliculé | HAC PHARMA | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-levetiracetam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de KEPPRA 100 mg/ml, solution buvable (code CIS 60132330), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Keppra est indiqué en monothérapie dans le traitement des crises partielles avec ou sans généralisation secondaire chez l’adulte et l’adolescent à partir de 16 ans présentant une épilepsie nouvellement diagnostiquée.

Source : [KEPPRA 100 mg/ml, solution buvable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/keppra-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60132330 ; date d'AMM : 2003-03-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-levetiracetam-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie du graphe, et non texte de notice) : troubles anxieux, troubles névrotiques et dysthymiques, maladie rénale, maladie hépatique, maladie de la vésicule biliaire, troubles psychotiques et schizophréniformes, troubles schizo-affectifs, troubles mentaux, dépersonnalisation, neutropénie, agranulocytose, leucopénie et pancytopénie.
- **Interactions médicamenteuses** : 155 interactions recensées. Les interactions de niveau modéré concernent la morphine (y compris liposomale), le dronabinol, le métoclopramide, la nabilone, l'opium et la sibutramine. D'autres associations (calcitriol, pantoprazole, glimépiride, mésalazine, doxycycline, métformine, oméprazole, vancomycine, etc.) sont de niveau inconnu.
- **Données de la littérature** : réactions indésirables rapportées (hyperplasie gingivale, hyponatrémie, aggravation des crises). Ajuster la dose selon la fonction rénale et l'âge.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Deux essais de phase 3 terminés (NCT01960075, NCT01150331) et un ECR publié dans le NEJM soutiennent l'usage du lévétiracétam dans l'état de mal épileptique. Les comparaisons n'établissent toutefois pas de supériorité sur les alternatives, et le statut réglementaire français reste à clarifier.

<!-- review:begin fr-lic-20261106-levetiracetam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les comparaisons n'établissent toutefois pas de supériorité sur les alternatives, et le statut réglementaire français (AMM toutes annulées) reste à clarifier. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-levetiracetam-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Clarifier le statut des AMM annulées et l'indication autorisée en France
- Obtenir les mises en garde et contre-indications officielles de la notice ANSM
- Obtenir les données détaillées sur le mécanisme d'action
- Confronter les résultats aux recommandations cliniques actuelles
- Définir les règles d'adaptation posologique (fonction rénale, âge) et un plan de surveillance de la sécurité (troubles psychiatriques, hématologiques)
- Les autres indications prédites (épilepsie du démarrage, de la lecture, audiogénique, etc.) restent au stade de question de recherche ou en attente, faute de preuves directes

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM toutes annulées) » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de KEPPRA 100 mg/ml, solution buvable est citée | Section sourcée ajoutée | [KEPPRA 100 mg/ml, solution buvable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/keppra-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

