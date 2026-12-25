---
layout: default
title: Labetalol
parent: Prédiction du modèle uniquement (L5)
nav_order: 428
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
description: "Labetalol : nouvelle indication prédite, Malignant hypertensive renal disease (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Labetalol
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Labetalol: Malignant hypertensive renal disease
{: .text-alpha }

## Résumé en Une Phrase

Labétalol est un bêta-bloquant doté d'une activité alpha-1 bloquante, initialement utilisé pour le traitement de l'hypertension artérielle et des troubles hypertensifs.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypertension rénovasculaire maligne**,
mais **aucun essai clinique** et **une seule publication** (un cas clinique) soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Malignant hypertensive renal disease |
| Score de Prédiction TxGNN | 0.9908 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Labetalol (traduction non officielle) : « Le labétalol possède à la fois une activité bloquante compétitive des récepteurs alpha1-adrénergiques et une activité bloquante compétitive des récepteurs bêta-adrénergiques. Chez l'homme, le rapport entre le blocage alpha et le blocage bêta a été estimé à environ 1:7 après administration intraveineuse. » Texte original en anglais : "Labetalol has both competitive alpha1-adrenergic blocking and competitive beta-adrenergic blocking activity. In man, the ratio of alpha- to beta-blockade has been estimated to be approximately 1:7 following intravenous administration." ([DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55), version du 2025-12-19 ; consulté le 2026-11-19). Sur la base des informations connues, le labétalol associe un blocage alpha-1 et un blocage bêta non sélectif, ce qui réduit les résistances vasculaires et la fréquence cardiaque. Il est déjà utilisé dans les urgences hypertensives.

L'hypertension rénovasculaire maligne est en grande partie entraînée par l'activation du système rénine-angiotensine, et le blocage bêta diminue dans une certaine mesure la libération de rénine. Il s'agit toutefois d'une simple extension de l'indication hypertension existante, et non d'un véritable signal de repositionnement. Le score élevé du modèle reflète probablement la proximité avec l'indication déjà approuvée.

Les autres prédictions (maladie rénale hypertensive maligne, deux formes d'hypertension pulmonaire) sont plus faibles. Pour l'hypertension pulmonaire, aucun rationnel mécanistique n'est soutenu : le remodelage vasculaire pulmonaire n'est pas ciblé par le blocage alpha/bêta, et le blocage bêta non sélectif peut aggraver un bronchospasme ou altérer le débit cardiaque compensatoire en cas de surcharge cardiaque droite.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [7242419](https://pubmed.ncbi.nlm.nih.gov/7242419/) | 1981 | Cas clinique | Med J Aust | Hypertension maligne chez un homme de 20 ans après prise de drogues hallucinogènes, avec vascularite rénale ; le minoxidil et le labétalol ont permis le contrôle initial de la tension, et la prednisone a fait régresser l'artérite |

Cette seule publication est un cas clinique isolé. Pour les autres indications prédites, les publications retrouvées (hypertension de la grossesse, intoxication aux bêta-bloquants, hypertension postopératoire, modèles animaux) ne concernent pas le traitement de l'hypertension pulmonaire.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60558554 | TRANDATE 5 mg/ml, solution injectable | Solution injectable | ASPEN PHARMA TRADING (IRLANDE) | Active |
| 61308023 | LABETALOL STRAGEN 5 mg/mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | S.A.L.F. - S.P.A. LABORATORIO FARMACOLOGICO (ITALIE) | Active |
| 65193337 | TRANDATE 200 mg, comprimé pelliculé | Comprimé pelliculé | ASPEN PHARMA TRADING (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-labetalol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TRANDATE 5 mg/ml, solution injectable (code CIS 60558554), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Hypertension accompagnée d'une atteinte viscérale menaçant le pronostic vital à très court terme (urgence hypertensive) notamment lors de :

Source : [TRANDATE 5 mg/ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60558554/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60558554 ; date d'AMM : 1979-03-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-labetalol-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : insuffisance hépatique, maladie hépatique, encéphalopathie hépatique, coma hépatique, maladie rénale, anurie, bloc auriculo-ventriculaire, emphysème pulmonaire, maladie bronchique, diabète et acidocétose diabétique, lupus érythémateux systémique, goutte, hypotension, pancréatite, maladie de la vésicule biliaire, troubles anxieux, hyperparathyroïdie, hypercalcémie, néphrocalcinose, carence en potassium, ictère néonatal et syndrome de l'iris flasque peropératoire.
- **Interactions médicamenteuses** : 241 interactions recensées. Parmi les principales :
  - Majeures : épinéphrine, dolasétron.
  - Modérées : corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide), morphine, atropine et anticholinergiques (hyoscyamine, méthscopolamine, dicyclomine), cimétidine, canagliflozine, dapagliflozine, chlorpropamide, sels de calcium.
  - Mineures : acide acétylsalicylique, oxyde de magnésium.

Les mises en garde et contre-indications de la notice n'ont pas pu être consultées. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction principale est une extension proche de l'indication hypertension déjà connue, sans essai clinique et avec un seul cas clinique ancien. Les données de sécurité issues de la notice manquent, ce qui bloque le passage à l'étape de criblage de sécurité. Pour l'hypertension pulmonaire, la prédiction n'est pas soutenue par les preuves et pose un problème de sécurité.

<!-- review:begin fr-lic-20261106-labetalol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée, et les données de sécurité issues de la notice manquent, ce qui bloque le passage à l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-labetalol-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir et analyser la notice officielle (mises en garde et contre-indications) auprès de l'ANSM
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Rechercher des études cliniques ou observationnelles ciblant l'hypertension rénovasculaire maligne et la maladie rénale hypertensive maligne
- Clarifier la disponibilité d'une formulation commercialisée en France
- Évaluer la compatibilité des voies d'administration et la similarité avec l'indication d'origine (actuellement en attente)

<!-- review:begin fr-lic-20261106-labetalol-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la disponibilité d'une formulation commercialisée en France, l'AMM étant annulée » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-labetalol-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « l'AMM étant annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TRANDATE 5 mg/ml, solution injectable est citée | Section sourcée ajoutée | [TRANDATE 5 mg/ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60558554/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

