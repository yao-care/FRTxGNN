---
layout: default
title: Bictegravir
parent: Prédiction du modèle uniquement (L5)
nav_order: 107
evidence_level: L5
indication_count: 3
monitor_inn: "bictegravir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Bictegravir : nouvelle indication prédite, Infection par le virus de l'immunodéficience simienne (simian immunodeficiency virus infection) (niveau de preuve L5). Indication d'origine : Non renseignée…"
---

# Bictegravir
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

## Bictégravir : inhibiteur de l'intégrase du VIH (INSTI) → infection par le virus de l'immunodéficience simienne (simian immunodeficiency virus infection)
{: .text-alpha }

## Résumé en Une Phrase

Le bictégravir est un inhibiteur de l'intégrase du VIH-1 (inhibiteur de transfert de brin de l'intégrase), utilisé dans l'association Biktarvy.
Le modèle TxGNN prédit qu'il pourrait être efficace contre l'**infection par le virus de l'immunodéficience simienne (simian immunodeficiency virus infection)**,
avec **0 essai clinique** et **3 publications** précliniques ou structurales soutenant actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Infection par le virus de l'immunodéficience simienne (simian immunodeficiency virus infection) |
| Score de Prédiction TxGNN | 0,9982 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Bictegravir est (traduction non officielle) : « Inhibiteur de l'intégrase du virus de l'immunodéficience humaine de type 1 ». Texte original en anglais : "Human immunodeficiency virus type 1 integrase inhibitor" ([ChEMBL CHEMBL3989866 (bictegravir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989866), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations connues, le bictégravir appartient à la classe des inhibiteurs de transfert de brin de l'intégrase (INSTI) du VIH-1, qui bloquent l'intégration de l'ADN viral dans le génome de la cellule hôte.

L'intégrase du virus de l'immunodéficience simienne (SIV) est structurellement très proche de celle du VIH-1. Une activité antivirale et une liaison de la classe INSTI sont donc plausibles sur le plan mécanistique. Les travaux disponibles décrivent une activité antivirale *in vitro* du bictégravir contre des variants du SIVmac239 résistants aux INSTI, ainsi que des structures d'intasomes VIH/SIV qui expliquent la liaison des INSTI et les mécanismes d'échappement viral.

Il faut toutefois relativiser : l'infection par le SIV touche les primates non humains. Son intérêt est celui d'un modèle translationnel pour la recherche sur le VIH, et non celui d'une nouvelle indication chez l'humain. Le score élevé reflète probablement la grande proximité entre SIV et VIH plutôt qu'un signal de repositionnement réellement nouveau.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [28923862](https://pubmed.ncbi.nlm.nih.gov/28923862/) | 2017 | Étude in vitro | Antimicrobial Agents and Chemotherapy | Activité antivirale du bictégravir et du cabotégravir contre le SIVmac239 et le VIH-1 résistants aux inhibiteurs d'intégrase |
| [32506843](https://pubmed.ncbi.nlm.nih.gov/32506843/) | 2021 | Revue (biologie structurale) | The FEBS Journal | Structures des intasomes VIH/SIV : liaison des INSTI et mécanismes d'échappement viral |
| [39559349](https://pubmed.ncbi.nlm.nih.gov/39559349/) | 2024 | Étude préclinique sur modèle animal | Frontiers in Immunology | Modèle de souris humanisée à double usage pour tester des stratégies antivirales contre le SIV et le VIH |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62844771 | BIKTARVY 50 mg/200 mg/25 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |
| 60246298 | BIKTARVY 30 mg/120 mg/15 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 81 interactions sont recensées. Parmi celles listées, les plus notables (niveau majeur) concernent les cations polyvalents, qui peuvent réduire l'absorption du bictégravir : hydroxyde d'aluminium, sels de calcium (acétate, carbonate, citrate, gluconate, lactate, phosphate), fer, kaolin, attapulgite, magaldrate, sels de magnésium (carbonate, chlorure, citrate). Des interactions de niveau modéré sont signalées avec l'aprépitant, la clarithromycine, la dexaméthasone, l'éliglustat et le phénylbutyrate de glycérol.

Veuillez consulter la notice pour les mises en garde et contre-indications.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Les preuves se limitent à des travaux précliniques (in vitro, structuraux, modèle animal) sans aucun essai clinique. L'infection par le SIV est une maladie animale sans pertinence clinique humaine directe : elle sert de modèle pour la recherche sur le VIH et ne constitue pas une nouvelle indication thérapeutique.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action
- Mises en garde et contre-indications issues de la notice ANSM
- Confirmation de l'intérêt de cette cible comme modèle de recherche translationnelle plutôt que comme indication humaine

<!-- review:begin log -->

## Journal de vérification

Ci-dessous le journal de vérification de cette page. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle) ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL3989866 (bictegravir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989866) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

