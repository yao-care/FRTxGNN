---
layout: default
title: Cidofovir
parent: Prédiction du modèle uniquement (L5)
nav_order: 168
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Cidofovir : nouvelle indication prédite, Cholangite sclérosante (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM"
monitor_inn: "cidofovir"
predicted_indications: ["sclerosing cholangitis", "rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
---

# Cidofovir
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

## Cidofovir : D'une indication non renseignée à la Cholangite sclérosante
{: .text-alpha }

## Résumé en Une Phrase

Cidofovir est un analogue nucléotidique antiviral (inhibiteur de l'ADN polymérase) ; l'indication originale n'est pas renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **cholangite sclérosante**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction.
La prédiction repose uniquement sur le modèle (niveau de preuve L5).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM |
| Nouvelle Indication Prédite | Cholangite sclérosante |
| Score de Prédiction TxGNN | 0,9994 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cidofovir (traduction non officielle) : « Le cidofovir supprime la réplication du cytomégalovirus (CMV) par inhibition sélective de la synthèse de l'ADN viral. Les données biochimiques confirment l'inhibition sélective de l'ADN polymérase du CMV par le diphosphate de cidofovir, le métabolite intracellulaire actif du cidofovir. » Texte original en anglais : "Cidofovir suppresses cytomegalovirus (CMV) replication by selective inhibition of viral DNA synthesis. Biochemical data support selective inhibition of CMV DNA polymerase by cidofovir diphosphate, the active intracellular metabolite of cidofovir." ([DailyMed: Cidofovir (cidofovir anhydrous) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56541229-8c1a-4550-8951-2415ed08e7e9), version du 2021-04-15 ; consulté le 2026-11-19). Sur la base des informations connues, le cidofovir est un analogue nucléotidique inhibiteur de l'ADN polymérase virale, actif contre des virus à ADN (CMV, adénovirus, HPV). Son indication d'origine n'étant pas renseignée dans les données d'AMM, la relation avec la nouvelle indication ne peut pas être établie à partir de ces données.

Le lien mécanistique avec la cholangite sclérosante n'est pas étayé. Une connexion théorique ténue existe via les cholangiopathies associées au SIDA ou à une infection virale (CMV), mais elle n'est démontrée par aucune donnée fournie. Le score élevé (0,9994) est une prédiction de modèle et doit être interprété avec prudence.

Les autres indications prédites sont encore moins soutenues :
- **Polyarthrite rhumatoïde** (score 0,9982) : 5 publications ont été retrouvées, mais elles concernent le léflunomide dans l'infection à CMV après greffe, la toxicité rétinienne des médicaments et des verrues virales. Elles résultent probablement d'une association par mots-clés et ne prouvent pas que le cidofovir traite la polyarthrite rhumatoïde.
- **Syndrome de microphtalmie colobomateuse-dysplasie rhizomélique** (0,9962) et **syndrome de brachydactylie-syndactylie** (0,9949) : aucune justification mécanistique ; ces scores proviennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la cholangite sclérosante.

Pour la polyarthrite rhumatoïde (indication classée 2e), les publications retrouvées ne sont pas pertinentes pour l'efficacité du cidofovir :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31054984](https://pubmed.ncbi.nlm.nih.gov/31054984/) | 2019 | Cohorte/série de cas | Biol Blood Marrow Transplant | Léflunomide dans l'infection à CMV après greffe allogénique de cellules souches |
| [15489872](https://pubmed.ncbi.nlm.nih.gov/15489872/) | 2004 | Rapport de cas | Bone Marrow Transplant | Léflunomide dans une infection à CMV réfractaire après greffe de moelle |
| [16688677](https://pubmed.ncbi.nlm.nih.gov/16688677/) | 2006 | Rapport de cas | Klin Padiatr | Foscarnet + léflunomide dans l'infection à CMV réfractaire après greffe |
| [30888954](https://pubmed.ncbi.nlm.nih.gov/30888954/) | 2019 | Rapport de cas | Skinmed | Radiothérapie et hyperthermie dans des verrues vulgaires récalcitrantes |
| [15155152](https://pubmed.ncbi.nlm.nih.gov/15155152/) | 2004 | Revue | Expert Opin Drug Saf | Toxicité rétinienne des médicaments |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67633828 | CIDOFOVIR TILLOMED 75 mg/mL solution à diluer pour perfusion | Solution à diluer pour perfusion | TILLOMED PHARMA (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cidofovir-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CIDOFOVIR TILLOMED 75 mg/mL solution à diluer pour perfusion (code CIS 67633828), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Le cidofovir est indiqué dans le traitement de la rétinite à cytomégalovirus (CMV) chez les adultes atteints de syndrome d’immunodéficience acquise (SIDA) ne présentant pas d’insuffisance rénale. Il ne doit être utilisé que lorsque les autres thérapeutiques sont considérées comme inappropriées..

Source : [CIDOFOVIR TILLOMED 75 mg/mL solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67633828/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 67633828 ; date d'AMM : 2020-12-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cidofovir-1 -->

## Cytotoxicité

Le cidofovir est un antiviral et non un antinéoplasique ; cette section n'est pas applicable.

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : maladie rénale, pyourètre, trouble acidosique, acidose lactique acquise.
- **Interactions médicamenteuses** : 55 interactions recensées. Parmi les principales, de niveau **majeur** :
  - Amphotéricine B (y compris formes lipidique, sulfate de cholestéryle et liposomale)
  - Aminosides et apparentés : kanamycine, néomycine, streptomycine
  - Polymyxine B, vancomycine
  - Dérivés de la mésalazine : mésalazine, balsalazide, olsalazine, sulfasalazine
  - Déférasirox, déféroxamine
  - Produits de contraste et radiopharmaceutiques iodés : diatrizoate, iodipamide, iobenguane (I-131)
  - De niveau **modéré** : exénatide, trospium

Ces interactions évoquent surtout un risque additif de néphrotoxicité, point à vérifier dans la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai clinique ni publication pertinente. Le lien mécanistique est non démontré, les données de sécurité de la notice sont manquantes (lacune bloquante).

<!-- review:begin fr-lic-20261106-cidofovir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le lien mécanistique est non démontré, les données de sécurité de la notice sont manquantes (lacune bloquante) et la seule AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cidofovir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), lacune bloquante pour le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Clarifier l'indication originale
- Rechercher des études précliniques ou observationnelles reliant le cidofovir à la cholangite sclérosante (par ex. cholangiopathie virale/CMV)
- Évaluer la compatibilité de la voie d'administration et le risque de néphrotoxicité, compte tenu des contre-indications rénales issues du graphe de connaissances

<!-- review:begin fr-lic-20261106-cidofovir-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier l'indication originale et la raison de l'annulation de l'AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cidofovir-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et la seule AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et la raison de l'annulation de l'AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cidofovir (cidofovir anhydrous) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56541229-8c1a-4550-8951-2415ed08e7e9) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CIDOFOVIR TILLOMED 75 mg/mL solution à diluer pour perfusion est citée | Section sourcée ajoutée | [CIDOFOVIR TILLOMED 75 mg/mL solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67633828/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

