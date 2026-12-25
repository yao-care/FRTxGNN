---
layout: default
title: Filgrastim
parent: Prédiction du modèle uniquement (L5)
nav_order: 326
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "FILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "C1 inhibitor deficiency", "serpinopathy with toxic serpin polymerization", "fetal and neonatal alloimmune thrombocytopenia", "platelet-type bleeding disorder"]
description: "Filgrastim : nouvelle indication prédite, Primary release disorder of platelets (niveau de preuve L5). En France, AMM dans la BDPM : 18 (valides : 18)"
---

# Filgrastim
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **10** 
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

## Filgrastim: Primary release disorder of platelets
{: .text-alpha }

## Résumé en Une Phrase

Filgrastim (G-CSF) est un facteur de croissance de la lignée myéloïde, initialement utilisé dans les neutropénies constitutionnelles, dont la neutropénie congénitale sévère.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **trouble hémorragique de type plaquettaire** (rang 10 des prédictions), mais **aucune publication** n'étaye cette piste et **7 essais cliniques** seulement, tous indirects (greffe de cellules souches où le filgrastim est probablement un traitement de soutien), y sont associés.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Primary release disorder of platelets |
| Score de Prédiction TxGNN | 1.0000 |
| Niveau de Preuve | L5 (rang 1) ; L4 pour le rang 10 |
| Statut de Marché en France | Commercialisé (autorisations valides : 18 sur 18) |
| Nombre d'AMM | 18 (valides : 18) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Filgrastim (traduction non officielle) : « Les facteurs de croissance hématopoïétiques sont des glycoprotéines qui agissent sur les cellules hématopoïétiques en se liant à des récepteurs spécifiques de la surface cellulaire et en stimulant la prolifération, l'engagement dans la différenciation et une certaine activation fonctionnelle des cellules matures. Le G-CSF endogène est un facteur de croissance hématopoïétique spécifique de lignée qui est produit par les monocytes, les fibroblastes et les cellules endothéliales. » Texte original en anglais : "Colony-stimulating factors are glycoproteins which act on hematopoietic cells by binding to specific cell surface receptors and stimulating proliferation‚ differentiation commitment‚ and some end-cell functional activation. Endogenous G-CSF is a lineage-specific colony-stimulating factor that is produced by monocytes‚ fibroblasts, and endothelial cells." ([DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7), version du 2026-11-10 ; consulté le 2026-11-19). D'après les connaissances générales, le filgrastim est un facteur de stimulation des colonies de granulocytes (G-CSF) qui favorise la prolifération et la différenciation des progéniteurs de neutrophiles. Son efficacité est établie dans les neutropénies, mais il n'agit pas directement sur la fonction ou la production des plaquettes.

Pour les prédictions classées en tête, aucun lien mécanistique plausible n'est identifié :
- **Trouble primaire de la sécrétion plaquettaire** : G-CSF n'a pas d'effet connu sur la sécrétion des granules ni sur la signalisation plaquettaire.
- **Pseudo-maladie de von Willebrand** : trouble par gain de fonction de la GPIb-alpha ; G-CSF ne cible pas l'axe GPIb-IX-V/VWF.
- **Thrombasthénie de Glanzmann** : défaut de l'intégrine αIIbβ3, non corrigé par G-CSF. Il peut seulement servir de soutien (mobilisation ou prise de greffe) lors d'une greffe de cellules souches, ce qui n'est pas un effet thérapeutique.
- **Autres prédictions** (syndrome de Scott, défaut du récepteur du collagène, déficit en inhibiteur de C1, serpinopathies, thrombopénie néonatale alloimmune) : aucune relation pharmacologique identifiée ; les scores élevés proviennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises par le modèle entre maladies apparentées, et non un lien biologique.

Le score élevé du modèle est donc une prédiction purement computationnelle, sans appui expérimental ou clinique.

## Preuves d'Essais Cliniques

Aucun essai n'est enregistré pour la prédiction de rang 1. Pour la prédiction de rang 10 (trouble hémorragique de type plaquettaire), les essais suivants sont associés. Ils portent tous sur des greffes de cellules souches dans des hémopathies, où le filgrastim est vraisemblablement un traitement de soutien ; ils ne démontrent pas d'effet sur un trouble plaquettaire.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00296023](https://clinicaltrials.gov/study/NCT00296023) | NA | Terminé | 25 | Greffe allogénique de cellules souches périphériques à faible dose dans des hémopathies malignes de bas grade à haut risque |
| [NCT00004232](https://clinicaltrials.gov/study/NCT00004232) | Phase 1 | Terminé | Non renseignée | Augmentation de la moelle par cellules CD34 enrichies pour greffe allogénique dans les hémopathies malignes |
| [NCT00054236](https://clinicaltrials.gov/study/NCT00054236) | Phase 1 | Terminé | 55 | Greffe de plusieurs unités de sang de cordon après conditionnement non myéloablatif (hémopathies, aplasie médullaire sévère) |
| [NCT00301912](https://clinicaltrials.gov/study/NCT00301912) | Phase 2 | Retiré | 0 | Busulfan/fludarabine avant greffe de donneur non apparenté ; aucune donnée exploitable |
| [NCT00295997](https://clinicaltrials.gov/study/NCT00295997) | NA | Inconnu | 35 | Greffe allogénique non myéloablative (donneurs non apparentés) dans hémopathies malignes, cancer du rein et aplasie médullaire |
| [NCT00080925](https://clinicaltrials.gov/study/NCT00080925) | Phase 1 | Terminé | 20 | Greffe haplo-identique déplétée en lymphocytes T à intensité réduite |
| [NCT00004904](https://clinicaltrials.gov/study/NCT00004904) | Phase 1 | Terminé | Non renseignée | Greffe de donneur partiellement compatible déplétée en lymphocytes T avec cellules « veto » CD34 |

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le statut des AMM figure dans l'Aperçu rapide. Le texte d'indication approuvée n'est pas disponible dans les données compilées. Les AMM recensées figurent dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261124-filgrastim-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 16 AMM sont valides (16 sur 16). » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-filgrastim-1 -->

<!-- review:begin fr-lic-20261124-filgrastim-3 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 5 premières AMM sont listées ci-dessous (sur 16). » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Le tableau des AMM de cette page est désormais généré à partir des données BDPM ; la mention du nombre d'AMM affichées dans l'ancien tableau et les nombres d'AMM écrits en dur sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-filgrastim-3 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60670037 | ZARZIO 30 MU/0,5 mL, solution injectable ou pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | SANDOZ (AUTRICHE) | Active |
| 66749096 | NEUPOGEN 48 MU/0,5 mL (0,96 mg/mL), solution injectable en seringue préremplie | Solution injectable | AMGEN EUROPE | Active |
| 69287684 | NIVESTIM 30 MU/0,5 ml, solution injectable/pour perfusion | Solution injectable ou pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 69225686 | NEUPOGEN 30 MU (0,3 mg/mL), solution injectable | Solution injectable | AMGEN EUROPE | Active |
| 65313021 | TEVAGRASTIM 48 MUI/0,8 ml, solution injectable ou pour perfusion | Solution injectable ou pour perfusion | TEVA (ALLEMAGNE) | Active |
| 60514839 | ZARZIO 48 MU/0,5 mL, solution injectable ou pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | SANDOZ (AUTRICHE) | Active |
| 69908842 | NIVESTIM 48 MU/0,5 ml, solution injectable/pour perfusion | Solution injectable ou pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 65387858 | NIVESTIM 12 MU/0,2 ml, solution injectable/pour perfusion | Solution injectable ou pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 63909873 | ACCOFIL 70 MU/0,73 ml, solution injectable ou pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 60812344 | ACCOFIL 48 MU/0,5 ml, solution injectable ou pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 61823354 | ACCOFIL 12 MU/0,2 ml, solution injectable ou pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 66663761 | NEUPOGEN 30 MU/0,5 mL (0,6 mg/mL), solution injectable en seringue préremplie | Solution injectable | AMGEN EUROPE | Active |
| 62542883 | RATIOGRASTIM 30 MUI/0,5 ml, solution injectable ou pour perfusion | Solution injectable ou pour perfusion | RATIOPHARM (ALLEMAGNE) | Active |
| 63213271 | RATIOGRASTIM 48 MUI/0,8 ml, solution injectable ou pour perfusion | Solution injectable ou pour perfusion | RATIOPHARM (ALLEMAGNE) | Active |
| 60583187 | TEVAGRASTIM 30 MUI/0,5 ml, solution injectable ou pour perfusion | Solution injectable ou pour perfusion | TEVA (ALLEMAGNE) | Active |
| 68056062 | ACCOFIL 30 MU/0,5 ml, solution injectable ou pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 60612685 | ZEFYLTI 48 MU/0,5 mL, solution injectable/pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | CURATEQ BIOLOGICS (MALTE) | Active |
| 66491564 | ZEFYLTI 30 MU/0,5 mL, solution injectable/pour perfusion en seringue préremplie | Solution injectable ou pour perfusion | CURATEQ BIOLOGICS (MALTE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-filgrastim-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZARZIO 48 MU/0,5 mL, solution injectable ou pour perfusion en seringue préremplie (code CIS 60514839), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> - Réduction de la durée des neutropénies et de l’incidence des neutropénies fébriles chez les patients traités par une chimiothérapie cytotoxique pour un cancer (à l’exception des leucémies myéloïdes chroniques et des syndromes myélodysplasiques) et réduction de la durée des neutropénies chez les patients recevant une thérapie myélosuppressive suivie d’une greffe de moelle osseuse et présentant un risque accru de neutropénie sévère prolongée.
> L’innocuité et l’efficacité du filgrastim sont similaires chez l’adulte et chez l’enfant recevant une chimiothérapie cytotoxique.

Source : [ZARZIO 48 MU/0,5 mL, solution injectable ou pour perfusion en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zarzio-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60514839 ; date d'AMM : 2009-02-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-filgrastim-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 100 interactions ont été recensées, dont les premières de niveau modéré (source DDInter) : iobenguane (I-131), fludésoxyglucose (18F), ibritumomab tiuxétan, tositumomab (avec ou sans I-131), lévamisole, triméetrexate, mercaptopurine, abémaciclib, paclitaxel, acalabrutinib, aldesleukine, alemtuzumab, altrétamine, trioxyde d'arsenic, asparaginase, avapritinib, azacitidine, belantamab mafodotin, bendamustine. Il s'agit surtout d'agents antinéoplasiques et de radiopharmaceutiques.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les prédictions proviennent uniquement du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises entre maladies apparentées, et non une preuve biologique (niveau L5 pour la plupart ; L4 pour le rang 10) : aucun lien mécanistique plausible, aucune publication, et des essais seulement indirects où le filgrastim est un soutien de greffe. Par ailleurs, le médicament dispose d'AMM valides en France (statut des AMM : voir l'Aperçu rapide) et les données de sécurité de la notice sont absentes (lacune bloquante).

<!-- review:begin fr-lic-20261124-filgrastim-2 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « les 16 AMM françaises sont valides (16 sur 16) » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-filgrastim-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice (site de l'ANSM) pour permettre le criblage de sécurité
- Obtenir les données sur le mécanisme d'action (DrugBank)
- Réaliser une revue de la littérature ciblée sur les troubles plaquettaires et le G-CSF
- Établir un rationnel biologique ou des données précliniques avant tout essai clinique
- Vérifier la disponibilité actuelle du filgrastim en France

<!-- review:begin fr-lic-20261106-filgrastim-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier la disponibilité actuelle du filgrastim en France (statut des AMM annulées, voies d'administration) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-filgrastim-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (statut des AMM annulées, voies d'administration) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZARZIO 48 MU/0,5 mL, solution injectable ou pour perfusion en seringue préremplie est citée | Section sourcée ajoutée | [ZARZIO 48 MU/0,5 mL, solution injectable ou pour perfusion en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zarzio-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

