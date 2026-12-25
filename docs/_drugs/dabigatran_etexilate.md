---
layout: default
title: Dabigatran Etexilate
parent: Prédiction du modèle uniquement (L5)
nav_order: 207
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Dabigatran Etexilate : nouvelle indication prédite, Cholangite sclérosante (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM (texte d'indication vide)"
monitor_inn: "dabigatran etexilate"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **5** 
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

## Dabigatran etexilate : De l'anticoagulation à la cholangite sclérosante
{: .text-alpha }

## Résumé en une phrase

Le dabigatran etexilate (PRADAXA et génériques) est un anticoagulant oral. Les données compilées pour ce rapport ne précisent pas son indication d'origine dans les AMM françaises.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **cholangite sclérosante**, avec un score élevé. En pratique, **aucun essai clinique** et **une seule publication** (étude pharmacocinétique portant sur un autre médicament) sont associés à cette prédiction. Cette direction repose donc uniquement sur le modèle.

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données d'AMM (texte d'indication vide) |
| Nouvelle indication prédite | Cholangite sclérosante |
| Score de prédiction TxGNN | 0,9982 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 14) |
| Nombre d'AMM | au moins 20 |
| Décision recommandée | Hold |

## Pourquoi cette prédiction est-elle raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Dabigatran Etexilate (traduction non officielle) : « Le dabigatran et ses acylglucuronides sont des inhibiteurs directs et compétitifs de la thrombine. La thrombine (sérine protéase) permettant la conversion du fibrinogène en fibrine au cours de la cascade de la coagulation, son inhibition empêche la formation d'un thrombus. » Texte original en anglais : "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901), version du 2026-11-02 ; consulté le 2026-11-19). D'après les connaissances générales, le dabigatran etexilate est la prodrogue du dabigatran, un inhibiteur direct de la thrombine. Il est utilisé comme anticoagulant, mais son indication d'origine n'est pas documentée dans les données compilées.

Un lien mécanistique plausible, mais **non vérifié**, existe : la signalisation thrombine/PAR-1 contribuerait à la fibrose hépatique et biliaire. Une inhibition directe de la thrombine pourrait donc, en théorie, moduler la fibrogenèse. Aucune donnée fournie ne confirme cette hypothèse.

Le seul article associé (PMID 36906733) évalue les interactions médicamenteuses du cilofexor, un agoniste du récepteur FXR, dans le développement pour la stéatohépatite non alcoolique et la cholangite sclérosante primitive. Il s'agit d'une étude pharmacocinétique qui ne concerne pas le dabigatran et ne dit rien de son efficacité dans cette maladie.

## Preuves d'essais cliniques

Aucun essai clinique associé n'est enregistré actuellement pour la cholangite sclérosante.

## Preuves de la littérature

| PMID | Année | Type | Revue | Résultats principaux |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | Étude pharmacocinétique / interactions médicamenteuses | Clinical Pharmacokinetics | Évaluation du potentiel d'interactions (cytochrome P450 et transporteurs) du cilofexor, agoniste FXR en développement dans la cholangite sclérosante primitive. Ne concerne pas le dabigatran. |

## Informations de marché en France

Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous. Le texte d'indication n'est pas renseigné dans les données.

<!-- review:begin fr-lic-20261201s-dabigatran_etexilate-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « 20 AMM valides en France, médicament commercialisé. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-dabigatran_etexilate-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68370173 | DABIGATRAN ETEXILATE BIOGARAN 75 mg, gélule | Gélule | BIOGARAN | Active |
| 65570603 | PRADAXA 110 mg, gélule | Gélule | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 68185986 | DABIGATRAN ETEXILATE ZENTIVA K.S. 75 mg, gélule | Gélule | ZENTIVA FRANCE | Active |
| 63793251 | DABIGATRAN ETEXILATE VIATRIS SANTE 110 mg, gélule | Gélule | VIATRIS SANTE | Active |
| 63484283 | PRADAXA 150 mg, gélule | Gélule | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 65693901 | PRADAXA 75 mg, gélule | Gélule | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 61511205 | DABIGATRAN ETEXILATE ZENTIVA K.S. 150 mg, gélule | Gélule | ZENTIVA FRANCE | Active |
| 66449914 | DABIGATRAN ETEXILATE VIATRIS SANTE 150 mg, gélule | Gélule | VIATRIS SANTE | Active |
| 68417210 | DABIGATRAN ETEXILATE BIOGARAN 150 mg, gélule | Gélule | BIOGARAN | Active |
| 66272549 | DABIGATRAN ETEXILATE ZENTIVA K.S. 110 mg, gélule | Gélule | ZENTIVA FRANCE | Active |
| 68570512 | DABIGATRAN ETEXILATE EG LABO 75 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 60292648 | DABIGATRAN ETEXILATE BIOGARAN 110 mg, gélule | Gélule | BIOGARAN | Active |
| 62154642 | DABIGATRAN ETEXILATE EG LABO 150 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61492018 | DABIGATRAN ETEXILATE EG LABO 110 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 62186316 | PRADAXA 110 mg, granulés enrobés | Granulés enrobé | BOEHRINGER INGELHEIM INTERNATIONAL | Archivée |
| 66196286 | PRADAXA 40 mg, granulés enrobés | Granulés enrobé | BOEHRINGER INGELHEIM INTERNATIONAL | Archivée |
| 65548471 | PRADAXA 150 mg, granulés enrobés | Granulés enrobé | BOEHRINGER INGELHEIM INTERNATIONAL | Archivée |
| 63752596 | PRADAXA 50 mg, granulés enrobés | Granulés enrobé | BOEHRINGER INGELHEIM INTERNATIONAL | Archivée |
| 61714127 | PRADAXA 30 mg, granulés enrobés | Granulés enrobé | BOEHRINGER INGELHEIM INTERNATIONAL | Archivée |
| 65070765 | PRADAXA 20 mg, granulés enrobés | Granulés enrobé | BOEHRINGER INGELHEIM INTERNATIONAL | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-dabigatran_etexilate-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DABIGATRAN ETEXILATE BIOGARAN 110 mg, gélule (code CIS 60292648), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Prévention primaire des événements thromboemboliques veineux (ETEV) chez les patients adultes ayant bénéficié d’une chirurgie programmée pour prothèse totale de hanche ou de genou.
> Prévention de l’accident vasculaire cérébral (AVC) et de l’embolie systémique (ES) chez les patients adultes atteints de fibrillation atriale non valvulaire (FANV) et présentant un ou plusieurs facteurs de risque tels que : antécédent d’AVC ou d’accident ischémique transitoire (AIT) ; âge ≥ 75 ans ; insuffisance cardiaque (classe NYHA ≥ II) ; diabète ; hypertension artérielle.

Source : [DABIGATRAN ETEXILATE BIOGARAN 110 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60292648/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60292648 ; date d'AMM : 2022-11-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dabigatran_etexilate-1 -->

## Considérations de sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie du graphe PrimeKG, et non texte de notice) : troubles de la coagulation, anémie, anémie macrocytaire, hémorragie intracérébrale.

Pour les mises en garde, les contre-indications officielles et les interactions médicamenteuses, veuillez consulter la notice.

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- Le score TxGNN est très élevé (0,9982), mais il n'est soutenu par aucun essai ni aucune publication pertinente (niveau L5). Le lien mécanistique reste hypothétique.
- Les données de sécurité officielles sont absentes, ce qui bloque l'étape de sélection de sécurité.

<!-- review:begin fr-lic-20261201s-dabigatran_etexilate-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le médicament est commercialisé en France (20 AMM valides), mais les données » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-dabigatran_etexilate-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications).
- Obtenir les données sur le mécanisme d'action depuis DrugBank.
- Confirmer l'indication d'origine et clarifier la situation réglementaire des AMM (statut à jour : voir l'Aperçu rapide).
- Mener des études précliniques sur le rôle de la thrombine dans la fibrose biliaire, puis un éventuel essai exploratoire.
- Évaluer le risque hémorragique chez les patients atteints de cholangite sclérosante, notamment en cas d'hypertension portale ou de varices.

<!-- review:begin fr-lic-20261201p-dabigatran_etexilate-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « et clarifier la raison de l'annulation des AMM. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-dabigatran_etexilate-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-01 | « 20 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « commercialisé, 20 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « raison de l'annulation des AMM » → situation réglementaire | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DABIGATRAN ETEXILATE BIOGARAN 110 mg, gélule est citée | Section sourcée ajoutée | [DABIGATRAN ETEXILATE BIOGARAN 110 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60292648/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

