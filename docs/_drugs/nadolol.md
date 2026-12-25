---
layout: default
title: Nadolol
parent: Prédiction du modèle uniquement (L5)
nav_order: 521
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "NADOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Nadolol : nouvelle indication prédite, Malignant hypertensive renal disease (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Nadolol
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

## Nadolol: Malignant hypertensive renal disease
{: .text-alpha }

## Résumé en Une Phrase

Le nadolol est un bêta-bloquant non sélectif, initialement utilisé pour le traitement de l'hypertension artérielle.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypertension rénovasculaire maligne**,
mais **aucun essai clinique** et **aucune publication** spécifique ne soutiennent actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Malignant hypertensive renal disease |
| Score de Prédiction TxGNN | 0.9959 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Nadolol (traduction non officielle) : « Le nadolol est un bêtabloquant adrénergique non sélectif. Les études de pharmacologie clinique ont mis en évidence une activité bêtabloquante en montrant une réduction de la fréquence cardiaque et du débit cardiaque au repos et à l'effort, une réduction de la pression artérielle systolique et diastolique au repos et à l'effort, une inhibition de la tachycardie induite par l'isoprotérénol et une réduction de la tachycardie orthostatique réflexe. » Texte original en anglais : "Nadolol is a nonselective beta-adrenergic receptor blocking agent. Clinical pharmacology studies have demonstrated beta-blocking activity by showing reduction in heart rate and cardiac output at rest and on exercise, reduction of systolic and diastolic blood pressure at rest and on exercise, inhibition of isoproterenol-induced tachycardia, and reduction of reflex orthostatic tachycardia." ([DailyMed: nadolol prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f11553f1-18ec-41b0-a7ad-1c9f21ef2c9f), version du 2026-09-07 ; consulté le 2026-11-19). Sur la base des informations connues, le nadolol est un bêta-bloquant non sélectif dont l'efficacité dans l'hypertension est établie. Le blocage bêta-adrénergique réduit la libération de rénine par les cellules juxtaglomérulaires.

Cet effet est plausiblement pertinent dans l'hypertension rénovasculaire, où l'activation du système rénine-angiotensine entretient l'élévation de la pression artérielle. Le score très élevé du modèle reflète probablement surtout la proximité sémantique avec l'indication déjà connue (hypertension), plutôt qu'une preuve réelle.

Il faut aussi noter que la forme maligne (accélérée) est une urgence, généralement prise en charge par des médicaments intraveineux et la revascularisation. Un bêta-bloquant oral comme le nadolol ne serait donc pas un traitement de première intention.

**Autres prédictions du modèle (toutes de niveau L5, sans essai clinique) :**
- Néphropathie hypertensive maligne (score 0,9959) : l'effet antihypertenseur pourrait théoriquement limiter l'atteinte rénale, mais le nadolol est éliminé par voie rénale et nécessiterait un ajustement posologique.
- Hypertension pulmonaire liée à une maladie pulmonaire ou à l'hypoxie, et hypertension pulmonaire d'origine multifactorielle (score 0,9953) : les bêta-bloquants sont en général évités dans ces situations (baisse du débit cardiaque, risque de bronchospasme). Les 12 publications retrouvées pour la première sont précliniques ou périphériques ; aucune n'étudie le nadolol dans cette indication.
- Syndrome de Braddock (score 0,9943) : aucun lien mécanistique évident ; à ne pas exploiter sans validation indépendante.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature directement associée à l'hypertension rénovasculaire maligne n'est disponible actuellement. Pour l'hypertension pulmonaire (prédiction de rang 3), les publications retrouvées sont indirectes ; les plus pertinentes sont listées ci-dessous.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [6488695](https://pubmed.ncbi.nlm.nih.gov/6488695/) | 1984 | Étude animale | Clin Physiol Biochem | Le propranolol (et, de façon similaire, le nadolol) diminue la pression artérielle pulmonaire chez le chien conscient |
| [25350545](https://pubmed.ncbi.nlm.nih.gov/25350545/) | 2014 | Étude animale | PLoS One | Rôle du récepteur β2-adrénergique dans l'atténuation de la vasoconstriction pulmonaire hypoxique chez le rat |
| [2566504](https://pubmed.ncbi.nlm.nih.gov/2566504/) | 1989 | Préclinique | Eur J Pharmacol | Propriétés annexes des bêta-bloquants dans la protection du cœur de cobaye contre l'anoxie |
| [24795691](https://pubmed.ncbi.nlm.nih.gov/24795691/) | 2014 | Préclinique | Front Neurol | Les bêta1-bloquants réduisent la libération de noradrénaline chez le rat |
| [39252618](https://pubmed.ncbi.nlm.nih.gov/39252618/) | 2025 | Étude animale | CNS Neurol Disord Drug Targets | Le nadolol atténue la ferroptose dans un modèle d'AVC ischémique chez le rat (hors sujet) |
| [8729060](https://pubmed.ncbi.nlm.nih.gov/8729060/) | 1996 | Préclinique | J Mol Cell Cardiol | Raccourcissement du potentiel d'action en hypoxie, avec nadolol dans le protocole expérimental |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62092895 | CORGARD 80 mg, comprimé sécable | Comprimé sécable | CHEPLAPHARM FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-nadolol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CORGARD 80 mg, comprimé sécable (code CIS 62092895), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Hypertension artérielle.
> · Prophylaxie des crises d'angor d'effort.
> · Signes fonctionnels des cardiomyopathies obstructives.
> · Traitement de certains troubles du rythme : supraventriculaires (tachycardies, flutters et fibrillations auriculaires, tachycardies jonctionnelles) ou ventriculaires (extrasystolie ventriculaire, tachycardies ventriculaires).

Source : [CORGARD 80 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62092895/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62092895 ; date d'AMM : 1980-07-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-nadolol-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie, et non texte de notice) : atteintes cardiorespiratoires (bloc atrioventriculaire, emphysème pulmonaire, maladie bronchique), myasthénie grave et maladies de la jonction neuromusculaire, diabète et acidocétose diabétique, maladies rénales et anurie, maladies hépatiques (dont encéphalopathie et coma hépatiques), pancréatite, maladie de la vésicule biliaire, lupus érythémateux systémique, goutte et hyperuricémie, troubles du métabolisme du calcium et du phosphore (hypercalcémie, hyperparathyroïdie, néphrocalcinose), carence en potassium, ainsi que troubles anxieux et dysthymiques.
- **Interactions médicamenteuses** : 100 interactions recensées. La principale de niveau majeur est l'**épinéphrine**. Parmi les interactions modérées figurent les corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), les anticholinergiques (atropine, hyoscyamine, méthscopolamine), le bupropion, la morphine, la cimétidine, les sels de calcium, le canagliflozine, la dapagliflozine et le chlorpropamide. Interactions mineures : acide acétylsalicylique, clarithromycine, oxyde de magnésium.

Les mises en garde et contre-indications de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Toutes les prédictions reposent uniquement sur le modèle (niveau L5), sans essai clinique ni publication clinique. Les scores élevés reflètent surtout la proximité avec l'indication hypertension. Les prédictions d'hypertension pulmonaire soulèvent en outre une préoccupation de sécurité.

<!-- review:begin fr-lic-20261106-nadolol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les prédictions d'hypertension pulmonaire soulèvent en outre une préoccupation de sécurité, et la seule AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-nadolol-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Études cliniques ou observationnelles du nadolol dans l'hypertension rénovasculaire ou la néphropathie hypertensive
- Évaluation de la compatibilité des voies d'administration et de la faisabilité en urgence hypertensive
- Évaluation de la sécurité en insuffisance rénale (élimination rénale) et en maladie respiratoire

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et la seule AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: nadolol prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f11553f1-18ec-41b0-a7ad-1c9f21ef2c9f) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CORGARD 80 mg, comprimé sécable est citée | Section sourcée ajoutée | [CORGARD 80 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62092895/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

