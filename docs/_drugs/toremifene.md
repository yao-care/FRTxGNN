---
layout: default
title: Toremifene
parent: Prédiction du modèle uniquement (L5)
nav_order: 775
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Toremifene : nouvelle indication prédite, Infection par le VIH (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "toremifene"
predicted_indications: ["HIV infectious disease"]
---

# Toremifene
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Torémifène : Du Cancer du Sein à l'Infection par le VIH
{: .text-alpha }

## Résumé en Une Phrase

Le torémifène est un modulateur sélectif des récepteurs aux œstrogènes, connu comme médicament du cancer du sein. Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**infection par le VIH**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **une seule publication préclinique** (portant sur une infection fongique, la cryptococcose) la soutiennent actuellement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Infection par le VIH |
| Score de Prédiction TxGNN | 0,9941 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Toremifene (traduction non officielle) : « Le torémifène est un dérivé non stéroïdien du triphényléthylène. Le torémifène se lie aux récepteurs des œstrogènes et peut exercer des activités œstrogéniques, anti-œstrogéniques, ou les deux, selon la durée du traitement, l'espèce animale, le sexe, l'organe cible ou le critère d'évaluation choisi. » Texte original en anglais : "Toremifene is a nonsteroidal triphenylethylene derivative. Toremifene binds to estrogen receptors and may exert estrogenic, antiestrogenic, or both activities, depending upon the duration of treatment, animal species, gender, target organ, or endpoint selected." ([DailyMed: Fareston (toremifene citrate) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2cab8dd1-3a10-48e6-86ce-0e5275ed49e5), version du 2024-11-13 ; consulté le 2026-11-19). Le torémifène appartient à la classe des antagonistes/modulateurs des récepteurs aux œstrogènes (apparentée au tamoxifène). Il est utilisé dans le cancer du sein, mais cette indication n'est pas documentée dans les données d'AMM disponibles.

Le seul élément de soutien est une étude préclinique de 2014 (PMID 24520056) montrant que les antagonistes des récepteurs aux œstrogènes, dont le torémifène et le tamoxifène, ont une activité fongicide contre *Cryptococcus*, se lient directement à des protéines à domaine EF-hand et agissent en synergie avec le fluconazole. La cryptococcose est une infection opportuniste majeure chez les personnes atteintes de VIH/sida avancé : il existe donc un lien indirect avec le contexte du VIH.

Toutefois, cette étude ne démontre ni activité anti-VIH, ni effet sur la réplication virale, ni bénéfice clinique chez des patients infectés. Aucun pont mécanistique direct vers le VIH ne peut être établi à partir des données disponibles. Un éventuel bénéfice serait au mieux adjuvant, contre une co-infection, et non contre le VIH lui-même.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [24520056](https://pubmed.ncbi.nlm.nih.gov/24520056/) | 2014 | Étude préclinique (in vitro / mécanistique) | mBio | Le tamoxifène et le torémifène sont fongicides contre *Cryptococcus* et agissent en synergie avec le fluconazole et l'amphotéricine B in vitro ; liaison directe à des protéines EF-hand. Aucune donnée sur le VIH. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60433369 | FARESTON 60 mg, comprimé | Comprimé | ORION CORPORATION | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-toremifene-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FARESTON 60 mg, comprimé (code CIS 60433369), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement hormonal de première intention du cancer métastatique du sein hormono-sensible de la femme ménopausée. L'administration de Fareston n'est pas recommandée chez les patientes dont les tumeurs n'ont pas de récepteurs aux estrogènes.

Source : [FARESTON 60 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/fareston-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60433369 ; date d'AMM : 1996-02-14 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-toremifene-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Hormonothérapie (modulateur sélectif des récepteurs aux œstrogènes), non cytotoxique conventionnel |
| Risque de Myélosuppression | Faible à priori ; thrombopénie et leucopénie figurent toutefois parmi les contre-indications relevées dans le graphe de connaissances |
| Classification d'Émétogénicité | Faible |
| Éléments de Surveillance | NFS, fonction hépatique, calcémie, kaliémie, ECG (intervalle QT) |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : syndrome du QT long (y compris familial), torsades de pointes, thrombopénie, déficit en potassium, hypercalcémie, néphrocalcinose, troubles du métabolisme du phosphore, leucopénie, hyperplasie de l'endomètre.
- **Interactions médicamenteuses** : 350 interactions recensées. Parmi les interactions **majeures** : dexaméthasone, clarithromycine, lévofloxacine, dolasétron, palonosétron, acide picosulfurique, polyéthylène glycol (3350 avec électrolytes) et sulfate de sodium. Plusieurs de ces associations touchent le risque d'allongement du QT ou de troubles électrolytiques. Des interactions modérées existent notamment avec la famotidine, la cimétidine, le miconazole, l'aprépitant, le lopéramide, le pioglitazone, le natéglinide, le lactulose et le lactitol.

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être compilées : veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5). La seule publication est préclinique, concerne la cryptococcose et non le VIH, et aucun essai clinique n'existe. Les données de sécurité officielles sont absentes.

<!-- review:begin fr-lic-20261106-toremifene-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les données de sécurité officielles sont absentes, et l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-toremifene-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications) afin de réaliser le criblage de sécurité
- Obtenir les données sur le mécanisme d'action (DrugBank) et la ou les indications d'origine
- Générer des preuves directes d'activité anti-VIH (études in vitro sur la réplication virale), ou reformuler l'hypothèse vers la cryptococcose associée au VIH
- Évaluer le risque de QT et les interactions chez les patients VIH polymédiqués
- Clarifier la faisabilité d'approvisionnement

<!-- review:begin fr-lic-20261106-toremifene-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la faisabilité d'approvisionnement, l'AMM française étant annulée » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-toremifene-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « l'AMM française étant annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Fareston (toremifene citrate) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2cab8dd1-3a10-48e6-86ce-0e5275ed49e5) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FARESTON 60 mg, comprimé est citée | Section sourcée ajoutée | [FARESTON 60 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/fareston-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

