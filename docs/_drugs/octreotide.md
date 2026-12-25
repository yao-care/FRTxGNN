---
layout: default
title: Octreotide
parent: Prédiction du modèle uniquement (L5)
nav_order: 552
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "octreotide"
predicted_indications: ["vulvar inverted follicular keratosis", "seborrheic keratosis"]
description: "Octreotide : nouvelle indication prédite, Kératose inverse folliculaire vulvaire (vulvar inverted follicular keratosis) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données l…"
---

# Octreotide
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **2** 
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

## Octreotide: Kératose inverse folliculaire vulvaire (vulvar inverted follicular keratosis)
{: .text-alpha }

## Résumé en Une Phrase

L'octréotide est un analogue de la somatostatine, initialement utilisé pour traiter l'acromégalie, l'hyperpituitarisme et le syndrome carcinoïde.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **kératose inverse folliculaire vulvaire**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Kératose inverse folliculaire vulvaire (vulvar inverted follicular keratosis) |
| Score de Prédiction TxGNN | 0.9958 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 18 sur 18) |
| Nombre d'AMM | 18 (valides : 18) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Octreotide (traduction non officielle) : « Sandostatin Injection exerce des actions pharmacologiques similaires à celles de l'hormone naturelle, la somatostatine. C'est un inhibiteur de la GH, du glucagon et de l'insuline encore plus puissant que la somatostatine. […] En raison de ces actions pharmacologiques, l'octréotide a été utilisé pour traiter les symptômes associés aux tumeurs carcinoïdes métastatiques (bouffées vasomotrices et diarrhée) et aux adénomes sécrétant du VIP (diarrhée aqueuse). » Texte original en anglais : "Sandostatin Injection exerts pharmacologic actions similar to the natural hormone, somatostatin. It is an even more potent inhibitor of GH, glucagon, and insulin than somatostatin. […] By virtue of these pharmacological actions, octreotide has been used to treat the symptoms associated with metastatic carcinoid tumors (flushing and diarrhea), and VIP secreting adenomas (watery diarrhea)." ([DailyMed: Sandostatin (octreotide acetate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e2c9856-1836-49f0-9472-4dbeeb408f39), version du 2026-07-22 ; consulté le 2026-11-19). Sur la base des informations connues, l'octréotide est un analogue de la somatostatine qui agit sur les récepteurs de la somatostatine (SSTR2/SSTR5) et freine la sécrétion de l'hormone de croissance (GH), de l'IGF-1 et d'autres hormones. Cette action explique son usage dans l'acromégalie et les tumeurs neuroendocrines sécrétantes.

Aucun lien pharmacologique plausible n'est établi entre ce mécanisme et une lésion épithéliale bénigne telle que la kératose inverse folliculaire. Une influence des voies de la somatostatine ou de l'IGF-1 sur la prolifération des kératinocytes peut être évoquée, mais elle reste spéculative. Le score élevé vient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Une seconde prédiction, la **kératose séborrhéique** (score 0,9955), présente les mêmes limites. Elle est étroitement apparentée à la kératose inverse folliculaire, et les deux prédictions ne sont vraisemblablement pas indépendantes. Cette affection étant bénigne et généralement traitée par de simples gestes locaux, le rapport bénéfice/risque d'un peptide systémique est défavorable sans données à l'appui.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Cinq exemples :

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69161760 | OCTREOTIDE HOSPIRA 100 microgrammes/1 mL, solution injectable | Solution injectable | PFIZER HOLDING FRANCE | Active |
| 61707595 | SANDOSTATINE 500 microgrammes/1 mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | NOVARTIS PHARMA | Active |
| 61881699 | SANDOSTATINE L.P. 30 mg, poudre et solvant pour suspension injectable | Poudre et solvant pour suspension injectable à libération p… | NOVARTIS PHARMA | Active |
| 65490897 | SIROCTID 0,05 mg/ml, solution injectable ou solution à diluer pour perfusion en seringue… | Solution injectable ou pour perfusion | CHEMI (ITALIE) | Active |
| 68949551 | SANDOSTATINE 50 microgrammes/1 mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | NOVARTIS PHARMA | Active |
| 62287824 | OCTREOTIDE HOSPIRA 50 microgrammes/1 mL, solution injectable | Solution injectable | PFIZER HOLDING FRANCE | Active |
| 66004031 | SANDOSTATINE 100 microgrammes/1 mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | NOVARTIS PHARMA | Active |
| 61426655 | SIROCTID 0,1 mg/ml, solution injectable ou solution à diluer pour perfusion en seringue p… | Solution injectable ou pour perfusion | CHEMI (ITALIE) | Active |
| 64369088 | OCTREOTIDE TEVA LP 30 mg, poudre et solvant pour suspension injectable à libération prolo… | Poudre et solvant pour suspension injectable à libération p… | TEVA (PAYS-BAS) | Active |
| 69869122 | SANDOSTATINE L.P. 20 mg, poudre et solvant pour suspension injectable | Poudre et solvant pour suspension injectable à libération p… | NOVARTIS PHARMA | Active |
| 66306542 | OCTREOTIDE ARROW 500 microgrammes/1 mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 66565153 | SIROCTID 0,5 mg/ml, solution injectable ou solution à diluer pour perfusion en seringue p… | Solution injectable ou pour perfusion | CHEMI (ITALIE) | Active |
| 65432189 | OCTREOTIDE TEVA LP 20 mg, poudre et solvant pour suspension injectable à libération prolo… | Poudre et solvant pour suspension injectable à libération p… | TEVA (PAYS-BAS) | Active |
| 65742661 | OCTREOTIDE ARROW 50 microgrammes/1 mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 65245613 | OCTREOTIDE ARROW 100 microgrammes/1 mL, solution injectable/pour perfusion | Solution injectable ou pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 65356777 | OCTREOTIDE TEVA LP 10 mg, poudre et solvant pour suspension injectable à libération prolo… | Poudre et solvant pour suspension injectable à libération p… | TEVA (PAYS-BAS) | Active |
| 63127541 | OCTREOTIDE HOSPIRA 500 microgrammes/1 mL, solution injectable | Solution injectable | PFIZER HOLDING FRANCE | Active |
| 64494476 | SANDOSTATINE L.P. 10 mg, poudre et solvant pour suspension injectable | Poudre et solvant pour suspension injectable à libération p… | NOVARTIS PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-octreotide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SIROCTID 0,1 mg/ml, solution injectable ou solution à diluer pour perfusion en seringue préremplie (code CIS 61426655), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Contrôle symptomatique et abaissement des taux plasmatiques de GH (hormone de croissance) et des taux d'IGF-1 chez des patients atteints d'acromégalie qui ne sont pas suffisamment contrôlés par la chirurgie ou la radiothérapie.
> SIROCTID est également indiqué chez les patients acromégales dont l’état de santé ne permet pas une intervention chirurgicale ou qui la refusent, et pendant la période transitoire précédant la complète efficacité de la radiothérapie.

Source : [SIROCTID 0,1 mg/ml, solution injectable ou solution à diluer pour perfusion en seringue préremplie — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61426655/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61426655 ; date d'AMM : 2009-08-10 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-octreotide-1 -->

## Cytotoxicité

Cette section est omise : l'octréotide n'est pas un médicament antinéoplasique cytotoxique. C'est un analogue peptidique de la somatostatine.

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

- **Contre-indications signalées par le graphe de connaissances** (et non issues du texte de la notice) : hyperglycémie, diabète sucré, acidocétose diabétique, hypoglycémie, hypothyroïdie (dont myxœdème et hypothyroïdie congénitale), cirrhose et maladie hépatique, maladie de la vésicule biliaire (lithiase cholédocienne, cholécystolithiase), iléus et occlusion intestinale, arrêt cardiaque soudain, maladie de la conduction cardiaque, insuffisance rénale et urémie, carence en vitamine B12.
- **Interactions médicamenteuses** : 272 interactions recensées. Les 20 premières sont de niveau modéré et concernent surtout les antidiabétiques (insulines, metformine, acarbose, sulfamides hypoglycémiants comme le glimépiride et le chlorpropamide, inhibiteurs du SGLT2 comme la canagliflozine, la dapagliflozine et l'empagliflozine, inhibiteurs de la DPP-4 comme l'alogliptine et la linagliptine, agonistes du GLP-1 comme le sémaglutide, le dulaglutide et l'albiglutide). L'octréotide modifie l'équilibre glycémique, d'où la nécessité d'une surveillance rapprochée de la glycémie en cas d'association.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique ni publication, et sans lien mécanistique plausible avec une lésion cutanée bénigne.
- Les données de sécurité de la notice sont absentes, ce qui bloque le dépistage de sécurité.

<!-- review:begin fr-lic-20261201s-octreotide-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 18 AMM françaises sur 18 sont valides et le médicament est commercialisé, mais les données de sécurité de la notice sont absentes, ce qui bloque le dépistage de sécurité. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-octreotide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice (site de l'ANSM).
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Mener une revue de la littérature pour détecter tout signal biologique reliant les récepteurs de la somatostatine ou l'IGF-1 aux kératoses.
- Vérifier la compatibilité de la voie d'administration (aujourd'hui uniquement injectable) avec une lésion cutanée bénigne.
- Réévaluer le rapport bénéfice/risque d'un traitement systémique pour une affection bénigne avant toute poursuite.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Sandostatin (octreotide acetate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e2c9856-1836-49f0-9472-4dbeeb408f39) |
| 2026-12-01 | « 18 AMM sur 18 valides, commercialisé » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SIROCTID 0,1 mg/ml, solution injectable ou solution à diluer pour perfusion en seringue préremplie est citée | Section sourcée ajoutée | [SIROCTID 0,1 mg/ml, solution injectable ou solution à diluer pour perfusion en seringue préremplie — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61426655/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

