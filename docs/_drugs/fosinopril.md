---
layout: default
title: Fosinopril
parent: Prédiction du modèle uniquement (L5)
nav_order: 349
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "fosinopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
description: "Fosinopril : nouvelle indication prédite, Maladie rénale hypertensive maligne (malignant hypertensive renal disease) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données loca…"
---

# Fosinopril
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

## Fosinopril: Maladie rénale hypertensive maligne (malignant hypertensive renal disease)
{: .text-alpha }

## Résumé en Une Phrase

Le fosinopril est un inhibiteur de l'enzyme de conversion de l'angiotensine (IEC), initialement utilisé pour traiter l'hypertension artérielle.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **maladie rénale hypertensive maligne**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Maladie rénale hypertensive maligne (malignant hypertensive renal disease) |
| Score de Prédiction TxGNN | 0.9987 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 14) |
| Nombre d'AMM | 14 (valides : 7) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Fosinopril (traduction non officielle) : « Chez l'animal et chez l'homme, le fosinopril sodique est hydrolysé par des estérases en sa forme pharmacologiquement active, le fosinoprilate, un inhibiteur compétitif spécifique de l'enzyme de conversion de l'angiotensine (ECA). L'ECA est une peptidyl dipeptidase qui catalyse la conversion de l'angiotensine I en substance vasoconstrictrice, l'angiotensine II. » Texte original en anglais : "In animals and humans, fosinopril sodium is hydrolyzed by esterases to the pharmacologically active form, fosinoprilat, a specific competitive inhibitor of angiotensin-converting enzyme (ACE). ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35), version du 2023-11-27 ; consulté le 2026-11-19). Sur la base des informations connues, le fosinopril fait partie de la classe des IEC. Son efficacité dans l'hypertension est établie, et le système rénine-angiotensine est un acteur central de l'hypertension maligne et de l'atteinte rénale associée (lésions vasculaires, néphrosclérose).

Le lien biologique est plausible et très proche de l'indication d'origine. Toutefois, la maladie rénale hypertensive maligne recoupe largement l'hypertension déjà traitée : il s'agit probablement d'un sous-type de l'usage existant plutôt que d'une véritable opportunité de repositionnement.

Les autres prédictions du modèle sont plus fragiles :
- **Hypertension rénovasculaire maligne** (0.9987) : plausible sur le plan mécanistique, mais à manier avec prudence en cas de sténose bilatérale des artères rénales, où les IEC peuvent provoquer une insuffisance rénale aiguë.
- **Hypertension pulmonaire** (formes multifactorielle et liée à une maladie pulmonaire/hypoxie, 0.9987) : rationnel hypothétique seulement, les IEC n'étant pas un traitement établi de cette maladie.
- **Syndrome de Braddock** (0.9981) : aucun lien mécanistique identifiable.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature soutenant l'indication principale (maladie rénale hypertensive maligne) n'est disponible actuellement.

À titre indicatif, deux publications ont été retrouvées pour une indication prédite secondaire (hypertension pulmonaire liée à une maladie pulmonaire/hypoxie). Aucune ne soutient l'efficacité :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [9923037](https://pubmed.ncbi.nlm.nih.gov/9923037/) | 1998 | Rapport de cas (événement indésirable) | Rev Mal Respir | Pneumonie éosinophilique hypoxique chez deux patients traités par énalapril et fosinopril : signal de sécurité, non thérapeutique |
| [31105790](https://pubmed.ncbi.nlm.nih.gov/31105790/) | 2019 | Préclinique (analyse bioinformatique) | Exp Ther Med | Gènes candidats dans des cellules mésangiales de souris (néphropathie diabétique) : sans rapport direct avec l'hypertension pulmonaire |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62518708 | FOSINOPRIL BIOGARAN 10 mg, comprimé sécable | Comprimé sécable | BIOGARAN | Active |
| 61520873 | FOSINOPRIL ARROW LAB 10 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 61248124 | FOSINOPRIL BIOGARAN 20 mg, comprimé | Comprimé | BIOGARAN | Active |
| 60736761 | FOSINOPRIL ARROW LAB 20 mg, comprimé | Comprimé | ARROW GENERIQUES | Active |
| 67836853 | FOSINOPRIL TEVA 20 mg, comprimé | Comprimé | TEVA SANTE | Active |
| 63383793 | FOSINOPRIL/HYDROCHLOROTHIAZIDE VIATRIS 20 mg /12,5 mg, comprimé sécable | Comprimé sécable | VIATRIS SANTE | Active |
| 64622680 | FOSINOPRIL/HYDROCHLOROTHIAZIDE BIOGARAN 20 mg/12,5 mg, comprimé sécable | Comprimé sécable | BIOGARAN | Active |
| 60095526 | FOSINOPRIL ZENTIVA 10 mg, comprimé sécable | Comprimé sécable | ZENTIVA FRANCE | Abrogée |
| 64292364 | FOSINOPRIL ARROW GENERIQUES 20 mg, comprimé | Comprimé | ARROW GENERIQUES | Archivée |
| 67017829 | FOSINOPRIL HYDROCHLOROTHIAZIDE ARROW 20 mg/12,5 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Archivée |
| 66903345 | FOSINOPRIL TEVA 10 mg, comprimé sécable | Comprimé sécable | TEVA SANTE | Abrogée |
| 67633778 | FOSINOPRIL ARROW GENERIQUES 10 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Abrogée |
| 68147971 | FOSINOPRIL ZENTIVA 20 mg, comprimé | Comprimé | ZENTIVA FRANCE | Abrogée |
| 66934180 | FOSINOPRIL HYDROCHLOROTHIAZIDE ZENTIVA 20 mg/12,5 mg, comprimé | Comprimé | ZENTIVA FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM recensées figurent dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261106-fosinopril-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Au total, 10 AMM figurent dans la base, toutes annulées (dont 3 associations avec l'hydrochlorothiazide 20 mg/12,5 mg). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261106-fosinopril-1 -->

<!-- review:begin fr-lsmpc-20261225-fosinopril-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FOSINOPRIL BIOGARAN 20 mg, comprimé (code CIS 61248124), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Hypertension artérielle.
> · Insuffisance cardiaque congestive.

Source : [FOSINOPRIL BIOGARAN 20 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61248124/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61248124 ; date d'AMM : 2009-07-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fosinopril-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : angiœdème (acquis, héréditaire, induit par les bloqueurs du système rénine-angiotensine), insuffisance rénale, maladie hépatique et encéphalopathie hépatique, pancréatite, maladie de la vésicule biliaire, sténose aortique, hypotension, lupus érythémateux systémique et maladies du tissu conjonctif, diabète et acidocétose diabétique, déficit en potassium, neutropénie et agranulocytose, hyperparathyroïdie, maladies osseuses.
- **Interactions médicamenteuses** : 183 interactions recensées. Les plus notables sont de niveau **majeur** avec le bicarbonate de potassium et le citrate de potassium (risque d'hyperkaliémie). Des interactions de niveau modéré concernent notamment les corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), l'aspirine, la metformine, les inhibiteurs de SGLT2 (canagliflozine, dapagliflozine, empagliflozine), les gliptines (alogliptine, saxagliptine), le chlorpropamide, le bupropion, la morphine et le dronabinol.
- **Signal pulmonaire** : un rapport de cas décrit une pneumonie éosinophilique hypoxique sous IEC, dont le fosinopril.

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être consultées ; veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication pour l'indication proposée, et elle recoupe largement l'hypertension déjà couverte.

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Les données détaillées sur le mécanisme d'action (DrugBank)
- Une recherche ciblée d'essais cliniques et de littérature sur l'atteinte rénale de l'hypertension maligne
- Une clarification : cette indication est-elle un véritable repositionnement ou un sous-type de l'hypertension déjà traitée ?

<!-- review:begin fr-lic-20261106-fosinopril-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une clarification : cette indication est-elle un véritable repositionnement ou un sous-type de l'hypertension déjà traitée ? / Une évaluation de la faisabilité réglementaire, compte tenu de l'annulation de toutes les AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fosinopril-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-24 | Supprimé : « toutes annulées (dont 3 associations avec l'hydrochlorothiazide 20 mg/12,5 mg) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-11-06 | Supprimé : « Une évaluation de la faisabilité réglementaire, compte tenu de l'annulation de toutes les AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-24 | Tableau : l’AMM 60095526 (FOSINOPRIL ZENTIVA 10 mg) est abrogée, non active | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal)) | [Base de données publique des médicaments (BDPM) – fiche 60095526](https://base-donnees-publique.medicaments.gouv.fr/medicament/60095526/extrait) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FOSINOPRIL BIOGARAN 20 mg, comprimé est citée | Section sourcée ajoutée | [FOSINOPRIL BIOGARAN 20 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61248124/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

