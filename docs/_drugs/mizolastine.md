---
layout: default
title: Mizolastine
parent: Prédiction du modèle uniquement (L5)
nav_order: 508
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "MIZOLASTINE"
predicted_indications: ["acute intermittent porphyria", "psychogenic movement disorders", "lingual-facial-buccal dyskinesia", "chronic tic disorder", "benign shuddering attacks", "extrapyramidal and movement disease", "primary orthostatic tremor", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "carbamoyl phosphate synthetase I deficiency disease"]
description: "Mizolastine : nouvelle indication prédite, Porphyrie aiguë intermittente (acute intermittent porphyria) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Mizolastine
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

## Mizolastine: Porphyrie aiguë intermittente (acute intermittent porphyria)
{: .text-alpha }

## Résumé en Une Phrase

Mizolastine est un antihistaminique de seconde génération (antagoniste sélectif des récepteurs H1), initialement utilisé pour traiter la rhinite allergique et la rhinite vasomotrice.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **porphyrie aiguë intermittente**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction issue uniquement du modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Porphyrie aiguë intermittente (acute intermittent porphyria) |
| Score de Prédiction TxGNN | 0.9976 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Mizolastine est (traduction non officielle) : « Antagoniste des récepteurs H1 de l'histamine ». Texte original en anglais : "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL94454 (mizolastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL94454), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, mizolastine est un antagoniste sélectif des récepteurs H1 de l'histamine, dont l'efficacité dans les affections allergiques nasales est le fondement de son usage d'origine.

Pour la porphyrie aiguë intermittente, **aucun lien mécanistique n'est établi**. Cette maladie est un trouble de la biosynthèse de l'hème (déficit en PBGD/HMBS), et les antihistaminiques ne sont pas connus pour modifier le métabolisme des porphyrines. Le score élevé (0,9976) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les neuf autres prédictions suivent la même logique. Il s'agit principalement de troubles du mouvement (troubles moteurs psychogènes, dyskinésie linguo-facio-buccale, tics chroniques, tremblement orthostatique primaire, etc.) ainsi que de maladies métaboliques ou rares (déficit en carbamoyl-phosphate synthétase I). Aucune n'a de mécanisme étayé : mizolastine pénètre peu dans le cerveau et n'a pas d'activité anticholinergique notable.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64991179 | MIZOLLEN 10 mg, comprimé à libération modifiée | Comprimé pelliculé à libération modifiée | DESMA PHARMA | Active |
| 65120823 | MIZOCLER 10 mg, comprimé pelliculé à libération modifiée | Comprimé pelliculé à libération modifiée | DESMA PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-mizolastine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MIZOLLEN 10 mg, comprimé à libération modifiée (code CIS 64991179), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> La mizolastine est un anti-histaminique H1 d’action prolongée, indiquée dans le traitement symptomatique de la rhinoconjonctivite allergique saisonnière (rhume des foins), de la rhinoconjonctivite allergique perannuelle et de l'urticaire.

Source : [MIZOLLEN 10 mg, comprimé à libération modifiée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64991179/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 64991179 ; date d'AMM : 1997-06-10 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-mizolastine-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : aucune interaction médicamenteuse cliniquement documentée. La seule entrée disponible concerne la pharmacologie de la cible : mizolastine se lie au récepteur H1 de l'histamine (gène HRH1). Il n'est pas approuvé aux États-Unis.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique, aucune publication, aucun lien mécanistique plausible.

<!-- review:begin fr-lic-20261106-mizolastine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique, aucune publication, aucun lien mécanistique plausible. De plus, les deux AMM françaises sont annulées et les données de sécurité de la notice sont manquantes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-mizolastine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice (ANSM) : élément bloquant pour tout examen de sécurité
- Obtenir les données sur le mécanisme d'action (DrugBank) afin d'analyser d'éventuels liens mécanistiques
- Mener une revue de littérature et des études précliniques ciblées pour déterminer si une hypothèse biologique crédible existe pour la porphyrie aiguë intermittente
- Clarifier la disponibilité du produit en France
- Évaluer, parmi les autres indications prédites, s'il en existe une avec un fondement mécanistique plus solide

<!-- review:begin fr-lic-20261106-mizolastine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la disponibilité du produit en France, les AMM étant toutes annulées » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-mizolastine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, les deux AMM françaises sont annulées et les données de sécurité de la notice sont manquantes » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « les AMM étant toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL94454 (mizolastine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL94454) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MIZOLLEN 10 mg, comprimé à libération modifiée est citée | Section sourcée ajoutée | [MIZOLLEN 10 mg, comprimé à libération modifiée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64991179/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

