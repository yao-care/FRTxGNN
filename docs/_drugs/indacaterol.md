---
layout: default
title: Indacaterol
parent: Prédiction du modèle uniquement (L5)
nav_order: 396
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
description: "Indacaterol : nouvelle indication prédite, Nephrogenic syndrome of inappropriate antidiuresis (niveau de preuve L5). En France, AMM dans la BDPM : 7 (valides : 7)"
---

# Indacaterol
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

## Indacaterol: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## Résumé en Une Phrase

L'indacaterol est un bêta-2-agoniste inhalé à action ultra-longue, utilisé dans les maladies respiratoires obstructives (les données d'indication originale ne sont pas renseignées dans les licences françaises compilées).
Le modèle TxGNN le prédit comme potentiellement efficace pour la **maladie bronchique**, avec **22 essais cliniques** et **20 publications** associés. Il s'agit toutefois en pratique du domaine respiratoire natif du médicament, et non d'un véritable repositionnement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Nephrogenic syndrome of inappropriate antidiuresis |
| Score de Prédiction TxGNN | 0.9954 |
| Niveau de Preuve | L5 (selon les règles du système ; à interpréter avec prudence, voir ci-dessous) |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 7) |
| Nombre d'AMM | 7 (valides : 7) |
| Décision Recommandée | Hold |

Remarque : le classement a été fait sur l'indication prédite la mieux étayée (rang 7 dans la liste TxGNN). Les six premières prédictions (syndrome néphrogénique d'antidiurèse inappropriée, céphalées, céphalalgie trigémino-autonomique, paraténonite, tendinite calcifiante, hypertrichose) n'ont aucun essai ni publication (niveau L5) et aucune plausibilité mécanistique ; elles sont considérées comme des artefacts de calcul.

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Indacaterol est (traduction non officielle) : « Agoniste des récepteurs adrénergiques bêta-2 ». Texte original en anglais : "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0 ; consulté le 2026-12-01). D'après les connaissances pharmacologiques établies, l'indacaterol est un bêta-2-agoniste à action ultra-longue : il active les récepteurs bêta-2 adrénergiques, augmente l'AMPc et relâche le muscle lisse bronchique, ce qui permet une bronchodilatation sur 24 heures avec une prise quotidienne.

La maladie bronchique est directement liée à ce mécanisme. Cependant, l'indacaterol appartient déjà à ce domaine thérapeutique (asthme, BPCO) : la prédiction reflète donc très probablement une annotation incomplète des indications d'origine (le champ « indication originale » est vide) plutôt qu'une nouvelle piste thérapeutique. Il convient de réconcilier le statut réglementaire et l'historique de l'étiquetage avant toute recommandation.

---

## Preuves d'Essais Cliniques

Parmi les 22 essais recensés, les plus pertinents sont listés ci-dessous (10 maximum).

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT01079130](https://clinicaltrials.gov/study/NCT01079130) | Phase 3 | Terminé | 511 | Efficacité bronchodilatatrice sur 14 jours de différentes doses d'indacaterol vs placebo et salmétérol dans l'asthme persistant |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | Phase 3 | Terminé | 2216 | QMF149 (indacaterol/mométasone) vs mométasone seule sur 52 semaines dans l'asthme mal contrôlé |
| [NCT00529529](https://clinicaltrials.gov/study/NCT00529529) | Phase 3 | Terminé | 805 | Sécurité sur 26 semaines de l'indacaterol (300 et 600 µg) vs salmétérol dans l'asthme persistant modéré à sévère |
| [NCT04259164](https://clinicaltrials.gov/study/NCT04259164) | Phase 3 | Terminé | 28 | Effet anti-inflammatoire de l'ajout du glycopyrronium à indacaterol/mométasone sur la réponse asthmatique tardive induite par allergène |
| [NCT00403637](https://clinicaltrials.gov/study/NCT00403637) | Phase 2/3 | Terminé | 45 | Doses uniques d'indacaterol (150, 300, 600 µg) vs formotérol et placebo dans l'asthme persistant |
| [NCT00545272](https://clinicaltrials.gov/study/NCT00545272) | Phase 2 | Terminé | 392 | Étude dose-réponse de 14 jours de 4 doses d'indacaterol vs placebo et formotérol |
| [NCT01609478](https://clinicaltrials.gov/study/NCT01609478) | Phase 2 | Terminé | 335 | Efficacité, sécurité et pharmacocinétique de l'indacaterol acétate (75 et 150 µg) sur 12 semaines dans l'asthme persistant |
| [NCT01156844](https://clinicaltrials.gov/study/NCT01156844) | Phase 2 | Terminé | 191 | Efficacité bronchodilatatrice de trois schémas posologiques d'indacaterol dans l'asthme |
| [NCT02892019](https://clinicaltrials.gov/study/NCT02892019) | Phase 2 | Terminé | 79 | Effets de l'indacaterol acétate (75 et 150 µg) sur la fonction pulmonaire chez des enfants asthmatiques de 6 à 11 ans |
| [NCT04206761](https://clinicaltrials.gov/study/NCT04206761) | Phase 3 | Retiré | 0 | IRM au xénon sous trithérapie QVM149 ; étude retirée sans inclusion, donc sans valeur probante |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [32653074](https://pubmed.ncbi.nlm.nih.gov/32653074/) | 2020 | ECR (phase 3, IRIDIUM) | Lancet Respir Med | Trithérapie mométasone-indacaterol-glycopyrronium en une prise quotidienne vs ICS-LABA dans l'asthme insuffisamment contrôlé |
| [34783265](https://pubmed.ncbi.nlm.nih.gov/34783265/) | 2022 | ECR / revue | Expert Rev Respir Med | Association fixe indacaterol/glycopyrronium/mométasone dans l'asthme modéré à sévère |
| [33871819](https://pubmed.ncbi.nlm.nih.gov/33871819/) | 2021 | Revue | Drugs | Revue d'Enerzair Breezhaler dans l'asthme de l'adulte insuffisamment contrôlé |
| [31425937](https://pubmed.ncbi.nlm.nih.gov/31425937/) | 2019 | Revue | Respir Med | Ultra-LABA dans l'asthme, à utiliser uniquement avec un corticoïde inhalé |
| [23348973](https://pubmed.ncbi.nlm.nih.gov/23348973/) | 2013 | Revue | Am J Respir Crit Care Med | Rôle des bêta-2-agonistes dans les maladies pulmonaires |
| [22611179](https://pubmed.ncbi.nlm.nih.gov/22611179/) | 2012 | Revue | Pharmacol Rev | Pharmacologie et usage thérapeutique des bronchodilatateurs |
| [40887869](https://pubmed.ncbi.nlm.nih.gov/40887869/) | 2025 | Étude pharmacologique | Pharmacol Res Perspect | Comparaison moléculaire des bêta-2-agonistes courts, longs et ultra-longs |
| [19609496](https://pubmed.ncbi.nlm.nih.gov/19609496/) | 2009 | Revue | Adv Ther | Bronchodilatation rapide et soutenue de l'indacaterol dans la BPCO et l'asthme |
| [22499359](https://pubmed.ncbi.nlm.nih.gov/22499359/) | 2012 | Revue | Pharmacotherapy | Indacaterol, nouveau bêta-2-agoniste à action ultra-longue |
| [34329722](https://pubmed.ncbi.nlm.nih.gov/34329722/) | 2021 | Données de pontage de dose | Pulm Pharmacol Ther | Dose de mométasone dans les associations indacaterol/mométasone et indacaterol/glycopyrronium/mométasone |

---

## Informations de Marché en France

Aucune indication approuvée n'est renseignée dans les données compilées.

<!-- review:begin fr-lic-20261106-indacaterol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les sept AMM recensées sont toutes annulées ; aucune indication approuvée n'est renseignée dans les données compilées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-indacaterol-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62036213 | ONBREZ BREEZHALER 300 microgrammes, poudre pour inhalation en gélule | Poudre pour inhalation en gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 67084265 | ONBREZ BREEZHALER 150 microgrammes, poudre pour inhalation en gélule | Poudre pour inhalation en gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 62553246 | ULTIBRO BREEZHALER 85 microgrammes/43 microgrammes, poudre pour inhalation en gélule | Poudre pour inhalation en gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 67100189 | ATECTURA BREEZHALER 125 microgrammes/260 microgrammes, poudre pour inhalation en gélule | Poudre pour inhalation en gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 64670426 | ATECTURA BREEZHALER 125 microgrammes/127,5 microgrammes, poudre pour inhalation en gélule | Poudre pour inhalation en gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 65632154 | ATECTURA BREEZHALER 125 microgrammes/62,5 microgrammes, poudre pour inhalation en gélule | Poudre pour inhalation en gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 61300756 | ENERZAIR BREEZHALER 114 microgrammes/46 microgrammes/136 microgrammes, poudre pour inhala… | Poudre pour inhalation en gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-indacaterol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ONBREZ BREEZHALER 300 microgrammes, poudre pour inhalation en gélule (code CIS 62036213), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Onbrez Breezhaler est indiqué en traitement bronchodilatateur continu de l’obstruction des voies respiratoires chez les patients adultes atteints de broncho-pneumopathie chronique obstructive (BPCO).

Source : [ONBREZ BREEZHALER 300 microgrammes, poudre pour inhalation en gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/onbrez-breezhaler-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62036213 ; date d'AMM : 2009-11-30 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-indacaterol-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances (pas du texte de la notice)** : hypertension, syndrome du QT long (y compris familial), épilepsie, hyperglycémie, diabète et acidocétose diabétique, carence en potassium, arrêt cardiaque soudain, maladie de la conduction cardiaque, thyrotoxicose/hyperthyroïdie/maladie de Basedow, maladie coronarienne.
- **Interactions médicamenteuses** : 441 interactions recensées. Parmi les principales :
  - Modérées : acarbose, isométheptène, famotidine, épinéphrine, albiglutide, alogliptine, metformine, pioglitazone, canagliflozine, chlorpropamide, clarithromycine, dapagliflozine, saxagliptine.
  - Mineures : hydrocortisone, aprépitant, triamcinolone, dexaméthasone, béclométasone, bétaméthasone, budésonide.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves cliniques pour la maladie bronchique sont abondantes, mais elles relèvent du domaine respiratoire natif de l'indacaterol et non d'un véritable repositionnement. Les neuf autres prédictions n'ont aucune preuve et aucune plausibilité mécanistique.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice (mises en garde et contre-indications) sur le site de l'ANSM, afin de lever le blocage du criblage de sécurité.
- Obtenir les données de mécanisme d'action depuis DrugBank.
- Réconcilier le statut réglementaire et l'historique d'étiquetage, et confirmer les indications d'origine.
- Décider si l'évaluation d'une indication déjà couverte (asthme/BPCO) a un intérêt, ou si l'analyse doit être redirigée vers de véritables nouvelles indications.
- Plan de surveillance de sécurité pour les populations à risque cardiovasculaire, métabolique (diabète) et électrolytique (hypokaliémie).

<!-- review:begin fr-lic-20261106-indacaterol-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Réconcilier le statut réglementaire (AMM annulées) et l'historique d'étiquetage, et confirmer les indications d'origine. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-indacaterol-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les sept MM recensées sont toutes annulées ; a » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ONBREZ BREEZHALER 300 microgrammes, poudre pour inhalation en gélule est citée | Section sourcée ajoutée | [ONBREZ BREEZHALER 300 microgrammes, poudre pour inhalation en gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/onbrez-breezhaler-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

