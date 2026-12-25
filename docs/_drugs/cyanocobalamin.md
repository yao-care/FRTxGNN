---
layout: default
title: Cyanocobalamin
parent: Prédiction du modèle uniquement (L5)
nav_order: 201
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Cyanocobalamin : nouvelle indication prédite, Maladie métabolique de la biotine (niveau de preuve L5). Indication d'origine : Carence en vitamine B12 et anémies carentielles (anémie pernicieuse…"
monitor_inn: "cyanocobalamin"
predicted_indications: ["biotin metabolic disease"]
---

# Cyanocobalamin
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

## Cyanocobalamine : De la carence en vitamine B12 à la maladie métabolique de la biotine
{: .text-alpha }

## Résumé en Une Phrase

La cyanocobalamine (vitamine B12) est initialement utilisée pour traiter les carences en vitamine B12 et les anémies carentielles (dont l'anémie pernicieuse).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **maladie métabolique de la biotine**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **1 publication** de portée générale (revue sur la production biotechnologique des vitamines) la soutiennent actuellement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Carence en vitamine B12 et anémies carentielles (anémie pernicieuse, anémie par carence en folates, anémie ferriprive, etc.) |
| Nouvelle Indication Prédite | Maladie métabolique de la biotine |
| Score de Prédiction TxGNN | 0,9960 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 9 sur 10) |
| Nombre d'AMM | 10 (valides : 9) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cyanocobalamin (traduction non officielle) : « PHARMACOLOGIE CLINIQUE La vitamine B12 est essentielle à la croissance, à la reproduction cellulaire, à l'hématopoïèse ainsi qu'à la synthèse des nucléoprotéines et de la myéline. » Texte original en anglais : "CLINICAL PHAMRACOLOGY Vitamin B12 is essential to growth, cell reproduction, hematopoiesis, and nucleoprotein and myelin synthesis." ([DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d), version du 2025-12-08 ; consulté le 2026-11-19). Sur la base des informations connues, la cyanocobalamine est la forme de vitamine B12 utilisée en supplémentation. Elle sert de cofacteur à la méthionine synthase et à la méthylmalonyl-CoA mutase, et son efficacité dans la carence en B12 est établie.

Un lien biochimique est envisageable : la biotine est le cofacteur de carboxylases, dont la propionyl-CoA carboxylase, qui agit en amont du méthylmalonyl-CoA dans le métabolisme du propionate. Les deux vitamines interviennent donc dans des voies voisines (acides organiques, propionate).

Ce lien reste toutefois **spéculatif** et aucune donnée fournie ne le confirme. Le score élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ou une relation thérapeutique réelle. Les maladies métaboliques de la biotine (déficit en biotinidase ou en holocarboxylase synthétase) sont traitées par supplémentation en biotine, et non par la vitamine B12.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [1368195](https://pubmed.ncbi.nlm.nih.gov/1368195/) | 1992 | Revue | Journal of Chemical Technology and Biotechnology | Revue sur la production biotechnologique de vitamines, coenzymes et biofacteurs apparentés. Elle ne traite pas de l'efficacité clinique de la B12 dans les maladies métaboliques de la biotine. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65647512 | VITAMINE B12 GERDA 1000 µg/4 ml, solution injectable (IM) et buvable | Solution injectable et buvable | SUBSTIPHARM | Active |
| 61247741 | VITAMINE B12 GERDA 250 microgrammes, comprimé sécable | Comprimé sécable | SUBSTIPHARM | Active |
| 66166745 | VITAMINE B12 CHAUVIN 0,2 mg/0,4 ml, collyre en solution en récipient unidose | Collyre en solution | LABORATOIRE CHAUVIN | Active |
| 64452203 | VITAMINE B12 HORUS PHARMA 0,2mg/0,4 ml, collyre en solution en récipient unidose | Collyre en solution | HORUS PHARMA | Active |
| 65247265 | VITAMINE B12 THEA 0,05 POUR CENT (0,2 mg/0,4 ml), collyre en récipient unidose | Collyre en solution | THEA | Active |
| 63438318 | VITAMINE B 12 HORUS PHARMA 0,5 POUR MILLE, collyre en solution | Collyre en solution | HORUS PHARMA | Active |
| 60423791 | VITAMINE B12 DELAGRANGE 1000 microgrammes/2 ml, solution injectable (IM) et buvable | Solution injectable et buvable | ZENTIVA FRANCE | Active |
| 67312509 | SOLUVIT, lyophilisat pour usage parentéral | Lyophilisat pour usage parentéral | FRESENIUS KABI FRANCE | Active |
| 61001031 | CERNEVIT, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | BAXTER | Active |
| 60941894 | VITAMINE B12 LAVOISIER 1000 microgrammes/1 ml, solution injectable (I.M.) | Solution injectable | LABORATOIRES CHAIX ET DU MARAIS | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM recensées figurent dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261106-cyanocobalamin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Seules 5 des 10 AMM sont listées. Les 10 AMM sont valides. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Le tableau des AMM de cette page est désormais généré à partir des données BDPM ; la mention du nombre d'AMM affichées dans l'ancien tableau et les nombres d'AMM écrits en dur sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cyanocobalamin-1 -->

<!-- review:begin fr-lsmpc-20261225-cyanocobalamin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VITAMINE B12 DELAGRANGE 1000 microgrammes/2 ml, solution injectable (IM) et buvable (code CIS 60423791), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Déficits prouvés en vitamine B12 dûs à un défaut d'absorption : maladie de Biermer, gastrectomie totale, résection de l'iléon terminal, maladie d'Imerslund ; par voie injectable intramusculaire.
> · Anémie par carence d'apport alimentaire en vitamine B12 chez les végétaliens stricts depuis plus de 4 ans ; par voie orale.

Source : [VITAMINE B12 DELAGRANGE 1000 microgrammes/2 ml, solution injectable (IM) et buvable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60423791/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60423791 ; date d'AMM : 1996-12-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cyanocobalamin-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 313 interactions sont recensées dans les données compilées pour ce rapport. Parmi les premières entrées :
  - Gravité mineure : anti-H2 (famotidine, ranitidine, cimétidine, nizatidine) et inhibiteurs de la pompe à protons (oméprazole, ésoméprazole, lansoprazole, pantoprazole, rabéprazole, dexlansoprazole), ainsi que le chlorure de potassium.
  - Gravité non précisée : metformine, glimépiride, acarbose, rosiglitazone, mésalazine, doxycycline, morphine, sucralfate.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5). Aucun essai clinique ni publication pertinente ne la soutient, et le lien mécanistique reste spéculatif.
- Le traitement de référence des maladies métaboliques de la biotine est la biotine.

<!-- review:begin fr-lic-20261106-cyanocobalamin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le traitement de référence des maladies métaboliques de la biotine est la biotine. De plus, toutes les AMM françaises de la cyanocobalamine sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cyanocobalamin-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (MOA) de la cyanocobalamine
- Données de sécurité issues de la notice (mises en garde et contre-indications) auprès de l'ANSM
- Études précliniques ou de mécanisme démontrant un lien entre la B12 et la voie de la biotine
- Revue de la littérature ciblée sur la B12 dans les déficits en biotinidase ou en holocarboxylase synthétase
- Clarification du statut réglementaire actuel des présentations de B12 en France

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 10 AMM sont valides » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « De plus, toutes les AMM françaises de la cyanocobalamine sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-24 | Tableau : l’AMM 60941894 (VITAMINE B12 LAVOISIER 1000 microgrammes/1 ml) est archivée, non active | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal)) | [Base de données publique des médicaments (BDPM) – fiche 60941894](https://base-donnees-publique.medicaments.gouv.fr/medicament/60941894/extrait) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VITAMINE B12 DELAGRANGE 1000 microgrammes/2 ml, solution injectable (IM) et buvable est citée | Section sourcée ajoutée | [VITAMINE B12 DELAGRANGE 1000 microgrammes/2 ml, solution injectable (IM) et buvable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60423791/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

