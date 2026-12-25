---
layout: default
title: Codeine
parent: Prédiction du modèle uniquement (L5)
nav_order: 195
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
description: "Codeine : nouvelle indication prédite, Maladie de la cavité nasale (nasal cavity disease) (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Codeine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Codeine: Maladie de la cavité nasale (nasal cavity disease)
{: .text-alpha }

## Résumé en Une Phrase

La codéine est un opioïde antalgique et antitussif, initialement utilisé dans la rhinite, la pharyngite, le rhume et les céphalées.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **maladie de la cavité nasale**, mais **aucun essai clinique** et **une seule publication** (un rapport de cas sans valeur thérapeutique) soutiennent cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Maladie de la cavité nasale (nasal cavity disease) |
| Score de Prédiction TxGNN | 0.9993 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Codeine (traduction non officielle) : « Le sulfate de codéine est un agoniste opioïde relativement sélectif du récepteur opioïde mu, mais avec une affinité beaucoup plus faible que celle de la morphine. Il a été supposé que les propriétés analgésiques de la codéine proviennent de sa conversion en morphine, bien que le mécanisme exact de l'action analgésique reste inconnu. » Texte original en anglais : "Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown." ([DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293), version du 2026-01-16 ; consulté le 2026-11-19). Il est toutefois connu que la codéine est une prodrogue agoniste des récepteurs opioïdes mu, transformée en morphine par le CYP2D6. Elle est utilisée pour soulager la toux et la douleur.

Le score très élevé (0,9993) reflète probablement la proximité, dans le réseau de connaissances, avec les indications d'origine (rhinite, rhinopharyngite, rhume). Ces indications sont symptomatiques (toux, congestion) et non modificatrices de la maladie.

La seule publication retrouvée décrit une rhinolithiase causée par un corps étranger contenant de la codéine et de l'opium (un « opiome »). Il s'agit d'une forme pharmaceutique logée dans la cavité nasale, et non d'un effet thérapeutique. **Aucun mécanisme de repositionnement plausible n'est étayé.**

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Rapport de cas | Ear, Nose & Throat Journal | Rhinolithe inhabituel formé autour d'un corps étranger (mélange durci de codéine et d'opium) chez un homme de 21 ans ; extraction sous anesthésie locale. Aucun effet thérapeutique rapporté. |

## Informations de Marché en France

Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous ; le texte d'indication approuvée n'est pas disponible.

<!-- review:begin fr-lic-20261201s-codeine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « 19 AMM valides ; le texte d'indication approuvée n'est pas disponible. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-codeine-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60811833 | PADERYL 19,5 mg, comprimé enrobé | Comprimé enrobé | SUBSTIPHARM | Active |
| 62582924 | PADERYL 0,1 POUR CENT, sirop | Sirop | SUBSTIPHARM | Active |
| 69458587 | PARACETAMOL/CODEINE BIOGARAN 500 mg/30 mg, comprimé | Comprimé | BIOGARAN | Active |
| 60206154 | PULMOSERUM, solution buvable | Solution buvable | LABORATOIRE BAILLY CREAT | Active |
| 66384797 | PARACETAMOL/CODEINE VIATRIS 500 mg/30 mg, comprimé | Comprimé | VIATRIS SANTE | Active |
| 64406362 | CODOLIPRANE ADULTES 400 mg/20 mg, comprimé sécable | Comprimé sécable | OPELLA HEALTHCARE FRANCE | Active |
| 66003374 | DAFALGAN CODEINE, comprimé pelliculé | Comprimé pelliculé | UPSA | Active |
| 62110311 | PARACETAMOL/CODEINE PIERRE FABRE 300 mg/25 mg, comprimé | Comprimé | PIERRE FABRE MEDICAMENT | Active |
| 60009573 | PARACETAMOL/CODEINE TEVA 500 mg/30 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (PAYS-BAS) | Active |
| 62094992 | KLIPAL 300 mg/25 mg, comprimé | Comprimé | PIERRE FABRE MEDICAMENT | Active |
| 63283736 | CODEINE-ERYSIMUM MAYOLY SPINDLER SANS SUCRE, sirop | Sirop | LABORATOIRES MAYOLY SPINDLER | Active |
| 67869942 | KLIPAL 600 mg/50 mg, comprimé | Comprimé | PIERRE FABRE MEDICAMENT | Active |
| 69592294 | POLERY ADULTES SANS SUCRE, sirop édulcoré à la saccharine sodique et au cyclamate de sodi… | Sirop | PIERRE FABRE MEDICAMENT | Active |
| 64226827 | CLARADOL CODEINE 500 mg/20 mg, comprimé | Comprimé | TEOFARMA | Active |
| 61109911 | DAFALGAN CODEINE, comprimé effervescent sécable | Comprimé effervescent(e) sécable | UPSA | Active |
| 69575220 | POLERY ADULTES, sirop | Sirop | PIERRE FABRE MEDICAMENT | Active |
| 63755329 | ANTARENE CODEINE 200 mg/30 mg, comprimé pelliculé | Comprimé pelliculé | ELERTE | Active |
| 60904643 | CODOLIPRANE 500 mg/30 mg, comprimé | Comprimé | OPELLA HEALTHCARE FRANCE | Active |
| 68457482 | LINDILANE 400 mg/25 mg, comprimé | Comprimé | LABORATOIRES GRUNENTHAL | Active |
| 69355295 | PARACETAMOL CODEINE BIOGARAN 500 mg/30 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | BIOGARAN | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-codeine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PADERYL 19,5 mg, comprimé enrobé (code CIS 60811833), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement symptomatique des toux non productives gênantes chez l'adulte.

Source : [PADERYL 19,5 mg, comprimé enrobé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60811833/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60811833 ; date d'AMM : 1996-10-30 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-codeine-1 -->

## Considérations de Sécurité

- **Contre-indications (issues du graphe de connaissances, non du texte de la notice)** : hypertension, insuffisance hépatique, maladie hépatique, maladie rénale, épilepsie, insomnie, bronchopneumopathie chronique obstructive, troubles anxieux, porphyries, pancréatite, maladie de la vésicule biliaire, thrombocytopénie, hypothyroïdie, ulcère gastroduodénal, maladies inflammatoires de l'intestin, gastrite, troubles psychotiques et autres troubles mentaux, dermatite herpétiforme.
- **Interactions Médicamenteuses** : 449 interactions recensées. Parmi les principales, deux de niveau majeur : **alvimopan** et **bupropion**. Des interactions de niveau modéré existent notamment avec l'atropine, la cimétidine, la dexaméthasone, le lopéramide, le granisétron, le dolasétron, le dronabinol, l'éluxadoline, le glycopyrronium et l'hyoscyamine.

Veuillez consulter la notice pour les mises en garde officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle, sans essai clinique, et la seule publication est un rapport de cas non thérapeutique.

<!-- review:begin fr-lic-20261201s-codeine-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Par ailleurs, le médicament est commercialisé en France (19 AMM valides). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-codeine-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action et sur les mises en garde et contre-indications officielles issues de la notice
- Preuves cliniques directes d'un bénéfice dans une maladie de la cavité nasale
- Clarification du statut réglementaire actuel des produits à base de codéine

---

### Note sur les autres prédictions du modèle

Les trois autres prédictions n'appuient pas non plus un repositionnement :
- Hold.
- **Céphalée autonomique trigéminale** (0.9943, L4) : les deux publications ne montrent aucun bénéfice de la codéine. Les opioïdes sont généralement déconseillés dans ces céphalées (efficacité limitée, céphalée par abus médicamenteux, dépendance). Hold.
- **Urticaire allergique** (0.9937, L4) : la littérature montre que la codéine **provoque** l'urticaire en libérant l'histamine des mastocytes, et sert de témoin positif dans les tests cutanés. Son usage dans cette indication est mécanistiquement contre-indiqué. Hold.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-01 | « 19 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | phrase « 19 AMM valides » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PADERYL 19,5 mg, comprimé enrobé est citée | Section sourcée ajoutée | [PADERYL 19,5 mg, comprimé enrobé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60811833/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

