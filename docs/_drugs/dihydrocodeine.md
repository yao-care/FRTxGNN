---
layout: default
title: Dihydrocodeine
parent: Prédiction du modèle uniquement (L5)
nav_order: 243
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "dihydrocodeine"
predicted_indications: ["nasal cavity disease", "allergic urticaria", "papillary conjunctivitis", "faucial diphtheria", "cervical disc degenerative disorder", "headache disorder", "cold urticaria", "trigeminal autonomic cephalalgia"]
description: "Dihydrocodeine : nouvelle indication prédite, Maladie de la cavité nasale (nasal cavity disease) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Dihydrocodeine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Dihydrocodeine: Maladie de la cavité nasale (nasal cavity disease)
{: .text-alpha }

## Résumé en Une Phrase

La dihydrocodéine est un opioïde utilisé comme antalgique et antitussif, associé dans les données compilées à des indications touchant les voies respiratoires supérieures (rhinite allergique, rhinite vasomotrice, pharyngite, rhume, nasopharyngite).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **maladie de la cavité nasale**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.
Cette prédiction repose uniquement sur le calcul du modèle (niveau de preuve L5).

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Maladie de la cavité nasale (nasal cavity disease) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Dihydrocodeine est (traduction non officielle) : « Agoniste du récepteur opioïde mu ». Texte original en anglais : "Mu opioid receptor agonist" ([ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266), CC BY-SA 3.0 ; consulté le 2026-12-01). Sur la base des informations connues, la dihydrocodéine est un opioïde à visée antalgique et antitussive. Les indications d'origine (rhinite, nasopharyngite, rhume) concernent des affections des voies respiratoires supérieures, et la maladie de la cavité nasale appartient à la même région anatomique.

Le lien est toutefois **faible et indirect**. Aucune donnée mécanistique ne permet d'expliquer en quoi un opioïde agirait sur une pathologie nasale. Le score élevé du modèle (0,9999) correspond vraisemblablement à la proximité avec les indications existantes, plutôt qu'à un véritable signal de repositionnement.

Les autres prédictions du modèle sont du même ordre : laryngopharyngite aiguë (0.9999, probablement un chevauchement avec les indications existantes), urticaire allergique, conjonctivite papillaire, diphtérie fauciale, discopathie cervicale dégénérative, céphalées (seule piste avec deux publications indirectes), urticaire au froid et céphalalgie trigémino-autonomique. Aucune ne dispose d'essai clinique. Pour les urticaires, la libération d'histamine induite par les opioïdes pourrait même aggraver la maladie.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la maladie de la cavité nasale.

À titre indicatif, deux publications indirectes ont été identifiées pour une autre indication prédite (céphalées) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [28521551](https://pubmed.ncbi.nlm.nih.gov/28521551/) | 2017 | Revue | Journal of Pain & Palliative Care Pharmacotherapy | Synthèse des revues Cochrane publiées de janvier à mars 2017 ; aucune donnée spécifique à la dihydrocodéine confirmée |
| [11915306](https://pubmed.ncbi.nlm.nih.gov/11915306/) | 2002 | Étude clinique / cas d'abus | Nihon Arukoru Yakubutsu Igakkai Zasshi | Trois cas d'abus d'un sirop antitussif ; signal de mésusage et de dépendance, et non preuve d'efficacité |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67482372 | DICODIN L.P. 60 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ENNOGEN HEALTHCARE (EUROPE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-dihydrocodeine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DICODIN L.P. 60 mg, comprimé à libération prolongée (code CIS 67482372), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> DICODIN L.P. 60 mg, comprimé à libération prolongée est indiqué chez l’adulte (à partir de 15 ans) pour le traitement symptomatique des douleurs d’intensité modérée.

Source : [DICODIN L.P. 60 mg, comprimé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67482372/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 67482372 ; date d'AMM : 1989-01-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dihydrocodeine-1 -->

## Considérations de Sécurité

Les données issues de la notice (mises en garde, contre-indications) ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité.

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hypertension, insuffisance hépatique, épilepsie, insomnie, bronchopneumopathie chronique obstructive, maladie rénale, pancréatite, maladie de la vésicule biliaire, thrombopénie, hypothyroïdie, ulcère gastroduodénal, maladie inflammatoire de l'intestin, diabète et acidocétose diabétique, hypertrophie bénigne de la prostate, hypotension, goutte, abus ou dépendance aux substances, hémophilie, maladie coronarienne et infarctus du myocarde, hémoglobinopathie.
- **Interactions médicamenteuses** : 119 interactions recensées. Parmi celles listées :
  - **Majeures** : alvimopan, bupropion.
  - **Modérées** : aprépitant, atropine, attapulgite, cimétidine, clidinium, dexaméthasone, dexfenfluramine, dicyclomine, dolasétron, dronabinol, éluxadoline, fenfluramine, glycopyrronium, granisétron, hyoscyamine, kaolin, lopéramide, mépenzolate.
- **Risque lié à la classe** : les opioïdes comportent un risque de dépendance, de dépression respiratoire et de céphalées par abus médicamenteux. Le signal d'abus relevé dans la littérature va dans le même sens.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai ni publication directe, avec un lien mécanistique faible.

<!-- review:begin fr-lic-20261106-dihydrocodeine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (L5), sans essai ni publication directe, avec un lien mécanistique faible. De plus, la seule AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dihydrocodeine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde et contre-indications) pour le criblage de sécurité.
- Obtenir les données sur le mécanisme d'action (par exemple via DrugBank).
- Mener une recherche bibliographique ciblée sur la dihydrocodéine dans les pathologies nasales.
- Évaluer la compatibilité des voies d'administration (actuellement non évaluée) ainsi que le rapport bénéfice/risque, compte tenu du risque de dépendance et des nombreuses contre-indications.
- Si une piste doit être retenue, la prédiction « céphalées » (L4) est la seule disposant de publications, mais celles-ci sont indirectes et défavorables à un usage des opioïdes.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la seule AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque l'étape de criblage de sécu » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DICODIN L.P. 60 mg, comprimé à libération prolongée est citée | Section sourcée ajoutée | [DICODIN L.P. 60 mg, comprimé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67482372/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

