---
layout: default
title: Danaparoid
parent: Prédiction du modèle uniquement (L5)
nav_order: 211
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "danaparoid"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "Scott syndrome"]
description: "Danaparoid : nouvelle indication prédite, Glanzmann thrombasthenia (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Danaparoid
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Danaparoid: Glanzmann thrombasthenia
{: .text-alpha }

## Résumé en une phrase

Le danaparoïde est un héparinoïde anticoagulant (mélange d'héparane sulfate, de dermatane sulfate et de chondroïtine sulfate). Le texte de son indication d'origine n'est pas renseigné dans les données compilées pour ce rapport.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **thrombasthénie de Glanzmann**, mais **aucun essai clinique et aucune publication** ne soutiennent cette direction. Le mécanisme est même plutôt défavorable.

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données locales |
| Nouvelle indication prédite | Glanzmann thrombasthenia |
| Score de prédiction TxGNN | 0.9988 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision recommandée | Hold |

## Pourquoi cette prédiction est-elle raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles dans les sources compilées. D'après les connaissances générales, le danaparoïde agit surtout par une activité anti-Xa médiée par l'antithrombine. C'est un anticoagulant.

La thrombasthénie de Glanzmann est une maladie hémorragique due à un déficit ou un dysfonctionnement de l'intégrine plaquettaire αIIbβ3. Un anticoagulant devrait aggraver le risque hémorragique, et non l'améliorer. Il n'existe donc pas de lien mécanistique plausible entre l'usage d'origine et cette nouvelle indication.

Il ne s'appuie sur aucun rationnel thérapeutique. Les cinq autres prédictions suivent la même logique, avec les mêmes réserves :

| Rang | Maladie prédite | Score TxGNN | Évaluation |
|------|------|------|------|
| 2 | Trouble primaire de la libération plaquettaire | 0,9988 | Défaut plaquettaire non corrigé par l'anticoagulation ; risque hémorragique accru |
| 3 | Pseudo-maladie de von Willebrand | 0,9983 | Aucun effet correcteur sur l'interaction GPIbα-VWF ; risque hémorragique accru |
| 4 | Diathèse hémorragique par défaut d'un récepteur du collagène | 0,9930 | Le médicament ne cible pas ces récepteurs ; aggravation attendue du saignement |
| 5 | Trouble hémorragique lié à une thrombopénie constitutionnelle | 0,9930 | L'usage dans la thrombopénie induite par l'héparine (affection acquise et prothrombotique) ne se transpose pas |
| 6 | Syndrome de Scott | 0,9928 | Aggrave le défaut d'activité procoagulante au lieu de le corriger |

## Preuves d'essais cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la littérature

Aucune littérature associée n'est disponible actuellement.

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69449143 | ORGARAN 750 U.I. anti Xa/0,6 ml, solution injectable en ampoule | Solution injectable | VIATRIS SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-danaparoid-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ORGARAN 750 UI anti-Xa/0,6 mL, solution injectable en ampoule (code CIS 69449143), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement prophylactique de la maladie thrombo-embolique en chirurgie oncologique et orthopédique.
> · Traitement prophylactique des manifestations thrombo-emboliques chez les patients ayant des antécédents documentés de thrombopénie induite par héparine (TIH) et nécessitant un traitement préventif antithrombotique par voie parentérale.

Source : [ORGARAN 750 UI anti-Xa/0,6 mL, solution injectable en ampoule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69449143/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 69449143 ; date d'AMM : 1996-07-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-danaparoid-1 -->

## Considérations de sécurité

**Interactions médicamenteuses** : 139 interactions ont été recensées. Parmi les exemples signalés, plusieurs sont de niveau **majeur**, avec un risque hémorragique additif attendu :
- Acide acétylsalicylique
- Ibuprofène
- Kétorolac
- Abciximab
- Alteplase
- Acalabrutinib
- Déférasirox
- Trastuzumab emtansine
- Ibritumomab tiuxétan
- Tositumomab (I-131)

Des interactions de niveau **modéré** sont également signalées, notamment avec la fenfluramine, la sibutramine, le célécoxib, l'amiloride, l'aliskirène, le sugammadex, le diclofénac topique et les iodures I-123 et I-131.

**Point d'attention** : la combinaison d'un anticoagulant et d'une maladie hémorragique constitue en soi une contre-indication logique. Elle est détaillée dans l'analyse mécanistique ci-dessus.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles, qui ne sont pas disponibles dans les données compilées.

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication. Le mécanisme anticoagulant est opposé au besoin thérapeutique (risque d'aggraver les saignements).
- Les lacunes de données sur les mises en garde de la notice (bloquantes) et sur le mécanisme d'action empêchent de passer au criblage de sécurité.

<!-- review:begin fr-lic-20261106-danaparoid-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le mécanisme anticoagulant est opposé au besoin thérapeutique (risque d'aggraver les saignements), et l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-danaparoid-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (ANSM) pour les mises en garde et contre-indications.
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Disposer d'un rationnel biologique crédible expliquant comment un anticoagulant pourrait être bénéfique dans un trouble hémorragique plaquettaire. En l'absence d'un tel rationnel, il est recommandé de ne pas poursuivre cette piste.

<!-- review:begin fr-lic-20261106-danaparoid-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « En l'absence d'un tel rationnel, il est recommandé de ne pas poursuivre cette piste. / Clarifier l'indication d'origine de l'AMM annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-danaparoid-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarifier l'indication d'origine de l'AMM annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ORGARAN 750 UI anti-Xa/0,6 mL, solution injectable en ampoule est citée | Section sourcée ajoutée | [ORGARAN 750 UI anti-Xa/0,6 mL, solution injectable en ampoule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69449143/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

