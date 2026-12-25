---
layout: default
title: Rosuvastatin
parent: Prédiction du modèle uniquement (L5)
nav_order: 681
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
description: "Rosuvastatin : nouvelle indication prédite, Cholesterol-ester transfer protein deficiency (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Rosuvastatin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Rosuvastatin: Cholesterol-ester transfer protein deficiency
{: .text-alpha }

## Résumé en Une Phrase

La rosuvastatine est une statine, initialement utilisée pour traiter les dyslipidémies (hypertriglycéridémie, hyperlipoprotéinémie, hypercholestérolémie familiale homozygote) et pour prévenir les complications athéroscléreuses, dont l'accident vasculaire cérébral.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**hypercholestérolémie familiale** (classée en 2e position des prédictions), avec **12 essais cliniques** et **12 publications** recensés dans les données compilées pour ce report.
Il s'agit toutefois d'une indication très proche de l'indication d'origine : l'évaluation relève davantage de la confirmation que d'un repositionnement au sens strict.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Cholesterol-ester transfer protein deficiency |
| Score de Prédiction TxGNN | 0.9954 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Proceed with Guardrails |

> **Remarque** : la première prédiction du classement (déficit en protéine de transfert des esters de cholestérol, score 0,9954) ne repose sur aucun essai ni publication (niveau L5, Hold). L'hypercholestérolémie familiale, deuxième du classement avec un score quasi identique, est retenue ici car c'est la première prédiction réellement documentée.

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Rosuvastatin (traduction non officielle) : « CRESTOR est un inhibiteur de l’HMG‑CoA réductase, l’enzyme limitante qui convertit le 3‑hydroxy‑3‑méthylglutaryl coenzyme A en mévalonate, un précurseur du cholestérol. » Texte original en anglais : "CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol." ([DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee), version du 2026-09-23 ; consulté le 2026-11-19). Sur la base des informations connues, la rosuvastatine fait partie de la classe des statines (inhibiteurs de l'HMG-CoA réductase). En bloquant la synthèse hépatique du cholestérol, elle augmente l'expression des récepteurs hépatiques des LDL et abaisse le LDL-cholestérol.

L'hypercholestérolémie familiale résulte le plus souvent d'un déficit fonctionnel du récepteur des LDL. Le mécanisme de la statine est donc directement pertinent. La forme homozygote figure déjà parmi les indications d'origine du médicament, ce qui explique le score très élevé du modèle.

Cette prédiction est donc plausible, mais elle est surtout proche d'une indication déjà établie. Pour la forme hétérozygote et pour les enfants, les essais disponibles apportent des preuves directes.

---

## Preuves d'Essais Cliniques

Sélection des essais les plus pertinents pour l'hypercholestérolémie familiale (13 essais recensés, dont 10 présentés ici) :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02226198](https://clinicaltrials.gov/study/NCT02226198) | Phase 3 | Terminé | 20 | Étude croisée randomisée en double aveugle contre placebo de la rosuvastatine chez l'enfant et l'adolescent (6 à <18 ans) atteints d'HF homozygote |
| [NCT02434497](https://clinicaltrials.gov/study/NCT02434497) | Phase 3 | Terminé | 9 | Extension ouverte à long terme évaluant la sécurité chez l'enfant atteint d'HF homozygote ; effectif très limité |
| [NCT01078675](https://clinicaltrials.gov/study/NCT01078675) | Phase 3 | Terminé | 315 | Étude ouverte de 2 ans sur l'efficacité et la sécurité de la rosuvastatine chez l'enfant et l'adolescent atteints d'HF |
| [NCT00355615](https://clinicaltrials.gov/study/NCT00355615) | Phase 3b | Terminé | 173 | Étude de 12 semaines en double aveugle contre placebo, puis 40 semaines ouvertes, chez des enfants de 10 à 17 ans atteints d'HF hétérozygote |
| [NCT00654602](https://clinicaltrials.gov/study/NCT00654602) | Phase 3b | Terminé | 1500 | Étude ouverte non comparative de 48 semaines dans les dyslipidémies de type IIa/IIb, y compris l'HF hétérozygote |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3b | Terminé | 442 | Étude randomisée ouverte de 6 semaines comparant les effets rénaux de la rosuvastatine et de la simvastatine |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | Terminé | 249 | Alirocumab versus placebo dans l'HF hétérozygote insuffisamment contrôlée sous traitement hypolipémiant (la rosuvastatine n'est pas le produit étudié) |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | Terminé | 153 | Alirocumab chez l'enfant atteint d'HF hétérozygote, sous statine stable ; rôle exact de la rosuvastatine non précisé |
| [NCT02748057](https://clinicaltrials.gov/study/NCT02748057) | Phase 3 | Terminé | 135 | Sécurité à long terme de l'association ézétimibe + rosuvastatine chez des patients japonais hypercholestérolémiques |
| [NCT07474649](https://clinicaltrials.gov/study/NCT07474649) | Phase 3 | Pas encore en recrutement | 103 | Triple association acide bempédoïque/ézétimibe/statine de forte intensité ; la rosuvastatine est un traitement de fond, sans résultats |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [20223367](https://pubmed.ncbi.nlm.nih.gov/20223367/) | 2010 | ECR | J Am Coll Cardiol | Efficacité et sécurité de la rosuvastatine chez l'enfant atteint d'HF |
| [28838366](https://pubmed.ncbi.nlm.nih.gov/28838366/) | 2017 | Cohorte | J Am Coll Cardiol | Efficacité de la rosuvastatine chez l'enfant atteint d'HF homozygote et lien avec les mutations génétiques sous-jacentes |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Recommandations | Endocr Pract | Recommandations AACE/ACE pour la prise en charge des dyslipidémies et la prévention cardiovasculaire |
| [12269853](https://pubmed.ncbi.nlm.nih.gov/12269853/) | 2002 | Revue | Drugs | Profil de la rosuvastatine : supériorité sur l'atorvastatine, la simvastatine et la pravastatine sur le profil lipidique, faible propension aux interactions |
| [15531000](https://pubmed.ncbi.nlm.nih.gov/15531000/) | 2004 | Revue | Clin Ther | Place de la rosuvastatine dans la prise en charge de l'hyperlipidémie, y compris l'HF homozygote |
| [26387811](https://pubmed.ncbi.nlm.nih.gov/26387811/) | 2016 | Modélisation pharmacocinétique | Eur J Clin Pharmacol | Pharmacocinétique de population de la rosuvastatine chez l'enfant atteint d'HF hétérozygote |
| [36928267](https://pubmed.ncbi.nlm.nih.gov/36928267/) | 2023 | Données en vie réelle | J Atheroscler Thromb | Taux d'atteinte des cibles de LDL-C chez des patients à haut risque au Japon |
| [40254247](https://pubmed.ncbi.nlm.nih.gov/40254247/) | 2025 | Étude mécanistique | Toxicology | Myotoxicité des statines lipophiles et hydrophiles sur des cellules musculaires dérivées de patients atteints d'HF |
| [20531065](https://pubmed.ncbi.nlm.nih.gov/20531065/) | 2010 | Rapport de cas | South Med J | Thrombopénie sévère induite par la rosuvastatine (complication rare) |
| [42137960](https://pubmed.ncbi.nlm.nih.gov/42137960/) | 2026 | Essai de phase 1 | Circulation | Laroprovstat, inhibiteur oral de PCSK9 (autre molécule, contexte thérapeutique) |

---

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné dans les données compilées.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61543911 | ROSUVASTATINE BGR 20 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 64675900 | ROSUVASTATINE CRISTERS 10 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 61062358 | ROSUVASTATINE EVOLUGEN 20 mg, comprimé pelliculé | Comprimé pelliculé | EVOLUPHARM | Active |
| 65148032 | ROSUVASTATINE CRISTERS 20 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 65227063 | ROSUVASTATINE EG 10 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67190208 | ROSUVASTATINE EVOLUGEN PHARMA 5 mg, comprimé pelliculé | Comprimé pelliculé | EVOLUPHARM | Active |
| 64435410 | ROSUVASTATINE SANDOZ 5 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 61306595 | ROSUVASTATINE ARROW 5 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 67316347 | ROSUVASTATINE ALMUS 20 mg, comprimé pelliculé | Comprimé pelliculé | ALMUS FRANCE | Active |
| 63131995 | ROSUVASTATINE ALMUS 5 mg, comprimé pelliculé | Comprimé pelliculé | ALMUS FRANCE | Active |
| 60173715 | ZELFUSOR 20 mg, gélule | Gélule | SUN PHARMACEUTICAL INDUSTRIES EUROPE (PAYS BAS) | Active |
| 63020824 | ROSUVASTATINE VIATRIS 5 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 67273757 | CRESTOR 20 mg, comprimé pelliculé | Comprimé pelliculé | LABORATOIRES GRUNENTHAL | Active |
| 67741362 | ROSUVASTATINE ACCORD 20 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 64048673 | ROSUVASTATINE EVOLUGEN PHARMA 20 mg, comprimé pelliculé | Comprimé pelliculé | EVOLUPHARM | Active |
| 61892457 | ROSUVASTATINE KRKA 10 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 69381938 | ROSUVASTATINE ACCORD 5 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 64711296 | ROSUVASTATINE ZENTIVA 20 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 66994081 | ROSUVASTATINE ZYDUS FRANCE 10 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 65737881 | ROSUVASTATINE VIATRIS 20 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-rosuvastatin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ROSUVASTATINE EVOLUGEN 20 mg, comprimé pelliculé (code CIS 61062358), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement des hypercholestérolémies
> Adultes, adolescents et enfants âgés de 6 ans ou plus avec hypercholestérolémies pures (type IIa incluant les hypercholestérolémies familiales hétérozygotes) ou dyslipidémies mixtes (type IIb) en complément d’un régime lorsque la réponse au régime et aux autres traitements non pharmacologiques (exercice, perte de poids) n’est pas suffisante.

Source : [ROSUVASTATINE EVOLUGEN 20 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61062358/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61062358 ; date d'AMM : 2017-07-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-rosuvastatin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie du foie, maladie de la vésicule biliaire, hypothyroïdie (dont myxœdème et hypothyroïdie congénitale), myopathie et maladies musculaires, paralysie périodique familiale, abus de substances/dépendance, rhabdomyolyse, fasciite nodulaire, traumatisme, protéinurie.
- **Interactions médicamenteuses** : 524 interactions recensées. Parmi celles présentées :
  - **Majeures** : fénofibrate, atazanavir.
  - **Modérées** : amiodarone, atorvastatine, ézétimibe, acide bempédoïque, paclitaxel, alpélisib, apalutamide, éthanol, zidovudine, adalimumab, auranofine, entre autres.
  - **Mineures** : lévonorgestrel, noréthistérone, désogestrel.
- **Signal de sécurité rapporté dans la littérature** : un cas de thrombopénie sévère sous rosuvastatine (PMID 20531065).

Les mises en garde et contre-indications issues de la notice de l'ANSM ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais de phase 3 terminés (dont des essais randomisés contre placebo chez l'enfant) et un essai randomisé publié soutiennent l'efficacité et la tolérance de la rosuvastatine dans l'hypercholestérolémie familiale. Le niveau de preuve est L1.
- L'indication est quasi identique à l'indication d'origine : il s'agit d'une confirmation plus que d'un repositionnement. Les autres prédictions à fort score sans preuve (déficit en CETP, déficit en lipase hépatique, amylose ABri, trouble neurodéveloppemental rare) restent en « Hold ».

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données de sécurité de la notice ANSM (mises en garde, contre-indications), actuellement manquantes et bloquantes pour le criblage de sécurité.
- Les données détaillées sur le mécanisme d'action.
- La vérification de la disponibilité réelle des produits.
- Un plan de surveillance : CPK, transaminases, fonction rénale, gestion des interactions (notamment fénofibrate et atazanavir), et posologie adaptée à l'enfant.

<!-- review:begin fr-lic-20261106-rosuvastatin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La vérification de la disponibilité réelle des produits, les 20 AMM étant toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-rosuvastatin-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « les 20 AMM étant toutes annulées » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ROSUVASTATINE EVOLUGEN 20 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [ROSUVASTATINE EVOLUGEN 20 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61062358/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

