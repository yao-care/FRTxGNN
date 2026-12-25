---
layout: default
title: Propranolol
parent: Prédiction du modèle uniquement (L5)
nav_order: 637
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "PROPRANOLOL"
predicted_indications: ["distal myopathy, Tateyama type", "congenital myopathy with excess of thin filaments", "chondroma", "cirrhotic cardiomyopathy"]
description: "Propranolol : nouvelle indication prédite, Myopathie distale de type Tateyama (distal myopathy, Tateyama type) (niveau de preuve L5). En France, AMM dans la BDPM : 10 (valides : 10)"
---

# Propranolol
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

## Propranolol: Myopathie distale de type Tateyama (distal myopathy, Tateyama type)
{: .text-alpha }

## Résumé en Une Phrase

Le propranolol est un bêtabloquant non sélectif, utilisé à l'origine pour traiter l'hypertension artérielle, les troubles du rythme et la cardiomyopathie hypertrophique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **myopathie distale de type Tateyama** (score de 0,9940), mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette prédiction.
Les indications suivantes du classement disposent de peu de données : la **cardiomyopathie cirrhotique** (3 publications) et la **cardiomyopathie** en général (20 publications, surtout sur la cardiomyopathie hypertrophique, déjà une indication connue).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Myopathie distale de type Tateyama (distal myopathy, Tateyama type) |
| Score de Prédiction TxGNN | 0.9940 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 10 sur 10) |
| Nombre d'AMM | 10 (valides : 10) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Propranolol (traduction non officielle) : « Le mécanisme de l'effet antihypertenseur du propranolol n'a pas été établi. Parmi les facteurs qui contribuent à l'action antihypertensive figurent : la diminution du débit cardiaque, l'inhibition de la libération de rénine par les reins et la diminution du tonus sympathique efférent issu des centres vasomoteurs cérébraux. » Texte original en anglais : "The mechanism of the antihypertensive effect of propranolol has not been established. Among factors that contribute to the antihypertensive action are: decreased cardiac output, inhibition of renin release by the kidneys, and diminution of tonic sympathetic nerve outflow from vasomotor centers in the brain." ([DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade), version du 2026-08-27 ; consulté le 2026-11-19). Sur la base des informations connues, le propranolol est un bêtabloquant non sélectif (non cardiosélectif), sans activité sympathomimétique intrinsèque, dont l'efficacité a été établie dans l'hypertension, les arythmies et la cardiomyopathie hypertrophique, par réduction de la fréquence cardiaque, de la contractilité et de la consommation d'oxygène du myocarde.

Pour la myopathie distale de type Tateyama, **aucun lien mécanistique n'est soutenu par les données compilées**. Cette maladie musculaire rare n'a pas de relation évidente avec le blocage bêta-adrénergique. Le score élevé du modèle reste donc une sortie algorithmique, sans étude de soutien. À noter aussi que le graphe de connaissances signale des maladies musculaires (myopathie, maladie du muscle squelettique) parmi les contre-indications du propranolol, ce qui appelle à la prudence.

Parmi les autres prédictions, deux présentent un lien plus plausible :
- **Cardiomyopathie cirrhotique** (score 0,9912) : le propranolol est largement utilisé dans la cirrhose pour l'hypertension portale. Une publication de 2024 suggère qu'il pourrait corriger l'allongement de l'intervalle QT. D'autres travaux indiquent toutefois des effets cardiovasculaires atténués et une possible altération de la fonction circulatoire et rénale en cas d'ascite réfractaire. Le rapport bénéfice/risque est donc incertain.
- **Cardiomyopathie** (score 0,9912) : les études concernent surtout la cardiomyopathie hypertrophique, déjà couverte par l'usage établi, donc l'apport pour de nouveaux sous-types est indirect.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la myopathie distale de type Tateyama.

À titre indicatif, voici les publications les plus pertinentes pour les autres indications prédites (la nature exacte des études n'est pas vérifiable à partir des seuls titres et résumés fournis) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [38738176](https://pubmed.ncbi.nlm.nih.gov/38738176/) | 2024 | Étude clinique (type non précisé) | Front Pharmacol | Le propranolol pourrait corriger l'allongement de l'intervalle QT chez les patients cirrhotiques (cardiomyopathie cirrhotique) |
| [35763518](https://pubmed.ncbi.nlm.nih.gov/35763518/) | 2022 | Étude clinique ou revue | PLoS One | Effets cardiovasculaires atténués des bêtabloquants selon la gravité de la cirrhose, évalués par perfusion de propranolol |
| [32446716](https://pubmed.ncbi.nlm.nih.gov/32446716/) | 2020 | Étude clinique | J Hepatol | Les bêtabloquants non sélectifs altèrent l'homéostasie circulatoire et la fonction rénale en cas d'ascite réfractaire |
| [6686544](https://pubmed.ncbi.nlm.nih.gov/6686544/) | 1983 | Étude de physiologie clinique | Eur Heart J | Effets du propranolol et du vérapamil sur la rigidité diastolique dans la cardiomyopathie hypertrophique |
| [7191199](https://pubmed.ncbi.nlm.nih.gov/7191199/) | 1980 | Étude clinique | Am J Cardiol | Propranolol et arythmie dans la cardiomyopathie hypertrophique |
| [7200796](https://pubmed.ncbi.nlm.nih.gov/7200796/) | 1982 | Étude hémodynamique | Br Heart J | Effets hémodynamiques de la nifédipine et du propranolol, seuls ou combinés, dans la cardiomyopathie hypertrophique obstructive (12 patients) |
| [28431779](https://pubmed.ncbi.nlm.nih.gov/28431779/) | 2017 | Monographie | Profiles Drug Subst Excip Relat Methodol | Monographie du propranolol : usages, propriétés pharmacologiques |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65667550 | PROPRANOLOL TEVA L P 80 mg, gélule à libération prolongée | Gélule à libération prolongée | TEVA SANTE | Active |
| 66415335 | PROPRANOLOL EG 40 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 63077978 | PROPRANOLOL TEVA L P 160 mg, gélule à libération prolongée | Gélule à libération prolongée | TEVA SANTE | Active |
| 62403136 | PROPRANOLOL ACETLAB 5 mg/5 mL, solution injectable | Solution injectable | MITEM PHARMA | Active |
| 62914611 | KARNODYL 5 mg/5 ml, solution injectable en ampoule | Solution injectable | EFISCIENS (MALTE) | Active |
| 63003440 | PROPRANOLOL ARROW 40 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ARROW GENERIQUES | Active |
| 63558075 | HEMANGIOL 3,75 mg/ml, solution buvable | Solution buvable | PIERRE FABRE MEDICAMENT | Active |
| 65135519 | PROPRANOLOL ACCORD 40 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 67122698 | PROPRANOLOL BIOGARAN 40 mg, comprimé sécable | Comprimé sécable | BIOGARAN | Active |
| 67954061 | PROPRANOLOL TEVA 40 mg, comprimé sécable | Comprimé sécable | TEVA SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-propranolol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PROPRANOLOL ACETLAB 5 mg/5 mL, solution injectable (code CIS 62403136), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement d'urgence sous contrôle ECG de différentes formes de tachycardies sympathico-dépendantes : tachycardies sinusales et jonctionnelles, tachycardie de la fibrillation et du flutter auriculaire, certaines tachycardies d'origine ventriculaire.
> · Traitement de certains troubles du rythme : supraventriculaires (tachycardies, flutters et fibrillations auriculaires, tachycardies jonctionnelles) ou ventriculaires (extrasystolie ventriculaire, tachycardies ventriculaires).

Source : [PROPRANOLOL ACETLAB 5 mg/5 mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62403136/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62403136 ; date d'AMM : 2018-01-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-propranolol-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : bronchite, maladie rénale, maladie hépatique, maladie de la vésicule biliaire, pancréatite, diabète et acidocétose diabétique, lupus érythémateux systémique, myopathie et maladies musculaires, myasthénie, paralysie périodique familiale, goutte, hyperparathyroïdie, hypercalcémie, anurie, encéphalopathie hépatique, troubles anxieux, entre autres.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Majeure : épinéphrine.
  - Modérées : corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), anticholinergiques (atropine, hyoscyamine, méthscopolamine), bupropion, morphine, lorcasérine, canagliflozine, chlorpropamide, cimétidine, sels de calcium.
  - Mineures : acide ascorbique, acide acétylsalicylique, oxyde de magnésium.

Les mises en garde et contre-indications issues de la notice officielle ne sont pas disponibles : veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la myopathie distale de type Tateyama repose uniquement sur le modèle (niveau L5), sans essai ni publication, sans lien mécanistique plausible, et avec des maladies musculaires signalées parmi les contre-indications du propranolol. Le médicament est commercialisé en France, avec des AMM valides (statut des AMM : voir l'Aperçu rapide).

<!-- review:begin fr-lic-20261124-propranolol-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « avec 3 AMM valides sur 3. » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-propranolol-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données de sécurité de la notice officielle (ANSM), actuellement bloquantes pour le dépistage de sécurité.
- Les données détaillées sur le mécanisme d'action (DrugBank).
- Une justification biologique reliant le blocage bêta-adrénergique à la myopathie distale de type Tateyama, ou des données précliniques.
- Pour la cardiomyopathie cirrhotique, qui est la piste la plus étayée (question de recherche, niveau L4), des études contrôlées précisant le rapport bénéfice/risque selon la gravité de la cirrhose.
- Une clarification du statut commercial en France.

<!-- review:begin fr-lic-20261106-propranolol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une clarification du statut commercial en France, puisque seules des AMM annulées sont recensées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-propranolol-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « puisque seules des AMM annulées sont recensées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PROPRANOLOL ACETLAB 5 mg/5 mL, solution injectable est citée | Section sourcée ajoutée | [PROPRANOLOL ACETLAB 5 mg/5 mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62403136/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

