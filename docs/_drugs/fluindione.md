---
layout: default
title: Fluindione
parent: Prédiction du modèle uniquement (L5)
nav_order: 335
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Fluindione : nouvelle indication prédite, Polyarthrite rhumatoïde (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "FLUINDIONE"
predicted_indications: ["rheumatoid arthritis"]
drugbank_id: DB13136
---

# Fluindione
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

## Fluindione : D'un anticoagulant antivitamine K à la polyarthrite rhumatoïde
{: .text-alpha }

## Résumé en Une Phrase

Fluindione est un anticoagulant de la classe des indandiones (antivitamine K), qui figure dans la BDPM sous le nom de PREVISCAN. Le modèle TxGNN prédit qu'il pourrait être efficace pour la **polyarthrite rhumatoïde**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

<!-- review:begin fr-lic-20261201s-fluindione-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Fluindione est un anticoagulant de la classe des indandiones (antivitamine K), commercialisé en France sous le nom de PREVISCAN. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-fluindione-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Polyarthrite rhumatoïde |
| Score de Prédiction TxGNN | 0,9934 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles dans les données compilées pour ce rapport. Sur la base des connaissances générales, la fluindione fait partie des indandiones, une classe d'antivitamines K qui inhibent la vitamine K époxyde réductase (VKORC1) et réduisent ainsi la synthèse des facteurs de coagulation dépendants de la vitamine K.

Aucun lien mécanistique n'est étayé par les données disponibles entre cette action anticoagulante et la polyarthrite rhumatoïde. Une hypothèse purement spéculative pourrait relier la signalisation de la coagulation et de la thrombine à l'inflammation synoviale, mais aucun essai ni aucune publication ne la soutient. Le score élevé du modèle (0,9934) reste une prédiction algorithmique.

Il faut aussi noter que l'exposition chronique à un anticoagulant comporte un risque hémorragique et une marge thérapeutique étroite. Ces éléments plaident contre un repositionnement sans preuves solides.

<!-- review:begin fr-lic-20261106-fluindione-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Il faut aussi noter que le médicament n'a plus d'AMM valide en France et que l'exposition chronique à un anticoagulant comporte un risque hémorragique et une marge thérapeutique étroite. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fluindione-1 -->

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68133651 | PREVISCAN 20 mg, comprimé quadrisécable | Comprimé quadrisécable | MERCK SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-fluindione-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PREVISCAN 20 mg, comprimé quadrisécable (code CIS 68133651), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Renouvellement d’un traitement équilibré par fluindione dans les indications suivantes:
> · Cardiopathies emboligènes : prévention des complications thrombo-emboliques en rapport avec certains troubles du rythme auriculaire (fibrillations auriculaires, flutter, tachycardie atriale), certaines valvulopathies mitrales, les prothèses valvulaires.
> · Prévention des complications thrombo-emboliques des infarctus du myocarde compliqués : thrombus mural, dysfonction ventriculaire gauche sévère, dyskinésie emboligène
> · Traitement des thromboses veineuses profondes et de l’embolie pulmonaire ainsi que la prévention de leurs récidives.

Source : [PREVISCAN 20 mg, comprimé quadrisécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68133651/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68133651 ; date d'AMM : 1988-10-12 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fluindione-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées. Par ailleurs, en tant qu'anticoagulant, la fluindione expose à un risque hémorragique, ce qui constitue un frein majeur à tout repositionnement dans une maladie chronique.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication. Le mécanisme n'est pas documenté et le profil de risque hémorragique est défavorable.

<!-- review:begin fr-lic-20261106-fluindione-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le mécanisme n'est pas documenté, l'AMM est annulée et le profil de risque hémorragique est défavorable. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fluindione-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Notice officielle de l'ANSM (mises en garde et contre-indications) pour permettre un criblage de sécurité
- Revue de la littérature préclinique sur le lien entre la voie de la coagulation et la polyarthrite rhumatoïde
- Données précliniques ou observationnelles montrant un signal d'efficacité avant tout essai clinique
- Évaluation du rapport bénéfice/risque hémorragique face aux alternatives déjà disponibles

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « que le médicament n'a plus d'AMM valide en France et » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « l'AMM est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | « commercialisé sous le nom PREVISCAN » → figure dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PREVISCAN 20 mg, comprimé quadrisécable est citée | Section sourcée ajoutée | [PREVISCAN 20 mg, comprimé quadrisécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68133651/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

