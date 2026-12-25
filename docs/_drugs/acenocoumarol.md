---
layout: default
title: Acenocoumarol
parent: Prédiction du modèle uniquement (L5)
nav_order: 17
evidence_level: L5
indication_count: 3
monitor_inn: "acenocoumarol"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2"]
last_modified_at: 2026-12-25
description: "Acenocoumarol : nouvelle indication prédite, Déficit en cofacteur II de l'héparine (heparin cofactor 2 deficiency) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données locale"
---

# Acenocoumarol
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

## Acénocoumarol : antagoniste de la vitamine K → déficit en cofacteur II de l'héparine (heparin cofactor 2 deficiency)
{: .text-alpha }

## Résumé en Une Phrase

L'acénocoumarol est un anticoagulant de la classe des antivitamines K, commercialisé en France sous les noms SINTROM et MINI-SINTROM.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **déficit en cofacteur II de l'héparine (heparin cofactor 2 deficiency)**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Déficit en cofacteur II de l'héparine (heparin cofactor 2 deficiency) |
| Score de Prédiction TxGNN | 0.9984 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Acenocoumarol est (traduction non officielle) : « Inhibiteur de l'isoforme 1 de la sous-unité 1 du complexe vitamine K époxyde réductase ». Texte original en anglais : "Vitamin k epoxide reductase complex subunit 1 isoform 1 inhibitor" ([ChEMBL CHEMBL397420 (acenocoumarol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL397420), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, l'acénocoumarol est un antagoniste de la vitamine K : il inhibe VKORC1 et réduit la synthèse des facteurs de coagulation vitamine K-dépendants (II, VII, IX, X).

Le déficit en cofacteur II de l'héparine est une thrombophilie héréditaire, dans laquelle la capacité d'inhibition de la thrombine est diminuée. Une anticoagulation par antivitamine K est donc biologiquement plausible pour prévenir la thrombose, en réduisant la production des facteurs que ce cofacteur contribue à contrôler.

Ce lien repose uniquement sur le phénotype thrombotique commun. Aucune donnée spécifique à cette maladie n'a été fournie, et le score élevé de TxGNN est une prédiction computationnelle, non une preuve clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61510352 | SINTROM 4 mg, comprimé quadrisécable | Comprimé quadrisécable | MERUS LABS LUXCO II (LUXEMBOURG) | Active |
| 62148714 | MINI-SINTROM 1 mg, comprimé | Comprimé | MERUS LABS LUXCO II (LUXEMBOURG) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-acenocoumarol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SINTROM 4 mg, comprimé quadrisécable (code CIS 61510352), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Cardiopathies emboligènes : prévention des complications thrombo-emboliques en rapport avec certains troubles du rythme auriculaire (fibrillations auriculaires, flutter, tachycardie atriale), certaines valvulopathies mitrales, les prothèses valvulaires.
> · Prévention des complications thrombo-emboliques des infarctus du myocarde compliqués : thrombus mural, dysfonction ventriculaire gauche sévère, dyskinésie emboligène, en relais de l’héparine.

Source : [SINTROM 4 mg, comprimé quadrisécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61510352/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61510352 ; date d'AMM : 1990-12-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-acenocoumarol-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 117 interactions connues sont recensées, dont le niveau de gravité n'est pas précisé. Parmi elles : calcitriol, pantoprazole, morphine, metformine, oméprazole, lansoprazole, vancomycine, prednisone, hydrocortisone, métronidazole, acide acétylsalicylique, dexaméthasone et simvastatine.

Veuillez consulter la notice pour les autres informations de sécurité (mises en garde, contre-indications).

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le score du modèle (0.9984), sans essai clinique ni publication portant sur cette maladie. Le niveau de preuve est L5 et les données de sécurité de la notice sont manquantes.

**Pour avancer, les éléments suivants sont nécessaires :**
- Recherche d'études cliniques ou de publications portant directement sur le déficit en cofacteur II de l'héparine
- Données détaillées sur le mécanisme d'action (MOA)
- Mises en garde et contre-indications issues de la notice ANSM
- Évaluation du niveau de gravité des interactions médicamenteuses
- Vérification de la voie d'administration et de la compatibilité avec la nouvelle indication

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL397420 (acenocoumarol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL397420) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SINTROM 4 mg, comprimé quadrisécable est citée | Section sourcée ajoutée | [SINTROM 4 mg, comprimé quadrisécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61510352/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

