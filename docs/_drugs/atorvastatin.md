---
layout: default
title: Atorvastatin
parent: Preuves élevées (L1-L2)
nav_order: 79
evidence_level: L2
indication_count: 4
monitor_inn: "atorvastatin"
predicted_indications: ["HIV infectious disease", "brain stem infarction", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-25
description: "Atorvastatin : nouvelle indication prédite, Infection par le VIH (HIV infectious disease) (niveau de preuve L2). En France, AMM dans la BDPM : 18 (valides : 13)"
---

# Atorvastatin
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **4** 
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

## Atorvastatine : inhibiteur de l'HMG-CoA réductase (statine) → Infection par le VIH (HIV infectious disease)
{: .text-alpha }

## Résumé en une phrase

L'atorvastatine est une statine, utilisée pour réduire les lipides sanguins et le risque cardiovasculaire.
Le modèle TxGNN prédit qu'elle pourrait être utile pour l'**infection par le VIH (HIV infectious disease)**,
avec **14 essais cliniques** et **20 publications** recensés. Ces études portent surtout sur les anomalies lipidiques, l'inflammation et le risque cardiovasculaire chez les personnes vivant avec le VIH, et non sur un effet antiviral.

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données locales |
| Nouvelle indication prédite | Infection par le VIH (HIV infectious disease) |
| Score de prédiction TxGNN | 0,9931 |
| Niveau de preuve | L2 |
| Statut de Marché en France | Commercialisé (autorisations valides : 13 sur 18) |
| Nombre d'AMM | 18 (valides : 13) |
| Décision recommandée | Proceed with Guardrails |

## Pourquoi cette prédiction est-elle raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Atorvastatin (traduction non officielle) : « LIPITOR est un inhibiteur sélectif et compétitif de l'HMG-CoA réductase, l'enzyme limitante qui convertit le 3-hydroxy-3-méthylglutaryl-coenzyme A en mévalonate, un précurseur des stérols, dont le cholestérol. Dans des modèles animaux, LIPITOR diminue les taux plasmatiques de cholestérol et de lipoprotéines en inhibant l'HMG-CoA réductase et la synthèse du cholestérol dans le foie et en augmentant le nombre de récepteurs hépatiques des LDL à la surface cellulaire afin d'accroître la captation et le catabolisme des LDL ; LIPITOR réduit également la production de LDL et le nombre de particules de LDL. » Texte original en anglais : "LIPITOR is a selective, competitive inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A to mevalonate, a precursor of sterols, including cholesterol. In animal models, LIPITOR lowers plasma cholesterol and lipoprotein levels by inhibiting HMG-CoA reductase and cholesterol synthesis in the liver and by increasing the number of hepatic LDL receptors on the cell surface to enhance uptake and catabolism of LDL; LIPITOR also reduces LDL production and the number of LDL particles." ([DailyMed: Lipitor (atorvastatin calcium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a60cc18b-0631-4cf0-b021-9f52224ece65), version du 2024-04-15 ; consulté le 2026-11-19). D'après les connaissances générales, l'atorvastatine appartient à la classe des statines, qui réduisent le cholestérol et ont aussi des effets anti-inflammatoires et immunomodulateurs.

Deux pistes ressortent. La première est métabolique : les statines traitent les dyslipidémies associées aux inhibiteurs de protéase et réduisent le risque cardiovasculaire chez les personnes vivant avec le VIH, qui présentent une inflammation résiduelle et un risque d'athérosclérose accru. La seconde est immunomodulatrice : les statines diminuent l'activation des monocytes/macrophages et l'inflammation systémique, ce qui pourrait concerner les troubles neurocognitifs associés au VIH. Des données précliniques chez la souris suggèrent aussi un effet sur la fibrose cardiaque.

Aucune donnée ne démontre un effet antiviral direct sur le VIH. La prédiction repose donc sur un bénéfice indirect (métabolique, cardiovasculaire, inflammatoire) et non sur un traitement de l'infection elle-même.

## Preuves d'essais cliniques

| Numéro d'essai | Phase | Statut | Inscription | Résultats principaux |
|---------|------|------|------|---------|
| [NCT00367458](https://clinicaltrials.gov/study/NCT00367458) | Phase 2 | Terminé | 24 | Essai randomisé contre placebo chez des patients VIH+ sans traitement antirétroviral, évaluant la charge virale et les marqueurs d'activation immunitaire |
| [NCT01766076](https://clinicaltrials.gov/study/NCT01766076) | Phase 3 | Terminé | 30 | Atorvastatine en appoint chez des patients faiblement répondeurs au traitement antirétroviral (activation immunitaire) |
| [NCT03037372](https://clinicaltrials.gov/study/NCT03037372) | Phase 3 | Inconnu | 320 | Équivalence atorvastatine/rosuvastatine sur l'activation immunitaire et l'inflammation sous traitement antirétroviral |
| [NCT02081638](https://clinicaltrials.gov/study/NCT02081638) | Phase 2 | Terminé | 53 | Statine versus aspirine chez des contrôleurs élites et patients VIH+ traités (inflammation, coagulation) |
| [NCT00663234](https://clinicaltrials.gov/study/NCT00663234) | Phase 1/2 | Arrêté | 28 | Sécurité et efficacité de l'atorvastatine sur l'élévation du LDL liée aux inhibiteurs de protéase chez l'enfant et l'adolescent |
| [NCT01600170](https://clinicaltrials.gov/study/NCT01600170) | Phase 4 | Terminé | 11 | Modulation de l'activation monocytes/macrophages pour les troubles neurocognitifs associés au VIH |
| [NCT01263938](https://clinicaltrials.gov/study/NCT01263938) | Phase 4 | Terminé | 5 | Étude pilote sur l'activation monocytaire sous traitement antirétroviral |
| [NCT00965185](https://clinicaltrials.gov/study/NCT00965185) | Non applicable | Terminé | 40 | Statine pour l'inflammation de la plaque et l'athérosclérose chez les patients VIH+ |
| [NCT00355251](https://clinicaltrials.gov/study/NCT00355251) | Phase 4 | Arrêté | 5 | Influence sur la réplication virale avant interruption du traitement ; inexploitable (5 patients) |
| [NCT00017758](https://clinicaltrials.gov/study/NCT00017758) | Phase 1 | Terminé | 56 | Interactions pharmacocinétiques avec éfavirenz et nelfinavir (gestion des interactions, pas d'efficacité) |

## Preuves de la littérature

| PMID | Année | Type | Revue | Résultats principaux |
|------|-----|------|------|---------|
| [26851703](https://pubmed.ncbi.nlm.nih.gov/26851703/) | 2016 | Méta-analyse | European Heart Journal | Efficacité et sécurité comparées des statines en prévention primaire chez les patients VIH+ (18 études, 736 patients) |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | Revue systématique | American Journal of Cardiology | Utilité des statines chez les patients infectés par le VIH, à risque cardiovasculaire accru |
| [37450602](https://pubmed.ncbi.nlm.nih.gov/37450602/) | 2023 | ECR ouvert | AIDS | Atorvastatine versus aspirine chez des contrôleurs élites et patients VIH+ traités, ciblant l'inflammation résiduelle |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | Essai randomisé ouvert | Current HIV Research | Rosuvastatine, pravastatine et atorvastatine dans l'hypercholestérolémie sous inhibiteurs de protéase (94 patients) |
| [29770749](https://pubmed.ncbi.nlm.nih.gov/29770749/) | 2018 | Cohorte | HIV Clinical Trials | Préservation de la fonction rénale sous rosuvastatine/atorvastatine chez des patients VIH+ avec maladie rénale chronique |
| [26658651](https://pubmed.ncbi.nlm.nih.gov/26658651/) | 2016 | Revue | Current Opinion in Infectious Diseases | Les statines pour améliorer les résultats cardiovasculaires dans le VIH traité |
| [29804227](https://pubmed.ncbi.nlm.nih.gov/29804227/) | 2018 | Revue | Current Infectious Disease Reports | Bénéfices et risques des statines chez la population infectée par le VIH |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | Revue | American Journal of Cardiovascular Drugs | Recommandations pour gérer les interactions entre statines et médicaments antirétroviraux |
| [41774493](https://pubmed.ncbi.nlm.nih.gov/41774493/) | 2026 | Préclinique (souris) | JCI Insight | L'atorvastatine limite la fibrose cardiaque induite par le VIH/les antirétroviraux en bloquant la signalisation plaquettaire du TGF-β1 |
| [31126301](https://pubmed.ncbi.nlm.nih.gov/31126301/) | 2019 | Cohorte/revue | AIDS Research and Therapy | Statines et aspirine en prévention cardiovasculaire chez les patients VIH+ |

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67059408 | ATORVASTATINE HCS 10 mg, comprimé pelliculé | Comprimé pelliculé | HCS (BELGIQUE) | Active |
| 63366057 | ATORVASTATINE SANDOZ 80 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 65168323 | ATORVASTATINE HCS 80 mg, comprimé pelliculé | Comprimé pelliculé | HCS (BELGIQUE) | Active |
| 64176801 | ATORVASTATINE HCS 20 mg, comprimé pelliculé | Comprimé pelliculé | HCS (BELGIQUE) | Active |
| 66331392 | ATORVASTATINE TEVA SANTE 20 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 60007437 | ATORVASTATINE TEVA SANTE 40 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 69780531 | ATORVASTATINE TEVA SANTE 80 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 62738704 | ATORVASTATINE ZYDUS FRANCE 80 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 66279287 | ATORVASTATINE TEVA SANTE 10 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 69110520 | ATORVASTATINE ZYDUS FRANCE 10 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 68722475 | ATORVASTATINE ZYDUS FRANCE 40 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 62864852 | ATORVASTATINE ZYDUS FRANCE 20 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 65149821 | ATORVASTATINE HCS 40 mg, comprimé pelliculé | Comprimé pelliculé | HCS (BELGIQUE) | Active |
| 61411404 | ATORVASTATINE ACCORD 10 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Abrogée |
| 62615406 | ATORVASTATINE ACCORD 80 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Abrogée |
| 66328243 | TAHOR 10 mg, comprimé pelliculé | Comprimé pelliculé | PHARMA LAB | Abrogée |
| 66456143 | ATORVASTATINE ACCORD 40 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Abrogée |
| 68125932 | ATORVASTATINE ACCORD 20 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-atorvastatin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ATORVASTATINE ZYDUS FRANCE 80 mg, comprimé pelliculé (code CIS 62738704), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Hypercholestérolémie
> ATORVASTATINE ZYDUS FRANCE est indiqué en complément d’un régime pour réduire les taux élevés de cholestérol total (Chol-T), de LDL-cholestérol (LDL-C), d’apolipoprotéine B et de triglycérides chez les adultes, adolescents et enfants âgés de 10 ans ou plus présentant une hypercholestérolémie primaire incluant l’hypercholestérolémie familiale (hétérozygote) ou les hyperlipidémies mixtes (correspondant aux types IIa et IIb de la classification de Fredrickson), lorsque la réponse à un régime ou à d’autres traitements non pharmacologiques n’est pas suffisante.

Source : [ATORVASTATINE ZYDUS FRANCE 80 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62738704/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62738704 ; date d'AMM : 2011-02-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-atorvastatin-1 -->

## Considérations de sécurité

- **Contre-indications à vérifier (données de pharmacovigilance non issues de la notice)** : insuffisance hépatique et maladies du foie, maladie rénale, maladies de la vésicule biliaire, hypothyroïdie, myopathies et maladies musculaires, rhabdomyolyse, paralysie périodique familiale, troubles hypotensifs, abus de substances.
- **Interactions médicamenteuses** : 301 interactions recensées. Parmi les principales :
  - **Majeure** : clarithromycine.
  - **Modérées** : aprépitant, oméprazole et autres inhibiteurs de la pompe à protons (ésoméprazole, lansoprazole, pantoprazole), cimétidine, clotrimazole, miconazole, dexaméthasone, métronidazole, naltrexone, éliglustat, éluxadoline, pectine, rosuvastatine, simvastatine.
  - **Mineures** : hydroxyde d'aluminium, hydroxyde de magnésium, liraglutide.
- **Point spécifique au VIH** : l'atorvastatine est un substrat du CYP3A4. Les interactions avec les inhibiteurs de protéase potentialisés et certains autres antirétroviraux imposent une limitation des doses.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées ; veuillez consulter la notice.

## Conclusion et prochaines étapes

**Décision : Proceed with Guardrails**

**Justification :**
Plusieurs essais de phases 2 à 4 et des revues systématiques soutiennent un intérêt de l'atorvastatine chez les personnes vivant avec le VIH, surtout pour le risque cardiovasculaire et l'inflammation. En revanche, aucun effet antiviral n'est démontré, les essais sont petits et plusieurs ont été arrêtés. L'exploration doit donc rester prudente et centrée sur ces objectifs.

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications de la notice officielle (ANSM)
- Les données détaillées sur le mécanisme d'action
- Des essais contrôlés de plus grande taille sur l'inflammation et les événements cardiovasculaires chez les personnes vivant avec le VIH
- Un plan de gestion des interactions avec les antirétroviraux (inhibiteurs de protéase potentialisés notamment) et des limites de dose

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Lipitor (atorvastatin calcium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a60cc18b-0631-4cf0-b021-9f52224ece65) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ATORVASTATINE ZYDUS FRANCE 80 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [ATORVASTATINE ZYDUS FRANCE 80 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62738704/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

