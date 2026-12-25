---
layout: default
title: Temsirolimus
parent: Prédiction du modèle uniquement (L5)
nav_order: 736
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Temsirolimus : nouvelle indication prédite, Liposarcome (niveau de preuve L5). Indication d'origine : Carcinome rénal à cellules claires…"
monitor_inn: "TEMSIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "vulva sarcoma"]
---

# Temsirolimus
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

## Temsirolimus : Du Carcinome Rénal et du Lymphome du Manteau au Liposarcome
{: .text-alpha }

## Résumé en Une Phrase

Le temsirolimus est un inhibiteur de mTOR, initialement utilisé pour le traitement du carcinome rénal et du lymphome à cellules du manteau.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **liposarcome**, avec **2 essais cliniques** (phases 1/2 et 2) et **1 publication** (une revue) soutenant actuellement cette direction.
Ces preuves restent indirectes : aucune étude ne porte spécifiquement sur le liposarcome.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Carcinome rénal à cellules claires, lymphome à cellules du manteau (texte d'indication de l'AMM française non renseigné) |
| Nouvelle Indication Prédite | Liposarcome |
| Score de Prédiction TxGNN | 0,9954 |
| Niveau de Preuve | L5 (voir note ci-dessous) |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

*Note sur le niveau de preuve : l'évaluation initiale attribuait L2, mais aucun essai de phase 2/3 terminé ne cible spécifiquement le liposarcome. Les deux essais sont de populations mixtes (sarcomes des tissus mous et des os, ou tumeurs solides pédiatriques) et la seule publication est une revue. D'après les règles de détermination, le niveau retenu ici est plutôt L4 (preuves précliniques/mécanistiques et essais indirects).*

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Temsirolimus (traduction non officielle) : « Le temsirolimus est un inhibiteur de mTOR (cible de la rapamycine chez les mammifères). Le temsirolimus se lie à une protéine intracellulaire (FKBP-12), et le complexe protéine-médicament inhibe l’activité de mTOR, qui contrôle la division cellulaire. L’inhibition de l’activité de mTOR a entraîné un arrêt de croissance en phase G1 dans les cellules tumorales traitées. » Texte original en anglais : "Temsirolimus is an inhibitor of mTOR (mammalian target of rapamycin). Temsirolimus binds to an intracellular protein (FKBP-12), and the protein-drug complex inhibits the activity of mTOR that controls cell division. Inhibition of mTOR activity resulted in a G1 growth arrest in treated tumor cells." ([DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736), version du 2020-03-30 ; consulté le 2026-11-19). Sur la base des connaissances générales, le temsirolimus est un analogue de la rapamycine qui inhibe mTOR, une kinase centrale de la croissance et de la prolifération cellulaires. Son efficacité a été établie dans le carcinome rénal avancé et le lymphome à cellules du manteau.

La voie PI3K/AKT/mTOR est fréquemment activée dans les sarcomes des tissus mous. Dans les liposarcomes bien différenciés et dédifférenciés, amplifiés pour MDM2/CDK4, une dépendance aux signaux mTOR et IGF-1R a été évoquée. Cela fournit une justification mécanistique plausible, et l'association avec le cixutumumab (anti-IGF-1R) cible l'amont du même axe.

Le score TxGNN élevé (0,9954) est cohérent avec ce lien au niveau de la voie, mais il s'agit d'une prédiction computationnelle et non d'une preuve clinique. Les deux autres prédictions (liposarcome myxoïde ovarien, sarcome vulvaire) ne reposent sur aucune donnée clinique ni bibliographique et sont purement spéculatives. Le liposarcome myxoïde est en général porté par la fusion FUS-DDIT3, et sa dépendance à mTOR n'est pas établie.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00949325](https://clinicaltrials.gov/study/NCT00949325) | Phase 1/2 | Terminé | 24 | Temsirolimus + doxorubicine liposomale dans les sarcomes avancés des tissus mous et des os : recherche d'un schéma posologique sûr, puis évaluation de l'efficacité. Population mixte, efficacité spécifique au liposarcome non confirmée. |
| [NCT01614795](https://clinicaltrials.gov/study/NCT01614795) | Phase 2 | Terminé | 46 | Cixutumumab + temsirolimus chez des patients pédiatriques atteints de tumeurs solides récidivantes ou réfractaires (dont sarcomes). Applicabilité limitée au liposarcome de l'adulte, rare chez l'enfant. |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Revue | Bulletin du cancer | Traitements ciblés des tumeurs conjonctives rares et des sarcomes, selon six sous-groupes moléculaires (translocations avec gènes de fusion, mutations de tyrosine kinases, etc.). Pertinence pour le temsirolimus dans le liposarcome non évaluée. |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60443413 | TORISEL 30 mg, solution à diluer et solvant pour solution pour perfusion | Solution à diluer et solvant pour solution pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-temsirolimus-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TORISEL 30 mg, solution à diluer et solvant pour solution pour perfusion (code CIS 60443413), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Carcinome rénal
> Torisel est indiqué en traitement de première intention du carcinome rénal (CR) avancé chez les patients adultes présentant au moins 3 des 6 facteurs de risque pronostique (voir rubrique 5.1).

Source : [TORISEL 30 mg, solution à diluer et solvant pour solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/torisel-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60443413 ; date d'AMM : 2007-11-19 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-temsirolimus-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de mTOR) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Veuillez consulter la notice ; au vu des contre-indications issues du graphe de connaissances, une surveillance de la glycémie, du bilan lipidique, de la fonction hépatique et rénale et de la fonction pulmonaire est à envisager |
| Protection de Manipulation | Veuillez consulter la notice |

---

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées pour ce rapport. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances** (à titre indicatif, il ne s'agit pas du texte de la notice) : maladie rénale, maladie hépatique, maladie de la vésicule biliaire, hyperglycémie, diabète et acidocétose diabétique, hyperlipidémie (dont familiale), accident vasculaire cérébral et troubles cérébrovasculaires, hyperbilirubinémie (dont syndrome de Gilbert), pneumopathie interstitielle, ainsi que diverses tumeurs cérébrales (astrocytomes, glioblastome à cellules géantes, tumeurs oligodendrogliales, etc.).
- **Interactions médicamenteuses** : 100 interactions recensées, dont les principales de niveau **majeur** :
  - amphotéricine B (et sa forme complexe lipidique)
  - dexaméthasone
  - clarithromycine

  Des interactions de niveau **modéré** existent notamment avec les antidiabétiques (acarbose, albiglutide, alogliptine, metformine, pioglitazone, canagliflozine, dapagliflozine, chlorpropamide), les corticoïdes (hydrocortisone, triamcinolone, bétaméthasone, budésonide), l'aprépitant, la cimétidine, la mésalazine et le balsalazide.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le lien mécanistique via mTOR est plausible, mais aucun essai ne cible spécifiquement le liposarcome, et la seule publication est une revue générale. Les données de sécurité issues de la notice manquent, ce qui bloque l'évaluation de sécurité.

<!-- review:begin fr-lic-20261106-temsirolimus-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La seule AMM française est abrogée et les données de sécurité issues de la notice manquent, ce qui bloque l'évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-temsirolimus-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice (mises en garde et contre-indications) depuis le site de l'ANSM
- Données détaillées sur le mécanisme d'action (DrugBank)
- Résultats publiés de NCT00949325 avec analyse du sous-groupe liposarcome
- Études ciblant spécifiquement le liposarcome (en particulier MDM2/CDK4-amplifié), idéalement de phase 2
- Évaluation de la faisabilité de la voie d'administration (perfusion intraveineuse) et de l'accès au médicament en France, compte tenu de l'abrogation de l'AMM
- Plan de surveillance de la sécurité tenant compte des comorbidités métaboliques, hépatiques, rénales et pulmonaires

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « a seule AMM française est abrogée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 60443413 (TORISEL 30 mg) est active, non abrogée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TORISEL 30 mg, solution à diluer et solvant pour solution pour perfusion est citée | Section sourcée ajoutée | [TORISEL 30 mg, solution à diluer et solvant pour solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/torisel-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

