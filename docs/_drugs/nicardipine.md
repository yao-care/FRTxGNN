---
layout: default
title: Nicardipine
parent: Prédiction du modèle uniquement (L5)
nav_order: 534
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "NICARDIPINE"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome"]
description: "Nicardipine : nouvelle indication prédite, Pulmonary hypertension with unclear multifactorial mechanism (niveau de preuve L5). En France, AMM dans la BDPM : 5 (valides : 5)"
---

# Nicardipine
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

## Nicardipine: Pulmonary hypertension with unclear multifactorial mechanism
{: .text-alpha }

## Résumé en Une Phrase

La nicardipine est un inhibiteur calcique de la famille des dihydropyridines, initialement utilisé pour traiter l'hypertension artérielle.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**hypertension pulmonaire liée à une maladie pulmonaire et/ou à l'hypoxie**,
mais **aucun essai clinique** n'est enregistré et seules **quelques publications** indirectes ou précliniques soutiennent cette piste.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pulmonary hypertension with unclear multifactorial mechanism |
| Score de Prédiction TxGNN | 0.9926 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

*Remarque : la prédiction classée en tête (hypertension pulmonaire de mécanisme multifactoriel mal défini) a le même score mais ne repose sur aucune preuve (niveau L5). Nous avons retenu la deuxième, qui dispose de quelques éléments de preuve indirects (niveau L4).*

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Nicardipine (traduction non officielle) : « La nicardipine inhibe l'influx transmembranaire des ions calcium dans le muscle cardiaque et le muscle lisse sans modifier les concentrations sériques de calcium. Les processus contractiles du muscle cardiaque et du muscle lisse vasculaire dépendent du mouvement des ions calcium extracellulaires vers ces cellules par des canaux ioniques spécifiques. » Texte original en anglais : "Nicardipine inhibits the transmembrane influx of calcium ions into cardiac muscle and smooth muscle without changing serum calcium concentrations. The contractile processes of cardiac muscle and vascular smooth muscle are dependent upon the movement of extracellular calcium ions into these cells through specific ion channels." ([DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d), version du 2026-07-31 ; consulté le 2026-11-19). Sur la base des informations connues, la nicardipine fait partie de la classe des inhibiteurs calciques de type dihydropyridine : elle bloque les canaux calciques de type L du muscle lisse vasculaire et provoque une vasodilatation artérielle. Son efficacité dans l'hypertension systémique est établie.

La vasoconstriction pulmonaire hypoxique dépend d'un influx de calcium dans le muscle lisse des artères pulmonaires. Un blocage des canaux calciques de type L est donc mécanistiquement plausible pour réduire le tonus vasculaire pulmonaire. Une étude physiologique ancienne (1988, chez le chien) a examiné l'effet de la nicardipine sur la vasoconstriction pulmonaire hypoxique régionale.

Cette piste est toutefois fragile. Les vasodilatateurs pulmonaires peuvent aggraver l'appariement ventilation-perfusion dans les maladies pulmonaires en atténuant la vasoconstriction hypoxique protectrice. La plupart des publications retrouvées traitent par ailleurs d'autres sujets (physiologie cardiomyocytaire, urgences hypertensives neurologiques, études cellulaires, préservation d'organes).

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Aucune étude clinique directe n'a été retrouvée pour cette indication. Les publications les plus pertinentes sont listées ci-dessous.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [3132192](https://pubmed.ncbi.nlm.nih.gov/3132192/) | 1988 | Étude préclinique/physiologique | British Journal of Anaesthesia | Effet de la nicardipine sur la vasoconstriction pulmonaire hypoxique régionale chez le chien ; seule étude directement pertinente, ancienne et de petite taille |
| [14751848](https://pubmed.ncbi.nlm.nih.gov/14751848/) | 2004 | Préclinique | Am J Physiol Lung Cell Mol Physiol | Signal calcique induit par la 5-HT dans les petites artères intrapulmonaires de rat, impliqué dans la vasoconstriction hypoxique |
| [19035721](https://pubmed.ncbi.nlm.nih.gov/19035721/) | 2008 | Étude clinique | Journal of Neurosurgery | Effet de la nicardipine IV sur l'oxygénation cérébrale lors d'urgences hypertensives dans les maladies cérébrales aiguës (non pulmonaire) |
| [2693295](https://pubmed.ncbi.nlm.nih.gov/2693295/) | 1989 | Revue | Fundam Clin Pharmacol | Neuropharmacologie clinique des antagonistes calciques, notamment dans l'ischémie cérébrale et l'hypoxie |
| [22366846](https://pubmed.ncbi.nlm.nih.gov/22366846/) | 2012 | Préclinique (souris) | Anesthesia and Analgesia | Hypotension induite par nimodipine/nicardipine et mémoire ; non pulmonaire |
| [14675409](https://pubmed.ncbi.nlm.nih.gov/14675409/) | 2004 | Série de cas | Br J Haematol | Hypertension artérielle pulmonaire sévère après greffe de cellules souches dans l'ostéopétrose maligne infantile ; contexte distinct |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65984700 | LOXEN 20 mg, comprimé sécable | Comprimé sécable | LABORATOIRE XO | Active |
| 60718902 | LOXEN 10 mg/10 mL, solution injectable (I.V.) | Solution injectable | LABORATOIRE XO | Active |
| 69198890 | LOXEN LP 50 mg, gélule à libération prolongée | Gélule à libération prolongée | LABORATOIRE XO | Active |
| 67962026 | NICARDIPINE AGUETTANT 10 mg/10 ml, solution injectable | Solution injectable | AGUETTANT | Active |
| 69913202 | NICARDIPINE ARROW 10 mg/10 mL, solution injectable | Solution injectable | EUGIA PHARMA (MALTA) (MALTE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-nicardipine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LOXEN 10 mg/10 mL, solution injectable (I.V.) (code CIS 60718902), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> La nicardipine par voie intraveineuse LOXEN (I.V.) est indiquée dans l’urgence hypertensive menaçant le pronostic vital en particulier en cas de :
> · Hypertension artérielle maligne/Encéphalopathie hypertensive,
> · Dissection aortique, quand le traitement par des bêta-bloquants à courte durée d’action n’est pas approprié, ou en association avec un bêta-bloquant quand le blocage des récepteurs bêta seul n’est pas efficace,
> · Pré-éclampsie sévère, quand d’autres agents antihypertenseurs administrés par voie intraveineuse ne sont pas recommandés ou sont contre-indiqués.

Source : [LOXEN 10 mg/10 mL, solution injectable (I.V.) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60718902/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60718902 ; date d'AMM : 1988-06-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-nicardipine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : maladie hépatique, maladie de la vésicule biliaire, hypotension, insuffisance rénale, hémorragie intracérébrale, infarctus cérébral, accident vasculaire cérébral ischémique, maladie cérébrovasculaire, occlusion d'artère cérébrale, infarctus du tronc cérébral.
- **Interactions médicamenteuses** : 100 interactions recensées. Une est de niveau majeur (**dolasétron**). Parmi les interactions modérées figurent les corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide), le bupropion, l'aprépitant, la morphine, l'acide acétylsalicylique, la cimétidine, le miconazole, le sulfate de magnésium, les sels de calcium et les inhibiteurs du SGLT2 (canagliflozine, dapagliflozine, empagliflozine).
- **Risque spécifique à l'indication** : un vasodilatateur pulmonaire peut aggraver l'hypoxémie dans les maladies pulmonaires en altérant l'appariement ventilation-perfusion.

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être consultées ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le score du modèle est élevé (0,9926), mais aucun essai clinique n'existe et les seules données sont indirectes ou précliniques. Le risque d'aggravation de l'hypoxémie n'est pas écarté.

<!-- review:begin fr-lic-20261106-nicardipine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées et le risque d'aggravation de l'hypoxémie n'est pas écarté. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-nicardipine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir et analyser la notice officielle (mises en garde et contre-indications) auprès de l'ANSM
- Compléter les données sur le mécanisme d'action
- Réaliser une revue ciblée de la littérature clinique sur les inhibiteurs calciques dans l'hypertension pulmonaire des maladies pulmonaires/hypoxie
- Évaluer l'effet sur l'oxygénation et l'appariement ventilation-perfusion avant toute étude clinique

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es AMM françaises sont toutes annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LOXEN 10 mg/10 mL, solution injectable (I.V.) est citée | Section sourcée ajoutée | [LOXEN 10 mg/10 mL, solution injectable (I.V.) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60718902/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

