---
layout: default
title: Iohexol
parent: Prédiction du modèle uniquement (L5)
nav_order: 407
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Iohexol : nouvelle indication prédite, Insomnie (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM (produit de contraste radiologi…"
monitor_inn: "IOHEXOL"
predicted_indications: ["insomnia (disease)", "anxiety"]
---

# Iohexol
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

## Iohexol : D'un produit de contraste iodé à l'insomnie (prédiction non étayée)
{: .text-alpha }

## Résumé en Une Phrase

Iohexol est un produit de contraste radiologique iodé non ionique, utilisé en imagerie médicale (indication originale non renseignée dans les données d'AMM compilées).
Le modèle TxGNN le prédit comme potentiellement efficace pour l'**insomnie**, mais **aucun essai clinique** et **aucune publication** ne soutiennent cette direction.
Une seconde prédiction, l'**anxiété**, est également signalée, avec 4 publications sans lien thérapeutique réel.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM (produit de contraste radiologique iodé) |
| Nouvelle Indication Prédite | Insomnie |
| Score de Prédiction TxGNN | 0,9987 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Iohexol (traduction non officielle) : « Les atomes d'iode de l'iohexol assurent une atténuation des rayons X directement proportionnelle à la concentration d'iohexol. Comme la concentration varie au cours du temps, l'iohexol fournit un contraste d'image dépendant du temps qui peut aider à visualiser les structures du corps. » Texte original en anglais : "The iodine atoms in iohexol provide attenuation of X-rays in direct proportion to the concentration of iohexol. Since concentration changes over time, iohexol provides time-dependent image contrast which may assist in visualizing body structures." ([DailyMed: Omnipaque (iohexol) prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=508c42eb-f5e5-44f1-e063-6294a90a4d1f), version du 2026-04-28 ; consulté le 2026-11-19). Sur la base des informations connues, iohexol est un produit de contraste iodé non ionique, pharmacologiquement inerte et non métabolisé. Son rôle est d'opacifier les structures lors d'examens d'imagerie, et non d'agir sur une cible thérapeutique.

**Il n'existe pas de lien mécanistique identifié** avec l'insomnie. Iohexol n'a pas d'activité connue sur les cibles de régulation du sommeil (récepteurs GABA, orexine, histamine, mélatonine). Le score très élevé (0,9987) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, comme le grand nombre de liens d'interactions médicamenteuses (100), et non une preuve biologique.

Pour l'anxiété (score de 0,9925), la conclusion est la même : aucun effet anxiolytique pharmacologique n'est connu, et les publications retrouvées ne mentionnent l'anxiété que de façon incidentale.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée à l'insomnie disponible actuellement.

À titre informatif, quatre publications ont été retrouvées pour la seconde prédiction (anxiété). Aucune ne teste iohexol comme traitement de l'anxiété :

<!-- review:begin fr-lic-20261106-iohexol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les quatre AMM sont détenues par GE Healthcare et sont toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-iohexol-1 -->

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [8883531](https://pubmed.ncbi.nlm.nih.gov/8883531/) | 1996 | ECR | Academic Radiology | Comparaison en double aveugle de l'iodixanol et de l'iohexol en phlébographie des membres ; évalue l'efficacité, la sécurité et l'inconfort à l'injection, pas l'anxiété |
| [2352635](https://pubmed.ncbi.nlm.nih.gov/2352635/) | 1990 | Cohorte observationnelle | Neuroradiology | Effets indésirables après myélographie lombaire à l'iohexol (200 patients) ; l'anxiété figure parmi les symptômes mentaux mineurs rapportés |
| [2125805](https://pubmed.ncbi.nlm.nih.gov/2125805/) | 1990 | Étude physiologique clinique | Acta Neurochirurgica | Suivi hémodynamique par Doppler transcrânien pendant l'angiographie cérébrale |
| [39861464](https://pubmed.ncbi.nlm.nih.gov/39861464/) | 2025 | Revue | Nutrients | Nutrition et activité physique en onco-néphrologie ; sans rapport avec l'efficacité d'iohexol |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65106581 | OMNIPAQUE 300 mg d'I/mL, solution injectable | Solution injectable | GE HEALTHCARE | Active |
| 63688752 | OMNIPAQUE 180 mg d'I/mL, solution injectable | Solution injectable | GE HEALTHCARE | Active |
| 66892062 | OMNIPAQUE 240 mg d'I/mL, solution injectable | Solution injectable | GE HEALTHCARE | Active |
| 67846776 | OMNIPAQUE 350 mg d'I/mL, solution injectable | Solution injectable | GE HEALTHCARE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-iohexol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de OMNIPAQUE 180 mg d'I/mL, solution injectable (code CIS 63688752), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Médicament à usage diagnostique uniquement.
> Produit de contraste destiné à être utilisé chez l’adulte et chez l’enfant pour :
> · myélographie lombaire, thoracique ;
> · tomodensitométrie en injection lombaire.

Source : [OMNIPAQUE 180 mg d'I/mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63688752/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63688752 ; date d'AMM : 1984-04-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-iohexol-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations.

- **Interactions Médicamenteuses** : 100 interactions sont recensées. Parmi les principales de niveau **majeur** :
  - Corticoïdes : hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone
  - Metformine
  - Amphotéricine B (y compris le complexe lipidique)
  - Antibiotiques : vancomycine, kanamycine, néomycine, lévofloxacine
  - Mésalazine et balsalazide
  - Bupropion, morphine, métoclopramide
  - Diéthylpropion, phentermine, dronabinol

  Une interaction de niveau **modéré** est notée avec le mannitol.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Iohexol est un produit de contraste inerte, sans mécanisme plausible dans l'insomnie ni l'anxiété. Le score TxGNN élevé ne s'appuie sur aucun essai clinique ni aucune publication pertinente (niveau L5).
- Les données de sécurité de la notice manquent, ce qui bloque le passage à l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-iohexol-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les quatre AMM sont annulées, et les données de sécurité de la notice manquent, ce qui bloque le passage à l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-iohexol-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice de l'ANSM (mises en garde et contre-indications)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Justification biologique de tout lien avec le sommeil ou l'anxiété, avant d'envisager des études précliniques
- Vérification que le score du modèle TxGNN (deep learning) ne reflète pas uniquement des similarités apprises entre maladies apparentées (nombre élevé d'interactions médicamenteuses), sans preuve biologique

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les quatre AMM sont détenues par GE Healthcare et sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « es quatre AMM sont annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Omnipaque (iohexol) prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=508c42eb-f5e5-44f1-e063-6294a90a4d1f) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de OMNIPAQUE 180 mg d'I/mL, solution injectable est citée | Section sourcée ajoutée | [OMNIPAQUE 180 mg d'I/mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63688752/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

