---
layout: default
title: Sirolimus
parent: Prédiction du modèle uniquement (L5)
nav_order: 707
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "SIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
description: "Sirolimus : nouvelle indication prédite, Liposarcome (liposarcoma) (niveau de preuve L5). En France, AMM dans la BDPM : 4 (valides : 4)"
---

# Sirolimus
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

## Sirolimus: Liposarcome (liposarcoma)
{: .text-alpha }

## Résumé en Une Phrase

Le sirolimus est un inhibiteur de mTOR (cible de la rapamycine), utilisé notamment en transplantation rénale.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **liposarcome (liposarcoma)**, mais aucune publication ne teste directement le sirolimus dans cette maladie : un seul essai clinique de Phase 2 (NCT02821507) est enregistré, sans résultats publiés. Le niveau de preuve reste donc **L5**.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Liposarcome (liposarcoma) |
| Score de Prédiction TxGNN | 0.9989 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Sirolimus (traduction non officielle) : « Le sirolimus contenu dans FYARRO est un inhibiteur de la kinase cible mécanistique de la rapamycine (mTOR, anciennement appelée cible de la rapamycine chez les mammifères). mTOR, une sérine thréonine kinase, se situe en aval de la voie PI3K/AKT, contrôle des processus cellulaires clés tels que la survie, la croissance et la prolifération cellulaires, et est fréquemment dérégulée dans plusieurs cancers humains. Dans les cellules, le sirolimus se lie à l'immunophiline, la protéine de liaison FK-12 (FKBP-12), pour générer un complexe immunosuppresseur. » Texte original en anglais : "Sirolimus in FYARRO is an inhibitor of mechanistic target of rapamycin kinase (mTOR, previously known as mammalian target of rapamycin). mTOR, a serine threonine kinase, is downstream of the PI3K/AKT pathway, controls key cellular processes such as cell survival, growth, and proliferation, and is commonly dysregulated in several human cancers. In cells, sirolimus binds to the immunophilin, FK Binding Protein-12 (FKBP-12), to generate an immunosuppressive complex." ([DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf), version du 2026-09-09 ; consulté le 2026-11-19). D'après les connaissances générales, le sirolimus inhibe le complexe mTORC1, un régulateur central de la croissance et de la prolifération cellulaires.

Une activation de la voie PI3K/AKT/mTOR est décrite dans les sarcomes des tissus mous, dont le liposarcome. Il est donc plausible, sur le plan biologique, qu'un inhibiteur de mTOR freine la croissance de ces tumeurs.

Cette hypothèse reste toutefois indirecte. Les travaux disponibles sont des revues sur les thérapies ciblées des sarcomes, ainsi que des études chez des transplantés rénaux suggérant un moindre risque de cancer sous sirolimus. Celles-ci ne portent pas sur le traitement du liposarcome.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | Terminé | 70 | Essai à bras unique évaluant l'association sirolimus + cyclophosphamide dans le liposarcome myxoïde et le chondrosarcome métastatiques ou non résécables. Sans bras témoin, l'effet du sirolimus seul ne peut être isolé ; aucun résultat publié ou affiché. |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Revue | Cancers | Panorama des nouveaux traitements des sarcomes des tissus mous ; ne démontre pas d'effet du sirolimus dans le liposarcome |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Revue | Current Opinion in Oncology | Essais récents d'agents ciblés dans les sarcomes avancés |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Revue | Bulletin du Cancer | Traitements ciblés des tumeurs rares du tissu conjonctif et des sarcomes |
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | ECR (analyse secondaire) | J Am Soc Nephrol | Moindre risque de cancer sous sirolimus après sevrage de la ciclosporine en transplantation rénale (soutien indirect) |
| [26093731](https://pubmed.ncbi.nlm.nih.gov/26093731/) | 2015 | Revue | Transplantation Proceedings | Dépistage des cancers chez les transplantés rénaux sous immunosuppresseurs |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61752409 | RAPAMUNE 1 mg/ml, solution buvable | Solution buvable | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 64597615 | RAPAMUNE 1 mg, comprimé enrobé | Comprimé enrobé | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 65164182 | RAPAMUNE 2 mg, comprimé enrobé | Comprimé enrobé | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 69171174 | RAPAMUNE 0,5 mg, comprimé enrobé | Comprimé enrobé | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le statut à jour des AMM du sirolimus figure dans l'Aperçu rapide et dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261201s-sirolimus-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le sirolimus est commercialisé en France ; les quatre AMM sont valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-sirolimus-1 -->

<!-- review:begin fr-lsmpc-20261225-sirolimus-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RAPAMUNE 1 mg/ml, solution buvable (code CIS 61752409), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Rapamune est indiqué chez les patients adultes présentant un risque immunologique faible à modéré recevant une transplantation rénale, en prévention du rejet d’organe. Il est recommandé d’initier le traitement par Rapamune en association avec la ciclosporine microémulsion et les corticoïdes pendant 2 à 3 mois. Rapamune peut être poursuivi en traitement d’entretien avec des corticoïdes seulement si la ciclosporine microémulsion peut être arrêtée progressivement (voir rubriques 4.2 et 5.1).

Source : [RAPAMUNE 1 mg/ml, solution buvable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/rapamune-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61752409 ; date d'AMM : 2001-03-13 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sirolimus-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de mTOR) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Numération formule sanguine, fonction hépatique et rénale, bilan lipidique et glycémie |
| Protection de Manipulation | Veuillez consulter la notice |

## Considérations de Sécurité

**Interactions médicamenteuses** (100 interactions recensées ; exemples) :
- Majeures : amphotéricine B (et sa forme lipidique), mésalazine, balsalazide, clarithromycine
- Modérées : acarbose, metformine, pioglitazone, canagliflozine, dapagliflozine, alogliptine, albiglutide, chlorpropamide, cimétidine, aprépitant, hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées ; veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Aucune étude publiée ne teste le sirolimus dans le liposarcome ; le seul essai (Phase 2, bras unique, en association) n'a pas de résultats disponibles. Le score élevé du modèle (0,9989) ne suffit pas à lui seul.

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir les résultats de l'essai NCT02821507 et préciser la contribution propre du sirolimus
- Données sur le mécanisme d'action et sur les sous-types de liposarcome concernés
- Mises en garde et contre-indications issues de la notice
- Plan de surveillance de sécurité (infections, métabolisme lipidique et glucidique, fonction rénale et hépatique)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-01 | « les quatre AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RAPAMUNE 1 mg/ml, solution buvable est citée | Section sourcée ajoutée | [RAPAMUNE 1 mg/ml, solution buvable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/rapamune-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

