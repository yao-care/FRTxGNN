---
layout: default
title: Verteporfin
parent: Prédiction du modèle uniquement (L5)
nav_order: 810
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "verteporfin"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies"]
description: "Verteporfin : nouvelle indication prédite, Trouble de la phosphorylation oxydative mitochondriale dû à des anomalies de l'ADN nucléaire (mitochondrial oxidative p… (niveau de preuve L5). Indication d…"
---

# Verteporfin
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

## Verteporfin: Trouble de la phosphorylation oxydative mitochondriale dû à des anomalies de l'ADN nucléaire (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)
{: .text-alpha }

## Résumé en Une Phrase

La vertéporfine est un photosensibilisant, initialement utilisé pour le traitement de la dégénérescence maculaire.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **trouble de la phosphorylation oxydative mitochondriale dû à des anomalies de l'ADN nucléaire**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : la prédiction repose uniquement sur le score du modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Trouble de la phosphorylation oxydative mitochondriale dû à des anomalies de l'ADN nucléaire (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies) |
| Score de Prédiction TxGNN | 0.9949 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Verteporfin est (traduction non officielle) : « Inhibiteur de l'ADN ». Texte original en anglais : "DNA inhibitor" ([ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations connues, la vertéporfine est un photosensibilisant activé par une lumière rouge non thermique (environ 689 nm). Il génère des espèces réactives de l'oxygène dans les tissus néovasculaires, ce qui explique son usage dans la dégénérescence maculaire. Des travaux précliniques rapportent aussi une inhibition de l'interaction YAP-TEAD, indépendante de la lumière.

Aucun lien mécanistique direct n'est établi entre ces propriétés et les troubles de la phosphorylation oxydative (OXPHOS) liés à l'ADN nucléaire. Une connexion via les voies du stress mitochondrial ou oxydatif est plausible, mais non vérifiée.

Il faut surtout signaler que la production d'espèces réactives de l'oxygène pourrait **aggraver** un dysfonctionnement mitochondrial. Le sens de l'effet est donc incertain, voire potentiellement défavorable. Le score élevé du modèle doit être interprété avec une grande prudence.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64637807 | VISUDYNE 15 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-verteporfin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VISUDYNE 15 mg, poudre pour solution pour perfusion (code CIS 64637807), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Visudyne est indiqué dans le traitement
> - des adultes atteints de dégénérescence maculaire exsudative (humide) liée à l’âge (DMLA) présentant une néovascularisation choroïdienne (NVC) rétrofovéolaire à prédominance visible, ou

Source : [VISUDYNE 15 mg, poudre pour solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/visudyne-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 64637807 ; date d'AMM : 2000-07-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-verteporfin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : porphyrie héréditaire, maladie du métabolisme des porphyrines, porphyrie, maladie hépatique, maladie de la vésicule biliaire.
- **Interactions médicamenteuses** : 117 interactions recensées. Parmi les principales (niveau modéré) :
  - tétracyclines : doxycycline, tétracycline, minocycline (y compris formes topiques) ;
  - sulfamides hypoglycémiants : glimépiride, glipizide, glibenclamide (glyburide), tolbutamide, tolazamide, acétohexamide, chlorpropamide ;
  - autres : acide acétylsalicylique, lévofloxacine, mannitol, sulfasalazine, bêta-carotène, papavérine.
  - Une interaction de niveau mineur est signalée avec la polymyxine B.

  Beaucoup de ces substances sont photosensibilisantes ou susceptibles de l'être, ce qui est pertinent avec la vertéporfine.
- Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique ni publication. Le mécanisme est incertain et potentiellement défavorable.

<!-- review:begin fr-lic-20261106-verteporfin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le mécanisme est incertain et potentiellement défavorable, et il n'existe plus d'AMM valide en France. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-verteporfin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications officielles de la notice (ANSM), élément bloquant pour le criblage de sécurité.
- Les données détaillées sur le mécanisme d'action (DrugBank).
- Des études précliniques évaluant l'effet de la vertéporfine sur la fonction mitochondriale, notamment le risque d'aggravation par le stress oxydatif.
- Une revue de la littérature et des registres d'essais pour cette indication.
- Une évaluation de la faisabilité de la voie d'administration (perfusion avec activation lumineuse) pour une maladie systémique.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et il n'existe plus d'AMM valide en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VISUDYNE 15 mg, poudre pour solution pour perfusion est citée | Section sourcée ajoutée | [VISUDYNE 15 mg, poudre pour solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/visudyne-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

