---
layout: default
title: Cetuximab
parent: Prédiction du modèle uniquement (L5)
nav_order: 159
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "cetuximab"
predicted_indications: ["bronchial adenomas/carcinoids childhood", "chondroid hamartoma", "ductal or ductular proliferation", "non-seminomatous lesion", "tumor of testis and paratestis", "odontogenic cyst", "thyroglossal duct cyst", "cystic neoplasm", "epiglottis neoplasm", "pre-malignant neoplasm"]
description: "Cetuximab : nouvelle indication prédite, Bronchial adenomas/carcinoids childhood (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Cetuximab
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

## Cetuximab: Bronchial adenomas/carcinoids childhood
{: .text-alpha }

## Résumé en Une Phrase

Le cétuximab est un anticorps monoclonal dirigé contre le récepteur de l'EGFR, initialement utilisé pour le traitement du cancer colorectal et des carcinomes épidermoïdes de la tête et du cou.
Le modèle TxGNN prédit qu'il pourrait être efficace pour les **adénomes/carcinoïdes bronchiques de l'enfant**, avec un score très élevé (0,9995).
En revanche, **aucun essai clinique ni aucune publication** ne soutient actuellement cette prédiction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Bronchial adenomas/carcinoids childhood |
| Score de Prédiction TxGNN | 0.9995 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cetuximab (traduction non officielle) : « Le récepteur du facteur de croissance épidermique (EGFR, HER1, c-ErbB-1) est une glycoprotéine transmembranaire appartenant à une sous-famille de récepteurs à activité tyrosine kinase de type I comprenant EGFR, HER2, HER3 et HER4. L'EGFR est exprimé de façon constitutive dans de nombreux tissus épithéliaux normaux, notamment la peau et le follicule pileux. […] Le cétuximab se lie spécifiquement à l'EGFR sur les cellules normales et tumorales, et inhibe de manière compétitive la liaison du facteur de croissance épidermique (EGF) et d'autres ligands, tels que le facteur de croissance transformant alpha. » Texte original en anglais : "The epidermal growth factor receptor (EGFR, HER1, c-ErbB-1) is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases including EGFR, HER2, HER3, and HER4. The EGFR is constitutively expressed in many normal epithelial tissues, including the skin and hair follicle. […] Cetuximab binds specifically to the EGFR on both normal and tumor cells, and competitively inhibits the binding of epidermal growth factor (EGF) and other ligands, such as transforming growth factor-alpha." ([DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9), version du 2026-04-16 ; consulté le 2026-11-19). Sur la base des informations connues, le cétuximab est un anticorps qui bloque l'EGFR (récepteur du facteur de croissance épidermique). Son efficacité a été établie dans le cancer colorectal exprimant l'EGFR et dans les carcinomes épidermoïdes de la tête et du cou.

Rien dans les données ne montre que la signalisation EGFR soit un moteur des carcinoïdes bronchiques pédiatriques. Le lien mécanistique n'est donc pas étayé, et la similarité avec l'indication d'origine n'a pas été évaluée.

**Autres indications prédites (à titre de contexte)** : le modèle a produit plusieurs prédictions avec des scores quasi identiques. Deux d'entre elles disposent de preuves plus substantielles que la première et méritent d'être examinées en priorité :
- **Néoplasme prémalin** (niveau L2) : un essai de phase 2 terminé (NCT00524017) évalue le cétuximab en monothérapie dans des lésions prémalignes des voies aéro-digestives supérieures, avec un rationnel de chimioprévention (surexpression de l'EGFR dans ces lésions).
- **Néoplasme kystique** (niveau L2) : une étude de phase II dans les carcinomes des glandes salivaires et un essai de phase I/II dans le carcinome adénoïde kystique (NCT01192087). Les données sont précoces, sans signal d'efficacité clair.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement pour la nouvelle indication prédite principale (adénomes/carcinoïdes bronchiques de l'enfant).

Pour information, essais relatifs aux deux indications prédites les mieux documentées :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00524017](https://clinicaltrials.gov/study/NCT00524017) | Phase 2 | Terminé | 35 | Cétuximab en monothérapie dans des lésions prémalignes des voies aéro-digestives supérieures à haut risque (prémalin) ; résultats d'efficacité non fournis |
| [NCT01192087](https://clinicaltrials.gov/study/NCT01192087) | Phase 1/2 | Inconnu | 49 | Cétuximab + IMRT + boost d'ions carbone dans le carcinome adénoïde kystique (néoplasme kystique) ; étude de faisabilité/toxicité |
| [NCT00397384](https://clinicaltrials.gov/study/NCT00397384) | Phase 1 | Terminé | 43 | Erlotinib + cétuximab dans des cancers avancés ; sécurité du double blocage de l'EGFR, spécificité limitée (néoplasme kystique) |
| [NCT00101348](https://clinicaltrials.gov/study/NCT00101348) | Phase 1/2 | Terminé | 66 | Erlotinib, cétuximab ± bévacizumab dans des tumeurs solides ; population non spécifique (néoplasme kystique) |
| [NCT01637194](https://clinicaltrials.gov/study/NCT01637194) | Phase 1 | Terminé | 12 | Cétuximab + évérolimus dans des tumeurs solides ; petit effectif (néoplasme kystique) |
| [NCT00482222](https://clinicaltrials.gov/study/NCT00482222) | Phase 3 | Inconnu | 340 | Chimiothérapie à base d'oxaliplatine ± cétuximab dans les métastases hépatiques colorectales résécables ; ne concerne pas les lésions prémalignes |

---

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement pour la nouvelle indication prédite principale. Publications relatives aux indications prédites les mieux documentées :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [18804410](https://pubmed.ncbi.nlm.nih.gov/18804410/) | 2009 | Essai de phase II | Oral Oncology | Cétuximab dans les carcinomes des glandes salivaires récurrents/métastatiques (30 patients, dont 23 carcinomes adénoïdes kystiques), critère : bénéfice clinique ≥ 6 mois |
| [24412287](https://pubmed.ncbi.nlm.nih.gov/24412287/) | 2014 | Revue | Oral Oncology | Ciblage de l'EGFR pour la chimioprévention des cancers de la tête et du cou ; surexpression de l'EGFR dans les lésions orales prémalignes |
| [33243986](https://pubmed.ncbi.nlm.nih.gov/33243986/) | 2020 | Revue | Nature Reviews Disease Primers | Vue d'ensemble des carcinomes épidermoïdes de la tête et du cou |
| [35300246](https://pubmed.ncbi.nlm.nih.gov/35300246/) | 2022 | Essai de phase II randomisé | Clin Transl Radiat Oncol | Cétuximab, gemcitabine et radiothérapie dans le cancer du pancréas localement avancé (résultats à long terme, essai PARC) ; concerne la prolifération canalaire |
| [41546361](https://pubmed.ncbi.nlm.nih.gov/41546361/) | 2025 | Rapport de cas | Gan to Kagaku Ryoho | Carcinome intra-osseux primitif sur kyste odontogène de la mandibule |
| [30576676](https://pubmed.ncbi.nlm.nih.gov/30576676/) | 2019 | Rapport de cas | J Oral Maxillofac Surg | Régression d'une métastase médiastinale de carcinome intra-osseux primitif sous nivolumab |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66843357 | ERBITUX 5 mg/ml, solution pour perfusion | Solution pour perfusion | MERCK KGAA (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-cetuximab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ERBITUX 5 mg/ml, solution pour perfusion (code CIS 66843357), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Erbitux est indiqué dans le traitement des patients présentant un cancer colorectal métastatique avec gène RAS de type sauvage exprimant le récepteur du facteur de croissance épidermique (EGFR)
> • en association avec une chimiothérapie à base d’irinotecan,

Source : [ERBITUX 5 mg/ml, solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/erbitux-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 66843357 ; date d'AMM : 2007-02-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cetuximab-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (anticorps monoclonal anti-EGFR) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Veuillez consulter la notice ; la littérature signale des réactions cutanées fréquentes et des réactions graves à la perfusion |
| Protection de Manipulation | Veuillez consulter la notice |

---

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 20 interactions ont été recensées. Les principales :
  - **Majeures** : acide aminolévulinique, thalidomide.
  - **Modérées** : inhibiteurs de la pompe à protons (rabéprazole, oméprazole, dexlansoprazole, ésoméprazole, lansoprazole, pantoprazole), méthoxsalène, acide aminolévulinique topique, capécitabine, carboplatine, cisplatine, fluorouracile, idélalisib, aminolévulinate de méthyle topique, omacétaxine, oxaliplatine, vertéporfine.
- **Réactions à la perfusion** : la littérature fournie mentionne que le cétuximab peut provoquer des réactions graves à la perfusion (rapport de cas, PMID 39415301).

Les mises en garde et contre-indications de la notice ne sont pas disponibles dans les données compilées : veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction principale (adénomes/carcinoïdes bronchiques de l'enfant) repose uniquement sur le score du modèle (niveau L5), sans essai ni publication, et sans lien mécanistique démontré.

<!-- review:begin fr-lic-20261106-cetuximab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction principale (adénomes/carcinoïdes bronchiques de l'enfant) repose uniquement sur le score du modèle (niveau L5), sans essai ni publication, et sans lien mécanistique démontré. Par ailleurs, la seule AMM française recensée est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cetuximab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications), car l'absence de ces données bloque le criblage de sécurité.
- Obtenir les données sur le mécanisme d'action depuis DrugBank.
- Établir un lien biologique entre l'EGFR et les carcinoïdes bronchiques pédiatriques (expression de l'EGFR, études précliniques).
- Envisager de prioriser les indications mieux documentées (lésions prémalignes des voies aéro-digestives supérieures, tumeurs des glandes salivaires/carcinome adénoïde kystique), en obtenant les résultats d'efficacité des essais NCT00524017 et NCT01192087.
- Clarifier la situation réglementaire en France et la disponibilité réelle du produit.

<!-- review:begin fr-lic-20261106-cetuximab-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire en France (AMM annulée) et la disponibilité réelle du produit. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cetuximab-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Par ailleurs, la seule AMM française recensée est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ERBITUX 5 mg/ml, solution pour perfusion est citée | Section sourcée ajoutée | [ERBITUX 5 mg/ml, solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/erbitux-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

