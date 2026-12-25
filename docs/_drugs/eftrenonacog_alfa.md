---
layout: default
title: Eftrenonacog Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 272
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "eftrenonacog alfa"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia"]
description: "Eftrenonacog Alfa : nouvelle indication prédite, Pseudo-maladie de von Willebrand (pseudo-von Willebrand disease) (niveau de preuve L5). En France, AMM dans la BDPM : 5 (valides : 5)"
---

# Eftrenonacog Alfa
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

## Eftrenonacog Alfa: Pseudo-maladie de von Willebrand (pseudo-von Willebrand disease)
{: .text-alpha }

## Résumé en Une Phrase

Eftrenonacog alfa (ALPROLIX) est un facteur IX de coagulation recombinant fusionné à un fragment Fc, initialement utilisé pour le traitement de l'hémophilie, y compris la forme symptomatique chez les porteuses.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **pseudo-maladie de von Willebrand**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pseudo-maladie de von Willebrand (pseudo-von Willebrand disease) |
| Score de Prédiction TxGNN | 0.9948 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Eftrenonacog Alfa est (traduction non officielle) : « Protéine exogène de facteur IX de coagulation ». Texte original en anglais : "Coagulation factor IX exogenous protein" ([ChEMBL CHEMBL4594598 (eftrenonacog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594598), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations connues, eftrenonacog alfa est un facteur IX recombinant couplé à un fragment Fc (rFIXFc). Il remplace le facteur IX déficient dans la voie intrinsèque de la coagulation, ce qui justifie son usage dans l'hémophilie.

Le lien avec la nouvelle indication est faible. La pseudo-maladie de von Willebrand (de type plaquettaire) est due à des mutations avec gain de fonction de la GPIbα plaquettaire. Celles-ci augmentent la liaison des plaquettes au facteur von Willebrand, entraînent l'élimination des grands multimères de VWF et provoquent des saignements d'origine plaquettaire. Le défaut porte sur l'interaction plaquette-VWF, et non sur un déficit en facteur IX.

Le score élevé du modèle (0,9948) reflète probablement une proximité dans le réseau des maladies hémorragiques, plutôt qu'une justification mécanistique. Cette prédiction doit donc être considérée avec une grande prudence.

Deux autres prédictions du modèle présentent la même limite : le trouble primaire de la libération plaquettaire (0.9942) et la thrombasthénie de Glanzmann (0.9928). Dans les deux cas, le défaut est plaquettaire et se situe en dehors de la voie du facteur IX. Aucun essai ni publication ne les soutient.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

<!-- review:begin fr-lic-20261106-eftrenonacog_alfa-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les cinq AMM, détenues par Swedish Orphan Biovitrum (Suède), sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-eftrenonacog_alfa-1 -->

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66430312 | ALPROLIX 500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM (SUEDE) | Active |
| 68071018 | ALPROLIX 1000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM (SUEDE) | Active |
| 64611260 | ALPROLIX 250 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM (SUEDE) | Active |
| 60256036 | ALPROLIX 3000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM (SUEDE) | Active |
| 64832013 | ALPROLIX 2000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM (SUEDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-eftrenonacog_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ALPROLIX 3000 UI, poudre et solvant pour solution injectable (code CIS 60256036), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement et prophylaxie des épisodes hémorragiques chez les patients atteints d’hémophilie B (déficit congénital en facteur IX).
> ALPROLIX est indiqué dans toutes les tranches d’âge.

Source : [ALPROLIX 3000 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/alprolix-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60256036 ; date d'AMM : 2016-05-12 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-eftrenonacog_alfa-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées pour ce rapport, et aucune interaction médicamenteuse n'a été retrouvée.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai clinique ni publication, et le mécanisme du facteur IX ne correspond pas au défaut plaquettaire de la pseudo-maladie de von Willebrand.
- Le produit ne dispose plus d'AMM valide en France et les données de sécurité de la notice sont manquantes, ce qui bloque le passage à l'étape de criblage de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde et contre-indications) pour le criblage de sécurité
- Obtenir les données sur le mécanisme d'action via DrugBank
- Rechercher des données précliniques ou cliniques pertinentes pour la pseudo-maladie de von Willebrand
- Clarifier le statut réglementaire du produit en France et la voie d'administration

<!-- review:begin fr-lic-20261106-eftrenonacog_alfa-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire du produit en France (AMM annulées) et la voie d'administration » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-eftrenonacog_alfa-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les cinq AMM, détenues par Swedish Orphan Biovitrum (Suède), sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL4594598 (eftrenonacog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594598) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ALPROLIX 3000 UI, poudre et solvant pour solution injectable est citée | Section sourcée ajoutée | [ALPROLIX 3000 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/alprolix-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

