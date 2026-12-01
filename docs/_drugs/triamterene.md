---
layout: default
title: Triamterene
parent: Prédiction du modèle uniquement (L5)
nav_order: 787
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "triamterene"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
description: "Triamterene : nouvelle indication prédite, Maladie rénale hypertensive maligne (malignant hypertensive renal disease) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données loc…"
---

# Triamterene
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

## Triamterene: Maladie rénale hypertensive maligne (malignant hypertensive renal disease)
{: .text-alpha }

## Résumé en Une Phrase

Le triamtérène est un diurétique épargneur de potassium, initialement utilisé pour traiter l'hypertension artérielle et l'insuffisance cardiaque congestive.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **maladie rénale hypertensive maligne**,
mais **aucun essai clinique** ni **aucune publication** directement pertinente ne soutient actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Maladie rénale hypertensive maligne (malignant hypertensive renal disease) |
| Score de Prédiction TxGNN | 0.9989 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Triamterene est (traduction non officielle) : « Bloqueur du canal sodique sensible à l'amiloride, ENaC ». Texte original en anglais : "Amiloride-sensitive sodium channel, ENaC blocker" ([ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances générales, le triamtérène est un diurétique épargneur de potassium qui bloque le canal sodique épithélial (ENaC) du néphron distal. Il réduit ainsi la pression artérielle par perte de sodium et de volume.

Ce mécanisme est proche de l'indication d'origine (hypertension), ce qui explique le score élevé du modèle pour la maladie rénale hypertensive.

La plausibilité clinique est toutefois limitée. L'hypertension maligne exige un contrôle tensionnel rapide, le plus souvent par voie parentérale. Le risque d'hyperkaliémie et d'insuffisance rénale rend un diurétique épargneur de potassium peu adapté. La prédiction reste purement computationnelle.

### Autres prédictions du modèle (toutes classées Hold)

| Rang | Indication prédite | Score TxGNN | Niveau de preuve | Commentaire |
|---|---|---|---|---|
| 2 | Hypertension rénovasculaire maligne | 0,9989 | L5 | Urgence aiguë ; rétention de potassium et baisse de la perfusion rénale préoccupantes |
| 3 | Hypertension pulmonaire d'origine multifactorielle mal élucidée | 0,9988 | L5 | Lien faible ; aucun effet connu sur le remodelage vasculaire pulmonaire |
| 4 | Hypertension pulmonaire liée à une maladie pulmonaire et/ou à l'hypoxie | 0,9988 | L5 | Les deux articles retrouvés ne soutiennent pas l'indication |
| 5 | Syndrome de Braddock | 0,9984 | L5 | Prédiction purement computationnelle |
| 6 | Cœur pulmonaire chronique | 0,9975 | L4 | Preuves indirectes issues de l'insuffisance cardiaque en général |

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est actuellement enregistré.

## Preuves de la Littérature

Aucune littérature n'est disponible pour l'indication principale (maladie rénale hypertensive maligne). Pour les indications de rang inférieur, deux prédictions disposent de publications, qui restent indirectes ou peu pertinentes :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [1916562](https://pubmed.ncbi.nlm.nih.gov/1916562/) | 1991 | Étude clinique (hémodynamique, association) | Fortschritte der Medizin | Chez 12 patients en insuffisance cardiaque chronique (NYHA II-III), l'association vérapamil/triamtérène/hydrochlorothiazide pendant 4 semaines a réduit la pression artérielle (145/93 à 133/86 mmHg) et la fréquence cardiaque (indication : cœur pulmonaire chronique, preuve indirecte) |
| [2924690](https://pubmed.ncbi.nlm.nih.gov/2924690/) | 1989 | Revue | Deutsche medizinische Wochenschrift | Comparaison, chez 16 patients en insuffisance cardiaque, d'une association diurétique (hydrochlorothiazide + triamtérène) et d'un digitalique (indication : cœur pulmonaire chronique, preuve indirecte) |
| [2766837](https://pubmed.ncbi.nlm.nih.gov/2766837/) | 1989 | Rapport de cas | Chest | Œdème pulmonaire à basse pression après la prise d'un comprimé triamtérène-hydrochlorothiazide, attribué à l'hydrochlorothiazide : il s'agit d'un effet indésirable, non d'un bénéfice |
| [5639361](https://pubmed.ncbi.nlm.nih.gov/5639361/) | 1968 | Préclinique (physiologie animale) | The Journal of Physiology | Étude du potentiel électrique de la muqueuse colique chez le rat, sans pertinence clinique pour l'indication |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63870751 | PRESTOLE, gélule | Gélule | ALMIRALL | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) :
  - Atteintes hépatiques : insuffisance hépatique, maladie du foie, coma hépatique, encéphalopathie hépatique, maladie de la vésicule biliaire, pancréatite
  - Atteintes rénales et urinaires : maladie rénale, anurie, néphrolithiase, néphrocalcinose, néphropathie urique aiguë, pyourètre
  - Troubles métaboliques : diabète de type 1 et de type 2, acidocétose diabétique, acidose, acidose lactique acquise, goutte, hyperuricémie, hypercalcémie, hyperparathyroïdie, ostéite fibreuse, troubles du métabolisme du phosphore
  - Autres : lupus érythémateux systémique (y compris pédiatrique), anémie par carence en acide folique, ictère néonatal
- **Interactions médicamenteuses** : 104 interactions recensées. Parmi celles listées :
  - **Majeure** : citrate de potassium (risque d'hyperkaliémie)
  - **Modérée** : hydrocortisone, métformine, bupropion, triamcinolone, morphine, dexaméthasone, bétaméthasone, bisacodyl, budésonide, canagliflozine, acide picosulfurique, polyéthylène glycol (3350 avec électrolytes), dapagliflozine, dronabinol
  - **Mineure** : famotidine, ranitidine, doxycycline, cimétidine, minocycline

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5 pour l'indication principale), sans essai ni publication. Le profil de risque est défavorable (hyperkaliémie, atteinte rénale) dans une urgence hypertensive. Les données de sécurité de la notice sont absentes.

<!-- review:begin fr-lic-20261106-triamterene-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La seule AMM française est annulée, et les données de sécurité de la notice sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-triamterene-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle de l'ANSM (mises en garde, contre-indications), lacune bloquante pour le screening de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Rechercher des études cliniques ou observationnelles ciblant la maladie rénale hypertensive, en particulier en dehors de la forme maligne
- Évaluer le risque d'hyperkaliémie chez les patients à fonction rénale altérée, et clarifier le statut commercial actuel du triamtérène en France

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « a seule AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

