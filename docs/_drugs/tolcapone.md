---
layout: default
title: Tolcapone
parent: Prédiction du modèle uniquement (L5)
nav_order: 771
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "TOLCAPONE"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "Lewy body dementia", "X-linked intellectual disability-ataxia-apraxia syndrome", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "X-linked intellectual disability-cerebellar hypoplasia syndrome", "paralysis agitans, juvenile, of Hunt"]
description: "Tolcapone : nouvelle indication prédite, Encéphalite subaiguë de Rasmussen (Rasmussen subacute encephalitis) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Tolcapone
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

## Tolcapone: Encéphalite subaiguë de Rasmussen (Rasmussen subacute encephalitis)
{: .text-alpha }

## Résumé en Une Phrase

Tolcapone est un inhibiteur de la COMT (catéchol-O-méthyltransférase), initialement utilisé dans le traitement de la **maladie de Parkinson**.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**encéphalite subaiguë de Rasmussen**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Encéphalite subaiguë de Rasmussen (Rasmussen subacute encephalitis) |
| Score de Prédiction TxGNN | 0.9993 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Tolcapone (traduction non officielle) : « La tolcapone est un inhibiteur sélectif et réversible de la catéchol- O -méthyltransférase (COMT). Chez les mammifères, la COMT est distribuée dans divers organes. Les activités les plus élevées se trouvent dans le foie et le rein. La COMT est également présente dans le cœur, le poumon, les muscles lisses et squelettiques, le tractus intestinal, les organes reproducteurs, diverses glandes, le tissu adipeux, la peau, les cellules sanguines et les tissus neuronaux, en particulier dans les cellules gliales. » Texte original en anglais : "Tolcapone is a selective and reversible inhibitor of catechol- O -methyltransferase (COMT). In mammals, COMT is distributed throughout various organs. The highest activities are in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells and neuronal tissues, especially in glial cells." ([DailyMed: Tasmar (tolcapone) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0e47a9d-78e7-4523-983a-aa259f221736), version du 2020-10-02 ; consulté le 2026-11-19). Sur la base des informations connues, tolcapone est un inhibiteur de la COMT, enzyme qui dégrade les catécholamines dont la lévodopa. Son efficacité dans la maladie de Parkinson repose sur le prolongement de l'action de la dopamine.

Pour l'encéphalite de Rasmussen, aucun lien mécanistique n'est étayé. Cette maladie est une encéphalite focale chronique à médiation immunitaire, et l'inhibition de la COMT n'y a pas de rôle établi. Le score élevé du modèle reflète une prédiction computationnelle, non une preuve biologique ou clinique.

Il convient de noter que d'autres candidats de la liste de prédictions sont plus plausibles sur le plan biologique, notamment la **démence à corps de Lewy** (rang 6), qui partage avec la maladie de Parkinson le dysfonctionnement dopaminergique et la pathologie de l'α-synucléine, ainsi que le **parkinsonisme juvénile de Hunt** (rang 10), terme historique qui recoupe probablement les indications parkinsoniennes déjà connues plutôt qu'un véritable signal de repositionnement.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour l'encéphalite de Rasmussen.

À titre informatif, une seule publication a été retrouvée pour un autre candidat (démence à corps de Lewy) : il s'agit d'un modèle préclinique in vitro, sans valeur de preuve clinique pour tolcapone.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39259788](https://pubmed.ncbi.nlm.nih.gov/39259788/) | 2024 | Préclinique (organoïdes dérivés d'iPSC) | Science Advances | Modélisation de la maladie à corps de Lewy avec des organoïdes corticaux porteurs d'une triplication de SNCA et identification de médicaments thérapeutiques candidats |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67077388 | TASMAR 100 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS HEALTHCARE (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-tolcapone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TASMAR 100 mg, comprimé pelliculé (code CIS 67077388), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Tasmar est indiqué en association à la lévodopa/bensérazide ou à la lévodopa/carbidopa dans le traitement de la maladie de Parkinson idiopathique avec des fluctuations motrices répondant à la lévodopa, et qui n'ont pas répondu ou ont été intolérants à d'autres inhibiteurs de la catéchol-O- méthyltransférase COMT (voir rubrique 5.1). En raison du risque d'insuffisance hépatique aiguë, potentiellement mortelle, Tasmar ne doit pas être considéré comme un traitement d’appoint de la lévodopa/bensérazide ou de la lévodopa/carbidopa de première intention (voir rubriques 4.4 et 4.8).

Source : [TASMAR 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tasmar-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 67077388 ; date d'AMM : 1997-08-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tolcapone-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie du foie, maladie de la vésicule biliaire, mélanome, troubles hypotensifs, rhabdomyolyse, fasciite nodulaire, dyskinésie tardive, dyskinésie linguo-faciale-buccale.
- **Hépatotoxicité** : elle est à l'origine de l'usage restreint du médicament et doit être prise en compte dans toute étude ultérieure.
- **Interactions médicamenteuses** : 65 interactions recensées. Principales :
  - **Majeure** : bleu de méthylène.
  - **Modérées** : épinéphrine (y compris ophtalmique et topique), morphine (y compris liposomale), codéine, opium, dronabinol, nabilone, naltrexone, métoclopramide, prométhazine, chlorphéniramine, cétirizine, dextrométhorphane, éthanol.
  - **Mineures** : warfarine, dicoumarol.
  - **Niveau inconnu** : oméprazole.

Les mises en garde et contre-indications issues de la notice n'ont pas pu être obtenues ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, sans lien mécanistique plausible.

<!-- review:begin fr-lic-20261106-tolcapone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, sans lien mécanistique plausible, et le produit n'est plus commercialisé en France (AMM annulée) avec un risque hépatique connu. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tolcapone-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications), qui bloque actuellement le criblage de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action (via DrugBank).
- Justifier un rationnel biologique reliant l'inhibition de la COMT à l'encéphalite de Rasmussen, ou réorienter l'évaluation vers un candidat plus plausible, comme la démence à corps de Lewy.
- Réaliser une revue de la littérature ciblée et évaluer le rapport bénéfice/risque hépatique avant toute étude.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et le produit n'est plus commercialisé en France (AMM annulée) avec un risque hépatique connu » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tasmar (tolcapone) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0e47a9d-78e7-4523-983a-aa259f221736) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TASMAR 100 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [TASMAR 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tasmar-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

