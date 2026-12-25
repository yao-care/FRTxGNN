---
layout: default
title: Melphalan
parent: Prédiction du modèle uniquement (L5)
nav_order: 478
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "MELPHALAN"
predicted_indications: ["female breast carcinoma", "rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma"]
description: "Melphalan : nouvelle indication prédite, Female breast carcinoma (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Melphalan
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

## Melphalan: Female breast carcinoma
{: .text-alpha }

## Résumé en Une Phrase

Melphalan est un agent alkylant, initialement utilisé dans le traitement du cancer de l'ovaire et de tumeurs apparentées (adénocarcinomes ovariens, tumeurs germinales de l'ovaire, etc.).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **tumeur germinale gonadique**,
avec **7 essais cliniques** (dont 2 directement pertinents) et **1 publication** soutenant actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Female breast carcinoma |
| Score de Prédiction TxGNN | 0.9967 |
| Niveau de Preuve | L5 (selon l'évaluation compilée ; essais de phase 2 achevés, mais mélphalan non confirmé comme composant du schéma principal) |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Melphalan (traduction non officielle) : « Le melphalan est un agent alkylant de type bischloroéthylamine. Par conséquent, sa cytotoxicité semble liée à l'étendue de ses pontages interbrins avec l'ADN, probablement par liaison en position N 7 de la guanine. » Texte original en anglais : "Melphalan is an alkylating agent of the bischloroethylamine type. As a result, its cytotoxicity appears to be related to the extent of its interstrand cross-linking with DNA, probably by binding at the N 7 position of guanine." ([DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c), version du 2026-09-15 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques générales, melphalan est un agent alkylant bifonctionnel : il crée des ponts entre les brins d'ADN, ce qui bloque la division des cellules tumorales et induit leur mort.

Les tumeurs germinales sont connues pour leur forte chimiosensibilité aux agents endommageant l'ADN. Les indications originales de melphalan comprennent déjà des tumeurs germinales de l'ovaire (tumeur du sac vitellin, tumeurs germinales malignes non dysgerminomateuses, choriocarcinome ovarien primitif). La nouvelle indication prédite est donc proche de l'indication d'origine, ce qui rend la prédiction plausible sur le plan biologique.

Des schémas de chimiothérapie à haute dose contenant du melphalan, suivis d'une autogreffe de cellules souches, ont été testés dans les tumeurs germinales récidivantes ou de mauvais pronostic. Ces schémas entraînent toutefois une toxicité importante, notamment une myélosuppression sévère.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00936936](https://clinicaltrials.gov/study/NCT00936936) | Phase 2 | Terminé | 64 | Chimiothérapie à haute dose en 2 cycles (gemcitabine, docétaxel, melphalan, carboplatine, puis ifosfamide, carboplatine, étoposide) dans les tumeurs germinales récidivantes de mauvais pronostic ; le rôle du melphalan au sein du schéma n'est pas isolé |
| [NCT00003425](https://clinicaltrials.gov/study/NCT00003425) | Phase 1/2 | Terminé | 25 | Escalade de dose de melphalan avec support de cellules souches autologues et amifostine, chez des patients atteints de cancers variés |
| [NCT00060255](https://clinicaltrials.gov/study/NCT00060255) | Phase 2 | Terminé | 451 | Huit schémas de chimiothérapie à haute dose avec autogreffe dans des hémopathies malignes et certaines tumeurs solides ; population hétérogène |
| [NCT00638898](https://clinicaltrials.gov/study/NCT00638898) | Phase 1 | Terminé | 25 | Busulfan, melphalan et topotécan suivis d'une autogreffe dans des tumeurs avancées ou récidivantes ; contribution du melphalan non séparable |
| [NCT00536601](https://clinicaltrials.gov/study/NCT00536601) | Non applicable | Terminé | 174 | Chimiothérapie à haute dose avec ou sans irradiation corporelle totale avant autogreffe ; faible spécificité |
| [NCT00003926](https://clinicaltrials.gov/study/NCT00003926) | Phase 1 | Arrêté | 13 | Amifostine comme chimioprotecteur lors d'une autogreffe dans des tumeurs pédiatriques ; soins de support, sans lien avec l'efficacité |
| [NCT00002750](https://clinicaltrials.gov/study/NCT00002750) | Phase 1 | Terminé | 6 | Melphalan intrathécal dans la méningite néoplasique ; contexte différent, non pertinent pour l'efficacité dans les tumeurs germinales |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [14151951](https://pubmed.ncbi.nlm.nih.gov/14151951/) | 1964 | Préclinique / autre | Acta - Unio Internationalis Contra Cancrum | Influence d'agents hormonaux et alkylants sur la fonction folliculo-stimulante de l'hypophyse ; ancienne et peu pertinente pour l'efficacité antitumorale |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68262525 | ALKERAN 2 mg, comprimé pelliculé | Comprimé pelliculé | ASPEN PHARMA TRADING (IRLANDE) | Active |
| 68708664 | ALKERAN 50 mg/10 ml, lyophilisat et solution pour usage parentéral (I.V.) | Lyophilisat et solution pour usage parentéral | ASPEN PHARMA TRADING (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-melphalan-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ALKERAN 2 mg, comprimé pelliculé (code CIS 68262525), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Myélome multiple.
> · Adénocarcinome ovarien, dans les stades avancés.
> · Carcinome du sein, dans les stades avancés ou en complément d'un traitement chirurgical.

Source : [ALKERAN 2 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68262525/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68262525 ; date d'AMM : 1998-08-04 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-melphalan-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (agent alkylant, moutarde azotée) |
| Risque de Myélosuppression | Élevé (en particulier avec les schémas à haute dose avec support de cellules souches) |
| Classification d'Émétogénicité | Veuillez consulter la notice |
| Éléments de Surveillance | NFS (leucocytes, neutrophiles, plaquettes, hémoglobine), fonction rénale et hépatique, fonction pulmonaire |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (non issues du texte de la notice) : maladie rénale, thrombopénie, anémie (dont anémie macrocytaire et hémolytique), leucopénie, agranulocytose, neutropénie (y compris formes congénitales et constitutionnelles), pneumopathie interstitielle, fibrose pulmonaire, atteinte hépatique d'origine médicamenteuse, vascularite.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Modérées : amphotéricine B (y compris formes lipidique, sulfate de cholestéryl et liposomale).
  - Mineures : cimétidine, lévofloxacine, sulfate de zinc, gluconate de zinc.
  - Niveau non classé : lansoprazole, oméprazole, pantoprazole, famotidine, dolasétron, granisétron, acide acétylsalicylique, morphine, metformine, vancomycine, prednisone, simvastatine.

Les mises en garde et contre-indications issues de la notice française ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les essais sont de petite taille ou à population hétérogène, et le melphalan est le plus souvent administré en association à haute dose, sans démonstration de sa contribution propre. Aucun essai de phase 3 n'est disponible.
- Les données de sécurité issues de la notice manquent. L'étape de dépistage de sécurité ne peut donc pas être franchie.

<!-- review:begin fr-lic-20261106-melphalan-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les deux AMM françaises sont annulées et les données de sécurité issues de la notice manquent. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-melphalan-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice (mises en garde et contre-indications) auprès de l'ANSM.
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank).
- Publier ou analyser les résultats de l'essai NCT00936936 pour isoler la contribution du melphalan.
- Disposer de données spécifiques aux tumeurs germinales gonadiques (phase 2/3), et clarifier le statut réglementaire.
- Établir un plan de surveillance de la myélosuppression et de la toxicité organique.

<!-- review:begin fr-lic-20261106-melphalan-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Disposer de données spécifiques aux tumeurs germinales gonadiques (phase 2/3), et clarifier le statut réglementaire et la voie d'administration, étant donné l'annulation des AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-melphalan-2 -->

**Autres indications prédites :** la tumeur germinale primitive de l'ovaire (L3) et le carcinome mammaire féminin (L2) disposent de preuves limitées, avec une toxicité importante pour les schémas à haute dose. Le choriocarcinome de l'ovaire, la tumeur ovarienne non épithéliale maligne et les adénocarcinomes mucineux (rectum, côlon, vésicule biliaire, col de l'utérus, endomètre) reposent uniquement sur la prédiction du modèle (L5) et restent en attente (Hold).

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es deux AMM françaises sont annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et la voie d'administration, étant donné l'annulation des AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ALKERAN 2 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [ALKERAN 2 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68262525/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

