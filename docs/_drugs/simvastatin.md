---
layout: default
title: Simvastatin
parent: Prédiction du modèle uniquement (L5)
nav_order: 706
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "simvastatin"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Simvastatin : nouvelle indication prédite, Brain stem infarction (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Simvastatin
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

## Simvastatin: Brain stem infarction
{: .text-alpha }

## Résumé en Une Phrase

La simvastatine est une statine, initialement utilisée pour traiter les dyslipidémies (hypertriglycéridémie, hyperlipoprotéinémie, hypercholestérolémie familiale homozygote) et pour la prévention des maladies athéroscléreuses et cérébrovasculaires.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**hypercholestérolémie familiale**, avec **8 essais cliniques** et **19 publications** soutenant actuellement cette direction.
Il s'agit toutefois d'une indication déjà proche de ses usages d'origine : l'hypercholestérolémie familiale homozygote figure déjà parmi les indications initiales, ce qui relève davantage d'un usage conforme que d'un véritable repositionnement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Brain stem infarction |
| Score de Prédiction TxGNN | 0.9941 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Simvastatin (traduction non officielle) : « La simvastatine est une prodrogue qui est hydrolysée, après administration, en sa forme active β-hydroxyacide, l’acide de simvastatine. L’acide de simvastatine et ses métabolites sont des inhibiteurs de l’HMG-CoA réductase, l’enzyme limitante qui convertit l’HMG-CoA en mévalonate, un précurseur du cholestérol. » Texte original en anglais : "Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9), version du 2025-03-28 ; consulté le 2026-11-19). Sur la base des informations connues, la simvastatine fait partie de la classe des inhibiteurs de l'HMG-CoA réductase (statines). Son efficacité dans l'abaissement du cholestérol est établie, et mécanistiquement elle est applicable à l'hypercholestérolémie familiale.

En inhibant l'HMG-CoA réductase, la simvastatine réduit la synthèse hépatique de cholestérol et augmente l'expression des récepteurs des LDL, ce qui abaisse le LDL-cholestérol. Dans l'hypercholestérolémie familiale hétérozygote, la fonction résiduelle des récepteurs aux LDL permet une réponse aux statines. Dans la forme homozygote, la réponse est limitée, car l'activité des récepteurs est très faible ou nulle.

L'hypercholestérolémie familiale partage donc presque entièrement sa physiopathologie avec les indications lipidiques d'origine. La prédiction est cohérente, mais elle confirme surtout un usage déjà établi plutôt qu'une nouvelle piste thérapeutique.

---

## Preuves d'Essais Cliniques

Les essais ci-dessous sont classés par pertinence. Dans la majorité des cas, la simvastatine est un traitement de fond ou un composant d'une association, et non le médicament évalué seul.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) | Phase 3 | Terminé | 720 | ENHANCE : ézétimibe + simvastatine à forte dose vs simvastatine seule sur la progression de l'athérosclérose carotidienne dans l'HF hétérozygote |
| [NCT00129402](https://clinicaltrials.gov/study/NCT00129402) | Phase 3 | Terminé | 248 | Ézétimibe associé à la simvastatine chez des adolescents (10-17 ans) avec HF hétérozygote |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | Terminé | 50 | Ézétimibe ajouté à l'atorvastatine ou à la simvastatine dans l'HF homozygote (efficacité et sécurité) |
| [NCT03885921](https://clinicaltrials.gov/study/NCT03885921) | Phase 3 | Terminé | 44 | Extension ouverte de sécurité à long terme (24 mois) de l'ézétimibe avec atorvastatine ou simvastatine dans l'HF homozygote |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | Terminé | 442 | Effets rénaux de la rosuvastatine et de la simvastatine sur 6 semaines dans les dyslipidémies de type IIa/IIb, dont l'HF hétérozygote |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | Terminé | 249 | Alirocumab vs placebo dans l'HF hétérozygote insuffisamment contrôlée (simvastatine probablement en traitement de fond) |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | Terminé | 153 | Alirocumab chez l'enfant et l'adolescent avec HF hétérozygote (indirect) |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | Phase 2 | Terminé | 527 | LY3015014 en recherche de dose dans l'hypercholestérolémie primaire (indirect) |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Phase 3 | Terminé | 18 | Alirocumab chez l'enfant et l'adolescent avec HF homozygote (faible pertinence) |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [11383320](https://pubmed.ncbi.nlm.nih.gov/11383320/) | 2001 | ECR | Nutr Metab Cardiovasc Dis | Comparaison atorvastatine vs simvastatine dans l'HF hétérozygote : atteinte des objectifs de LDL-C et effets sur le fibrinogène |
| [18376000](https://pubmed.ncbi.nlm.nih.gov/18376000/) | 2008 | Essai clinique (ENHANCE) | N Engl J Med | Simvastatine avec ou sans ézétimibe dans l'HF, avec évaluation de la progression de l'athérosclérose |
| [28685504](https://pubmed.ncbi.nlm.nih.gov/28685504/) | 2017 | Revue systématique | Cochrane Database Syst Rev | Statines chez l'enfant avec HF |
| [31696945](https://pubmed.ncbi.nlm.nih.gov/31696945/) | 2019 | Revue systématique | Cochrane Database Syst Rev | Statines chez l'enfant avec HF (mise à jour) |
| [12908847](https://pubmed.ncbi.nlm.nih.gov/12908847/) | 2003 | Revue | Drug Safety | Bénéfices et risques de la simvastatine dans l'HF |
| [15794711](https://pubmed.ncbi.nlm.nih.gov/15794711/) | 2005 | Revue | Expert Opin Drug Saf | Évaluation bénéfices/risques de la simvastatine dans l'HF |
| [41824590](https://pubmed.ncbi.nlm.nih.gov/41824590/) | 2026 | Recommandations | J Am Coll Cardiol | Recommandations ACC/AHA 2026 sur la prise en charge des dyslipidémies |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Recommandations | Endocr Pract | Recommandations AACE/ACE sur les dyslipidémies et la prévention cardiovasculaire |
| [35629051](https://pubmed.ncbi.nlm.nih.gov/35629051/) | 2022 | Étude transversale | J Clin Med | Immunité cellulaire chez des enfants avec HF traités par simvastatine 10 mg |
| [18638604](https://pubmed.ncbi.nlm.nih.gov/18638604/) | 2008 | Commentaire | Am J Cardiol | Analyse critique de l'essai ENHANCE et de son critère de substitution |

---

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67364616 | SIMVASTATINE BIOGARAN 10 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 69094525 | SIMVASTATINE BIOGARAN 20 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | BIOGARAN | Active |
| 66399710 | SIMVASTATINE EG 40 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 69795857 | SIMVASTATINE ARROW LAB 10 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 64607301 | ZOCOR 40 mg, comprimé pelliculé | Comprimé pelliculé | ORGANON FRANCE | Active |
| 69646557 | SIMVASTATINE CRISTERS PHARMA 40 mg, comprimé pelliculé | Comprimé pelliculé | SUN PHARMA FRANCE | Active |
| 60834807 | SIMVASTATINE ACCORD HEALTHCARE 40 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 60583269 | SIMVASTATINE ALMUS 40 mg, comprimé pelliculé | Comprimé pelliculé | ALMUS FRANCE | Active |
| 67037301 | ZOCOR 20 mg, comprimé pelliculé | Comprimé pelliculé | ORGANON FRANCE | Active |
| 61275694 | SIMVASTATINE SANDOZ 20 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 62039768 | SIMVASTATINE ALMUS 20 mg, comprimé pelliculé | Comprimé pelliculé | ALMUS FRANCE | Active |
| 65475176 | SIMVASTATINE EG 10 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61141019 | SIMVASTATINE EVOLUGEN 40 mg, comprimé pelliculé | Comprimé pelliculé | EVOLUPHARM | Active |
| 65080738 | SIMVASTATINE ZENTIVA 20 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZENTIVA FRANCE | Active |
| 61411685 | SIMVASTATINE TEVA 20 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | TEVA SANTE | Active |
| 61510021 | SIMVASTATINE ZYDUS FRANCE 10 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZYDUS FRANCE | Active |
| 69095463 | SIMVASTATINE CRISTERS 10 mg, comprimé pelliculé | Comprimé pelliculé | SUN PHARMA FRANCE | Active |
| 66351224 | SIMVASTATINE ZENTIVA 40 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZENTIVA FRANCE | Active |
| 67711814 | SIMVASTATINE SANDOZ 40 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 67709496 | SIMVASTATINE TEVA 10 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | TEVA SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-simvastatin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SIMVASTATINE ALMUS 40 mg, comprimé pelliculé (code CIS 60583269), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Hypercholestérolémies
> Traitement des hypercholestérolémies primaires ou des dyslipidémies mixtes, en complément du régime, lorsque la réponse au régime et aux autres traitements non pharmacologiques (par exemple, exercice physique, perte de poids) s'avère insuffisante.

Source : [SIMVASTATINE ALMUS 40 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60583269/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60583269 ; date d'AMM : 2005-12-13 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-simvastatin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : pancréatite, maladie du foie, maladie de la vésicule biliaire, thrombopénie, hyperglycémie, diabète et acidocétose diabétique, ulcère gastroduodénal, myopathie et maladies musculaires du squelette, rhabdomyolyse, paralysie périodique familiale, hypotension, goutte, trouble de la coagulation, syndrome coronarien aigu, maladie coronarienne et infarctus du myocarde, hémoglobinopathie, hypophosphatémie, abus ou dépendance à des substances.
- **Interactions médicamenteuses** : 696 interactions sont recensées. Parmi celles listées, les interactions de niveau **majeur** concernent l'**amiodarone**, l'**amlodipine** et le **fénofibrate**. Plusieurs interactions de niveau modéré sont également signalées (ex. : zidovudine, paclitaxel, nifédipine, adalimumab, éthanol, oméprazole, aprépitant).
- **Contexte VIH** : les inhibiteurs de protéase et certains autres antirétroviraux inhibent fortement le CYP3A4 et augmentent l'exposition à la simvastatine, ce qui accroît le risque de myopathie et de rhabdomyolyse. La simvastatine est généralement contre-indiquée avec les inhibiteurs de protéase boostés et le cobicistat.

Les mises en garde et contre-indications issues de la notice française n'ont pas pu être obtenues. Veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais de phase 3 (dont ENHANCE et l'essai chez l'adolescent) et des revues systématiques soutiennent l'usage de la simvastatine dans l'hypercholestérolémie familiale.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (ANSM) pour les mises en garde et contre-indications, ce qui bloque actuellement le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Mettre en place des garde-fous sur les interactions majeures (amiodarone, amlodipine, fénofibrate, antirétroviraux boostés) et sur le risque musculaire

**Autres indications prédites (à titre indicatif) :**
- **VIH** (score 0,9922, L3) : le contexte pertinent est la prise en charge de la dyslipidémie associée au VIH et aux antirétroviraux, non le traitement de l'infection ; les essais de phase 1 sont des études d'interaction. Une étude in vitro n'a détecté aucune activité anti-VIH des statines. Il s'agit d'une question de recherche, avec un risque élevé d'interactions.
- **Infarctus du tronc cérébral, déficit en CETP, hypercholestérolémie par déficit en cholestérol 7α-hydroxylase, amyloïdose ABri, trouble neurodéveloppemental rare** (L5) : prédictions du modèle sans essai ni littérature à l'appui ; décision Hold.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SIMVASTATINE ALMUS 40 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [SIMVASTATINE ALMUS 40 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60583269/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

