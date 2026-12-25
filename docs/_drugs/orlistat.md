---
layout: default
title: Orlistat
parent: Prédiction du modèle uniquement (L5)
nav_order: 561
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "ORLISTAT"
predicted_indications: ["hypervitaminosis"]
description: "Orlistat : nouvelle indication prédite, Hypervitaminose (hypervitaminosis) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Orlistat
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

## Orlistat: Hypervitaminose (hypervitaminosis)
{: .text-alpha }

## Résumé en Une Phrase

Orlistat est un inhibiteur des lipases gastrique et pancréatique, initialement utilisé pour le traitement de l'obésité (y compris l'obésité monogénique).
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypervitaminose**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hypervitaminose (hypervitaminosis) |
| Score de Prédiction TxGNN | 0.9942 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Orlistat (traduction non officielle) : « L'orlistat est un inhibiteur réversible des lipases gastro-intestinales. Il exerce son activité thérapeutique dans la lumière de l'estomac et de l'intestin grêle en formant une liaison covalente avec le site actif du résidu sérine des lipases gastriques et pancréatiques. » Texte original en anglais : "Orlistat is a reversible inhibitor of gastrointestinal lipases. It exerts its therapeutic activity in the lumen of the stomach and small intestine by forming a covalent bond with the active serine residue site of gastric and pancreatic lipases." ([DailyMed: Xenical (orlistat) prescribing information, H2-Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6240792b-9224-2d10-e053-2a91aa0a2c3e), version du 2026-09-30 ; consulté le 2026-11-19). Sur la base des informations connues, l'orlistat est un inhibiteur des lipases gastrique et pancréatique : il réduit d'environ 30 % l'absorption des graisses alimentaires, ce qui explique son usage dans l'obésité.

Les vitamines liposolubles (A, D, E, K) sont absorbées avec les graisses alimentaires. En théorie, en diminuant cette absorption, l'orlistat pourrait réduire les taux de ces vitamines en cas d'hypervitaminose due à un excès d'apport. Ce lien est plausible, mais **spéculatif**.

Cette propriété est aussi un effet indésirable connu de l'orlistat (carence en vitamines liposolubles). Toute utilisation dans cette optique exigerait donc une surveillance étroite. Le score élevé de TxGNN (0,9942) reste une prédiction du modèle, sans appui clinique ni bibliographique, et le mécanisme n'a pas pu être recoupé avec des données curatées.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65715632 | XENICAL 120 mg, gélule | Gélule | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 65734134 | ORLISTAT EG 120 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-orlistat-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de XENICAL 120 mg, gélule (code CIS 65715632), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Xenical est indiqué en association à un régime modérément hypocalorique, dans le traitement de l’obésité (Indice de Masse Corporelle (IMC) supérieur ou égal à 30 kg/m2), ou du surpoids (IMC supérieur ou égal à 28 kg/m2) associé à des facteurs de risques.
> Le traitement par orlistat doit être arrêté après 12 semaines si les patients n’ont pas perdu au moins 5 % du poids initial mesuré au début du traitement.

Source : [XENICAL 120 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/xenical-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65715632 ; date d'AMM : 1998-07-29 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-orlistat-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie, et non texte de la notice) : insuffisance hépatique, hyperoxalurie primaire, anorexie mentale, boulimie, carence vitaminique, cholestase (y compris cholestase intrahépatique récurrente bénigne et familiale), atteinte hépatique d'origine médicamenteuse.
- **Interactions médicamenteuses** : 100 interactions recensées. Parmi les premières listées :
  - Modérées : abacavir, lamivudine, emtricitabine, atazanavir, acarbose, albiglutide, alogliptine, canagliflozine, metformine, chlorpropamide, amiodarone, cannabidiol, asparaginase (E. coli et Erwinia), calaspargase pegol, brentuximab vedotin, clofarabine.
  - Mineures : cholécalciférol, calcifédiol, calcitriol (vitamines D, particulièrement pertinentes ici).

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai ni publication. Le mécanisme proposé est spéculatif et recoupe un effet indésirable connu de l'orlistat (carence en vitamines liposolubles).

<!-- review:begin fr-lic-20261201s-orlistat-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « De plus, le médicament est commercialisé en France, avec 2 AMM valides sur 2. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-orlistat-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications), car cette lacune bloque l'étape de criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Mener une revue de la littérature et des registres d'essais sur l'orlistat et l'hypervitaminose
- Évaluer la pertinence clinique : type de vitamine concerné, alternatives existantes (arrêt de la supplémentation, traitements spécifiques) et rapport bénéfice/risque

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Xenical (orlistat) prescribing information, H2-Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6240792b-9224-2d10-e053-2a91aa0a2c3e) |
| 2026-12-01 | phrase « commercialisé, 2 AMM valides sur 2 » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de XENICAL 120 mg, gélule est citée | Section sourcée ajoutée | [XENICAL 120 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/xenical-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

