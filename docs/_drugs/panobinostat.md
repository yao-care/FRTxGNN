---
layout: default
title: Panobinostat
parent: Preuves élevées (L1-L2)
nav_order: 576
evidence_level: L2
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "panobinostat"
predicted_indications: ["myeloid leukemia"]
description: "Panobinostat : nouvelle indication prédite, Leucémie myéloïde (myeloid leukemia) (niveau de preuve L2). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Panobinostat
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **1** 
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

## Panobinostat: Leucémie myéloïde (myeloid leukemia)
{: .text-alpha }

## Résumé en Une Phrase

Le panobinostat est un inhibiteur des histone désacétylases (HDAC), initialement utilisé pour le traitement du myélome multiple (myélome à plasmocytes) et des lymphomes cutanés à cellules T.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **leucémie myéloïde**,
avec **16 essais cliniques** et **20 publications** recensés actuellement, dont aucun essai de phase 3 n'a produit de résultats d'efficacité.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Leucémie myéloïde (myeloid leukemia) |
| Score de Prédiction TxGNN | 0.9970 |
| Niveau de Preuve | L2 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

<!-- review:begin fr-lic-20261112-panobinostat-1 -->

> **Correction de vérification (2026-11-12)**: Texte initial : « en France (AMM annulées) » Supprimé : d'après la BDPM (données du 2026-11-09), les 3 AMM de panobinostat sont actives ; aucune n'est annulée. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261112-panobinostat-1 -->

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Panobinostat est (traduction non officielle) : « Inhibiteur des histone désacétylases ». Texte original en anglais : "Histone deacetylase inhibitor" ([ChEMBL CHEMBL3545368 (panobinostat lactate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545368), CC BY-SA 3.0 ; consulté le 2026-12-01). Sur la base des connaissances établies, le panobinostat est un inhibiteur pan-HDAC (de large spectre), dont l'efficacité dans le myélome multiple a été démontrée, et qui pourrait mécanistiquement s'appliquer à la leucémie myéloïde.

Dans la leucémie myéloïde aiguë (LAM), les anomalies de la régulation épigénétique, dont la désacétylation des histones, contribuent au blocage de la différenciation et à l'extinction de gènes suppresseurs de tumeur. L'inhibition des HDAC peut restaurer l'acétylation des histones, induire la différenciation et l'apoptose, et agir en synergie avec les agents hypométhylants (par ex. l'azacitidine) et la chimiothérapie cytotoxique.

La littérature préclinique rapporte aussi une activité dans des modèles résistants au bortézomib, ainsi qu'une activation épigénétique des cellules dendritiques plasmacytoïdes favorisant la différenciation des cellules de LAM. Le score TxGNN très élevé est cohérent avec ce raisonnement, mais ne suffit pas à établir un bénéfice clinique.

## Preuves d'Essais Cliniques

Les 10 essais les plus pertinents parmi les 16 recensés :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00946647](https://clinicaltrials.gov/study/NCT00946647) | Phase 1b/2 | Terminé | 113 | Panobinostat + azacitidine versus azacitidine seule dans le SMD, la LMMC ou la LAM ; recueil de données préliminaires d'efficacité et de sécurité |
| [NCT04326764](https://clinicaltrials.gov/study/NCT04326764) | Phase 3 | Arrêté | 52 | Traitement d'entretien par panobinostat + perfusions de lymphocytes du donneur après allogreffe dans la LAM/SMD à haut risque ; arrêté précocement, sans résultats d'efficacité fournis |
| [NCT01242774](https://clinicaltrials.gov/study/NCT01242774) | Phase 1b | Terminé | 46 | Recherche de dose du panobinostat avec idarubicine et cytarabine (induction) dans la LAM à haut risque |
| [NCT00840346](https://clinicaltrials.gov/study/NCT00840346) | Phase 1/2 | Terminé | 46 | Panobinostat + idarubicine + cytarabine chez les ≥ 65 ans avec LAM nouvellement diagnostiquée ; étude à bras unique |
| [NCT00880269](https://clinicaltrials.gov/study/NCT00880269) | Phase 2 | Terminé | 59 | Panobinostat oral en monothérapie dans la LAM réfractaire (de novo ou secondaire) |
| [NCT00691938](https://clinicaltrials.gov/study/NCT00691938) | Phase 1/2 | Terminé | 52 | Panobinostat + décitabine chez les ≥ 60 ans avec SMD à haut risque ou LAM |
| [NCT01055483](https://clinicaltrials.gov/study/NCT01055483) | Phase 1b | Terminé | 59 | Recherche de dose avec Ara-C et mitoxantrone en rattrapage de LAM en rechute/réfractaire |
| [NCT01451268](https://clinicaltrials.gov/study/NCT01451268) | Phase 1/2 | Statut inconnu | 62 | Traitement d'entretien oral après allogreffe dans le SMD/la LAM à haut risque (PANOBEST) ; complétude des données incertaine |
| [NCT01463046](https://clinicaltrials.gov/study/NCT01463046) | Phase 1 | Terminé | 29 | Recherche de dose avec cytarabine et daunorubicine chez les sujets âgés avec LAM non traitée ou SMD avancé |
| [NCT02676323](https://clinicaltrials.gov/study/NCT02676323) | Phase 1 | Arrêté | 19 | Panobinostat + fludarabine + cytarabine chez l'enfant avec LAM/SMD en rechute ou réfractaire ; petit effectif, arrêt précoce |

D'autres essais complètent ce tableau : étude pédiatrique de phase 1 sur les hémopathies réfractaires (NCT01321346, 30 patients), essais dans la leucémie myéloïde chronique (NCT00449761, NCT00451035, NCT00686218), essai de phase 4 de sécurité à long terme avec le ruxolitinib (NCT02386800, 279 patients) et quelques essais de très petite taille ou peu informatifs.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [24413064](https://pubmed.ncbi.nlm.nih.gov/24413064/) | 2014 | Phase Ib/II | Blood Cancer J | Panobinostat + azacitidine chez 39 patients (29 LAM, 10 SMD) naïfs de chimiothérapie intensive ; dose maximale tolérée et efficacité préliminaire |
| [32809242](https://pubmed.ncbi.nlm.nih.gov/32809242/) | 2020 | Étude clinique | Cancer | Sécurité, pharmacocinétique et pharmacodynamie du panobinostat chez l'enfant, l'adolescent et le jeune adulte avec LAM en rechute |
| [27485472](https://pubmed.ncbi.nlm.nih.gov/27485472/) | 2016 | Revue | Expert Opin Investig Drugs | Revue du panobinostat dans la LAM, fondée sur la dérégulation épigénétique |
| [23826641](https://pubmed.ncbi.nlm.nih.gov/23826641/) | 2013 | Revue | Expert Opin Investig Drugs | Panobinostat dans les hémopathies lymphoïdes et myéloïdes |
| [31739588](https://pubmed.ncbi.nlm.nih.gov/31739588/) | 2019 | Revue | Cancers | Place des inhibiteurs de HDAC dans la LAM |
| [35311997](https://pubmed.ncbi.nlm.nih.gov/35311997/) | 2022 | Préclinique (mécanistique) | Cancer Discov | L'effet différenciant du panobinostat dans la LAM requiert l'activation des cellules dendritiques plasmacytoïdes (voie IFNAR) |
| [25612941](https://pubmed.ncbi.nlm.nih.gov/25612941/) | 2015 | Préclinique | Leuk Res | Efficacité de l'association panobinostat + marizomib dans la LAM et les modèles résistants au bortézomib |
| [27725868](https://pubmed.ncbi.nlm.nih.gov/27725868/) | 2016 | Préclinique (ex vivo) | Am J Transl Res | Synergie antileucémique entre ABT-199 (vénétoclax) et panobinostat |
| [26529495](https://pubmed.ncbi.nlm.nih.gov/26529495/) | 2015 | Préclinique (ex vivo) | Cancer Biol Ther | Synergie entre panobinostat et MK-1775 (inhibiteur de Wee1) dans la LAM |
| [38965693](https://pubmed.ncbi.nlm.nih.gov/38965693/) | 2024 | Recommandations | Pediatr Blood Cancer | Recommandations sur la leucémie myéloïde de l'enfant trisomique 21 en rechute ; azacitidine ± panobinostat parmi les options (pertinence indirecte) |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60937038 | FARYDAK 15 mg, gélule | Gélule | PHARMAAND (AUTRICHE) | Active |
| 65638805 | FARYDAK 10 mg, gélule | Gélule | PHARMAAND (AUTRICHE) | Active |
| 62990388 | FARYDAK 20 mg, gélule | Gélule | PHARMAAND (AUTRICHE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-panobinostat-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FARYDAK 15 mg, gélule (code CIS 60937038), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Farydak, en association avec le bortézomib et la dexaméthasone, est indiqué pour le traitement des patients adultes atteints de myélome multiple en rechute et/ou réfractaire ayant déjà reçu au moins deux lignes de traitement antérieur incluant du bortézomib et un agent immunomodulateur.

Source : [FARYDAK 15 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/farydak-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60937038 ; date d'AMM : 2015-08-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-panobinostat-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée épigénétique (inhibiteur pan-HDAC), antinéoplasique |
| Risque de Myélosuppression | Élevé (thrombopénie et neutropénie attendues avec cette classe ; à confirmer dans la notice) |
| Classification d'Émétogénicité | Moyenne (à confirmer dans la notice) |
| Éléments de Surveillance | NFS avec différentielle et plaquettes, électrolytes, fonction hépatique et rénale, ECG (allongement de l'intervalle QT) |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 527 interactions ont été recensées. Parmi les exemples :
  - **Majeures** : acide acétylsalicylique, clarithromycine, lévofloxacine, dolasétron, palonosétron, éliglustat, acide picosulfurique, macrogol (3350 avec électrolytes), sulfate de sodium
  - **Modérées** : famotidine, cimétidine, lopéramide, aprépitant, dexaméthasone, bisacodyl, métoclopramide, naltrexone, métréleptine, miconazole
  - **Mineure** : métronidazole

Les interactions de niveau majeur, notamment avec les médicaments allongeant le QT (dolasétron, palonosétron, lévofloxacine, clarithromycine), appellent une vigilance particulière.

Veuillez consulter la notice pour les autres informations de sécurité (mises en garde et contre-indications).

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves cliniques se limitent à des essais de phase 1 et 2, dont un essai de phase 2 randomisé ouvert (L2) ; l'unique essai de phase 3 a été arrêté sans résultats d'efficacité.

<!-- review:begin fr-lic-20261106-panobinostat-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les preuves cliniques se limitent à des essais de phase 1 et 2, dont un essai de phase 2 randomisé ouvert (L2) ; l'unique essai de phase 3 a été arrêté sans résultats d'efficacité. Par ailleurs, les trois AMM françaises sont annulées et les données de sécurité de la notice sont absentes, ce qui bloque le criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-panobinostat-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice auprès de l'ANSM
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Examiner les taux de réponse et de survie des essais NCT00946647, NCT00880269 et NCT00840346
- Préciser la population cible (LAM, SMD, LMC) et vérifier la spécificité de la maladie des essais classés B/C
- Clarifier les raisons de l'arrêt de NCT04326764 et évaluer les possibilités d'accès au médicament en France
- Établir un plan de surveillance de la sécurité, notamment cardiaque (QT) et hématologique

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Par ailleurs, les trois AMM françaises sont annulées et les données de sécurité de la notice sont absentes, ce qui bloque le criblage de séc » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Supprimé : « (AMM annulées) » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL3545368 (panobinostat lactate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545368) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FARYDAK 15 mg, gélule est citée | Section sourcée ajoutée | [FARYDAK 15 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/farydak-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

