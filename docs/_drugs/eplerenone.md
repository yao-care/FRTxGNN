---
layout: default
title: Eplerenone
parent: Prédiction du modèle uniquement (L5)
nav_order: 289
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "eplerenone"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome"]
description: "Eplerenone : nouvelle indication prédite, Pulmonary hypertension owing to lung disease and/or hypoxia (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Eplerenone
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

## Eplerenone: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## Résumé en Une Phrase

L'éplérénone est un antagoniste sélectif du récepteur des minéralocorticoïdes, initialement utilisé pour le traitement de l'hypertension artérielle.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**hypertension pulmonaire liée à une maladie pulmonaire et/ou à l'hypoxie**,
mais **aucun essai clinique** n'est enregistré et les **13 publications** identifiées sont surtout précliniques ou indirectes.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pulmonary hypertension owing to lung disease and/or hypoxia |
| Score de Prédiction TxGNN | 0.9950 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Eplerenone (traduction non officielle) : « L'éplérénone se lie au récepteur des minéralocorticoïdes et bloque la liaison de l'aldostérone, un composant du système rénine-angiotensine-aldostérone (SRAA). La synthèse de l'aldostérone, qui a lieu principalement dans la glande surrénale, est modulée par de multiples facteurs, notamment l'angiotensine II et des médiateurs non liés au SRAA tels que l'hormone adrénocorticotrope (ACTH) et le potassium. » Texte original en anglais : "Eplerenone binds to the mineralocorticoid receptor and blocks the binding of aldosterone, a component of the renin-angiotensin-aldosterone-system (RAAS). Aldosterone synthesis, which occurs primarily in the adrenal gland, is modulated by multiple factors, including angiotensin II and non-RAAS mediators such as adrenocorticotropic hormone (ACTH) and potassium." ([DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a), version du 2025-06-23 ; consulté le 2026-11-19). D'après les connaissances établies, l'éplérénone est un antagoniste sélectif du récepteur des minéralocorticoïdes (MR) : elle bloque l'action de l'aldostérone, ce qui réduit la rétention sodée et la pression artérielle systémique. Elle exerce aussi des effets antifibrotiques et de protection vasculaire dans plusieurs modèles précliniques.

Le lien avec l'hypertension pulmonaire repose sur un axe hypoxie – activation du MR – remodelage vasculaire. Des travaux précliniques montrent que l'hypoxie intermittente chronique active la signalisation du MR et favorise la fibrose rénale (PMID 35346763) ainsi que le remodelage auriculaire, ce dernier étant atténué par l'éplérénone chez le rat (PMID 35568141). Des études mécanistiques indiquent également que l'hypoxie stimule la synthèse d'aldostérone dans les cellules endothéliales de l'artère pulmonaire et favorise la fibrose vasculaire pulmonaire (PMID 25001622). Chez le rat, l'éplérénone atténue le remodelage vasculaire pulmonaire pathologique (PMID 29499691).

Ces éléments rendent la prédiction plausible, mais ils restent indirects : aucun ne démontre un bénéfice clinique chez des patients atteints d'hypertension pulmonaire liée à une maladie pulmonaire ou à l'hypoxie.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Les publications les plus pertinentes sont listées ci-dessous (priorité aux études cliniques, puis aux études précliniques et mécanistiques).

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [27230560](https://pubmed.ncbi.nlm.nih.gov/27230560/) | 2016 | Étude clinique | Pol Arch Med Wewn | Effet de l'éplérénone sur la sévérité de l'apnée obstructive du sommeil et la rigidité artérielle chez des patients atteints d'hypertension résistante (pression systémique, non pulmonaire) |
| [33650207](https://pubmed.ncbi.nlm.nih.gov/33650207/) | 2021 | Étude clinique | Acta Ophthalmol | Effet sur le débit sanguin choroïdien lors d'un exercice isométrique dans la choriorétinopathie séreuse centrale (hors pathologie pulmonaire) |
| [41483355](https://pubmed.ncbi.nlm.nih.gov/41483355/) | 2026 | Revue | Curr Hypertens Rep | Apnée du sommeil et hypertension : place du blocage de l'aldostérone pour contrôler la pression artérielle et l'oxygénation |
| [15199296](https://pubmed.ncbi.nlm.nih.gov/15199296/) | 2004 | Revue | Curr Opin Nephrol Hypertens | Activation du récepteur minéralocorticoïde par les glucocorticoïdes et hypertension |
| [29499691](https://pubmed.ncbi.nlm.nih.gov/29499691/) | 2018 | Préclinique | BMC Pulm Med | L'éplérénone atténue le remodelage vasculaire pulmonaire pathologique plutôt que le remodelage ventriculaire droit dans l'HTAP |
| [35043674](https://pubmed.ncbi.nlm.nih.gov/35043674/) | 2022 | Préclinique | Am J Physiol Lung Cell Mol Physiol | Un antagoniste du MR améliore l'interdépendance interventriculaire dans l'HTAP établie (modèle SU5416-hypoxie chez le rat) |
| [25001622](https://pubmed.ncbi.nlm.nih.gov/25001622/) | 2014 | Mécanistique | Circulation | L'hypoxie augmente StAR et la synthèse d'aldostérone dans les cellules endothéliales pulmonaires, favorisant la fibrose vasculaire |
| [27006450](https://pubmed.ncbi.nlm.nih.gov/27006450/) | 2016 | Mécanistique | FASEB J | L'aldostérone augmente Raptor (mTORC1) dans les cellules musculaires lisses pulmonaires et favorise l'HTAP |
| [35568141](https://pubmed.ncbi.nlm.nih.gov/35568141/) | 2022 | Préclinique | Cardiovasc Pathol | L'éplérénone améliore le remodelage auriculaire induit par l'hypoxie intermittente chronique chez le rat |
| [35346763](https://pubmed.ncbi.nlm.nih.gov/35346763/) | 2022 | Préclinique | Exp Gerontol | L'hypoxie intermittente chronique induit une fibrose rénale via l'activation du MR |

## Informations de Marché en France

Le texte de l'indication approuvée n'est pas renseigné.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63022095 | EPLERENONE VIATRIS 25 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 62295835 | EPLERENONE BIOGARAN 50 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 69784800 | EPLERENONE ZYDUS 25 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 66335558 | INSPRA 25 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS UP | Active |
| 60296511 | EPLERENONE TEVA 50 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 61607602 | EPLERENONE CRISTERS 25 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 61124589 | EPLERENONE ACCORD 25 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 64859811 | EPLERENONE ZENTIVA 50 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 63286561 | EPLERENONE ARROW 50 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 60470015 | EPLERENONE ZENTIVA 25 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 69772883 | EPLERENONE KRKA 50 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 67627106 | EPLERENONE ARROW 25 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 66329690 | EPLERENONE VIATRIS 50 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 65681906 | INSPRA 50 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS UP | Active |
| 62090524 | EPLERENONE SANDOZ 25 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 63319709 | EPLERENONE ACCORD 50 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 68024456 | EPLERENONE TEVA 25 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 62625119 | EPLERENONE EG 50 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 68853567 | EPLERENONE KRKA 25 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 60838150 | EPLERENONE SANDOZ 50 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-eplerenone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de EPLERENONE TEVA 50 mg, comprimé pelliculé (code CIS 60296511), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> L'éplérénone est indiquée :
> · en complément des traitements standards incluant les bêta-bloquants, pour réduire le risque de morbi-mortalité cardiovasculaire (CV) chez des patients stables présentant une dysfonction ventriculaire gauche (FEVG ≤ 40%) et des signes cliniques d'insuffisance cardiaque après un infarctus du myocarde (IM) récent ;
> · en complément du traitement optimal standard, pour réduire le risque de morbi-mortalité CV chez les patients adultes atteints d'insuffisance cardiaque de la classe New York Heart Association (NYHA) II (chronique) avec dysfonctionnement systolique ventriculaire gauche (FEVG ≤ 30%) (voir rubrique 5.1).

Source : [EPLERENONE TEVA 50 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60296511/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60296511 ; date d'AMM : 2015-11-10 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-eplerenone-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : maladie hépatique, maladie de la vésicule biliaire, néphropathie diabétique, insuffisance rénale.
- **Interactions médicamenteuses** : 108 interactions recensées. Parmi les principales :
  - **Majeures** : aprépitant, clarithromycine, clotrimazole, chlorure de potassium, citrate de potassium, bicarbonate de potassium. Le risque est lié à l'hyperkaliémie (suppléments potassiques) et à l'inhibition du CYP3A4 (clarithromycine, azolés, aprépitant).
  - **Modérées** : corticoïdes (hydrocortisone, prednisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), acide acétylsalicylique, bupropion, inhibiteurs du SGLT2 (canagliflozine, dapagliflozine, empagliflozine), dronabinol, nabilone, miconazole.
- Les mises en garde et contre-indications officielles de la notice ANSM n'ont pas pu être récupérées. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le score TxGNN est très élevé (0,9950), mais il s'agit d'une prédiction computationnelle. Aucun essai clinique n'existe, et les publications sont surtout précliniques ou portent sur l'hypertension systémique, sans démonstration directe chez l'humain pour l'hypertension pulmonaire (niveau L4).

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications) afin de lever le blocage de sécurité.
- Compléter les données sur le mécanisme d'action (via DrugBank).
- Clarifier le statut commercial actuel en France (statut à jour des AMM : voir l'Aperçu rapide).
- Obtenir des preuves cliniques directes : essai pilote de phase 2 chez des patients atteints d'hypertension pulmonaire du groupe 3, avec surveillance de la kaliémie et de la fonction rénale.
- Définir un plan de gestion du risque d'hyperkaliémie et des interactions majeures (suppléments potassiques, inhibiteurs puissants du CYP3A4).

<!-- review:begin fr-lic-20261201p-eplerenone-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Clarifier les raisons de l'annulation des AMM et le statut commercial actuel en France. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-eplerenone-1 -->

**Remarque sur les autres prédictions :** les quatre autres indications prédites (hypertension pulmonaire d'origine multifactorielle non claire, hypertension rénovasculaire maligne, atteinte rénale hypertensive maligne, syndrome de Braddock) n'ont ni essai ni publication associés (niveau L5, Hold).

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a) |
| 2026-12-01 | « raisons de l'annulation des AMM » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de EPLERENONE TEVA 50 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [EPLERENONE TEVA 50 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60296511/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

