---
layout: default
title: Bendroflumethiazide
parent: Prédiction du modèle uniquement (L5)
nav_order: 95
evidence_level: L5
indication_count: 4
monitor_inn: "bendroflumethiazide"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
last_modified_at: 2026-11-24
description: "Bendroflumethiazide : nouvelle indication prédite, Néphropathie hypertensive maligne (malignant hypertensive renal disease) (niveau de preuve L5). Indication d'origine : Non renseignée dans les donné…"
---

# Bendroflumethiazide
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Bendroflumethiazide : diurétique thiazidique → Néphropathie hypertensive maligne (malignant hypertensive renal disease)
{: .text-alpha }

## Résumé en Une Phrase

La bendroflumethiazide est un diurétique thiazidique utilisé dans la prise en charge de l'hypertension artérielle.
Le modèle TxGNN prédit qu'elle pourrait être utile pour la **néphropathie hypertensive maligne (malignant hypertensive renal disease)**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Néphropathie hypertensive maligne (malignant hypertensive renal disease) |
| Score de Prédiction TxGNN | 0,9988 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Bendroflumethiazide est (traduction non officielle) : « Inhibiteur du cotransporteur sodium-chlorure sensible aux thiazidiques ». Texte original en anglais : "Thiazide-sensitive sodium-chloride cotransporter inhibitor" ([ChEMBL CHEMBL1684 (bendroflumethiazide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1684), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, la bendroflumethiazide est un diurétique thiazidique : elle favorise l'élimination urinaire de sodium et d'eau, ce qui réduit le volume circulant et la pression artérielle.

Un lien avec l'atteinte rénale d'origine hypertensive est plausible sur le plan biologique, par le biais du contrôle de la pression artérielle et du volume. Toutefois, l'hypertension maligne est une urgence hypertensive, habituellement prise en charge par des médicaments à action rapide administrés par voie parentérale ; les thiazidiques ne constituent pas un traitement standard dans ce contexte.

Le score élevé du modèle reflète très probablement la proximité avec l'indication de l'hypertension dans les données d'apprentissage, plutôt qu'une preuve indépendante. Cette prédiction doit donc être considérée comme une hypothèse, sans appui mécanistique confirmé.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61977014 | TENSIONORME, comprimé sécable | Comprimé sécable | ETHYX PHARMACEUTICALS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 168 interactions ont été recensées. Parmi elles, des interactions de niveau modéré avec notamment l'acarbose, la metformine, la pioglitazone, l'alogliptine, l'albiglutide (antidiabétiques), l'hydrocortisone, la dexaméthasone, la bétaméthasone, la triamcinolone et la béclométasone (corticoïdes), l'amphotéricine B, le bupropion, la morphine, l'oméprazole, le rabéprazole et la cholécalciférol. Des interactions de niveau mineur sont signalées avec la doxycycline, l'hyoscyamine et l'atropine.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication portant sur cette maladie. L'hypertension maligne relève d'une prise en charge d'urgence pour laquelle les thiazidiques ne sont pas un traitement de référence.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action de la molécule
- Mises en garde et contre-indications issues de la notice officielle
- Études cliniques ou publications évaluant directement la bendroflumethiazide dans la néphropathie hypertensive maligne
- Évaluation de la pertinence clinique face aux traitements parentéraux de référence

<!-- review:begin log -->

## Journal de vérification

Ci-dessous le journal de vérification de cette page. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle) ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1684 (bendroflumethiazide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1684) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

