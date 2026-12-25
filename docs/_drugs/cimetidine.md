---
layout: default
title: Cimetidine
parent: Prédiction du modèle uniquement (L5)
nav_order: 170
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "cimetidine"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "acne (disease)", "abnormality of glucagon secretion"]
description: "Cimetidine : nouvelle indication prédite, Peptic ulcer perforation (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 1)"
---

# Cimetidine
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

## Cimetidine: Peptic ulcer perforation
{: .text-alpha }

## Résumé en Une Phrase

La cimétidine est un antagoniste des récepteurs H2 de l'histamine, initialement utilisé pour traiter l'ulcère gastrique et duodénal, le reflux gastro-œsophagien et les états d'hypersécrétion gastrique (dont le syndrome de Zollinger-Ellison).
Le modèle TxGNN prédit qu'elle pourrait être utile dans la **mastocytose systémique indolente (smouldering)**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette indication précise : la prédiction repose uniquement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Peptic ulcer perforation |
| Score de Prédiction TxGNN | 0.9977 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 2) |
| Nombre d'AMM | 2 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cimetidine (traduction non officielle) : « La cimétidine en comprimés inhibe de manière compétitive l'action de l'histamine au niveau des récepteurs H 2 de l'histamine des cellules pariétales et est donc un antagoniste des récepteurs H 2 de l'histamine. La cimétidine n'est pas un agent anticholinergique. Des études ont montré que la cimétidine en comprimés inhibe la sécrétion acide gastrique basale diurne et nocturne. » Texte original en anglais : "Cimetidine tablets competitively inhibits the action of histamine at the histamine H 2 receptors of the parietal cells and thus is a histamine H 2 -receptor antagonist. Cimetidine is not an anticholinergic agent. Studies have shown that cimetidine tablets inhibit both daytime and nocturnal basal gastric acid secretion." ([DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43), version du 2026-07-15 ; consulté le 2026-11-19). D'après les connaissances établies, la cimétidine est un antagoniste compétitif des récepteurs H2 de l'histamine qui réduit la sécrétion d'acide gastrique, basale comme stimulée.

Le graphe de connaissances associe déjà la cimétidine à la mastocytose systémique, où la libération de médiateurs mastocytaires (dont l'histamine) provoque une hypersécrétion gastrique. Le score élevé du modèle reflète probablement cette proximité avec une indication déjà reconnue. La forme indolente (smouldering) est un sous-type de cette maladie.

Le bénéfice attendu serait uniquement symptomatique (contrôle des symptômes gastriques liés aux médiateurs) et non modificateur de la maladie. Aucune donnée ne traite directement ce sous-type.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour cette indication.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68053454 | CIMETIDINE ARROW 200 mg, comprimé effervescent | Comprimé effervescent(e) | ARROW GENERIQUES | Active |
| 64073139 | CIMETIDINE MYLAN 200 mg,comprimé effervescent | Comprimé effervescent(e) | MYLAN SAS | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cimetidine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CIMETIDINE ARROW 200 mg, comprimé effervescent (code CIS 68053454), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Chez l'adulte :
> · traitement symptomatique du reflux gastro-œsophagien,
> · alcalinisation du liquide gastrique dans le but de prévenir la survenue d'un syndrome de Mendelson, en anesthésie obstétricale.

Source : [CIMETIDINE ARROW 200 mg, comprimé effervescent — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68053454/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68053454 ; date d'AMM : 1998-12-07 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cimetidine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (non issues de la notice) : maladie hépatique, maladie de la vésicule biliaire, insuffisance rénale, cancer gastrique et néoplasmes gastriques (adénocarcinome gastrique diffus, linite plastique, carcinome gastrique).
- **Interactions médicamenteuses** : 551 interactions recensées. Parmi les principales de niveau modéré : paclitaxel, fentanyl, acalabrutinib, lidocaïne, acébutolol, dihydrocodéine, codéine, tramadol, nifédipine, alfentanil. Interactions mineures notables : dolutégravir, zidovudine, paracétamol, kétorolac, ibuprofène, éthinylestradiol, albendazole, éthanol, alendronate, cholécalciférol.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Autres Indications Prédites (Pour Information)

| Rang | Indication | Score TxGNN | Niveau de Preuve | Commentaire |
|---|---|---|---|---|
| 3 | Ulcère gastro-jéjunal | 0,9977 | L4 | Preuves indirectes extrapolées de l'ulcère peptique |
| 4 | Perforation d'ulcère peptique | 0,9977 | L4 | Plusieurs cas de perforation sous cimétidine : signal défavorable |
| 7 | Obstruction duodénale | 0,9944 | L4 | Un cas isolé de 1978 (PMID 361048) ; preuve anecdotique |
| 8 | Acné | 0,9933 | L4 | Activité antiandrogénique faible ; hypothèse à explorer (question de recherche) |
| 9 | Anomalie de la sécrétion de glucagon | 0,9914 | L5 | Correspondance de mots-clés faussement positive |

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction pour la mastocytose systémique indolente repose uniquement sur le modèle (L5), sans essai ni publication, avec un bénéfice au mieux symptomatique.

<!-- review:begin fr-lic-20261106-cimetidine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour la mastocytose systémique indolente repose uniquement sur le modèle (L5), sans essai ni publication, avec un bénéfice au mieux symptomatique. De plus, la cimétidine n'a plus qu'une AMM annulée en France. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cimetidine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données de sécurité issues de la notice (mises en garde et contre-indications), actuellement manquantes
- Données sur le mécanisme d'action (à compléter via DrugBank)
- Revue de la littérature ciblée sur la mastocytose systémique et les antagonistes H2
- Vérification du statut réglementaire et de la disponibilité d'une formulation en France
- Comparaison avec les alternatives actuelles (autres anti-H2, IPP, anti-H1, stabilisateurs mastocytaires)
- Pour l'acné (hypothèse secondaire) : évaluation préclinique ou exploratoire de l'effet antiandrogénique

<!-- review:begin fr-lic-20261201s-cimetidine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Vérification du statut réglementaire et de la disponibilité d'une formulation commercialisée en France » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-cimetidine-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la cimétidine n'a plus qu'une AMM annulée en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43) |
| 2026-12-01 | « formulation commercialisée » → formulation | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CIMETIDINE ARROW 200 mg, comprimé effervescent est citée | Section sourcée ajoutée | [CIMETIDINE ARROW 200 mg, comprimé effervescent — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68053454/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

