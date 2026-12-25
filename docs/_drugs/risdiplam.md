---
layout: default
title: Risdiplam
parent: Prédiction du modèle uniquement (L5)
nav_order: 672
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Risdiplam : nouvelle indication prédite, Acné (niveau de preuve L5). Indication d'origine : Non précisée dans les données d'AMM compilées (le texte d'indication…"
monitor_inn: "RISDIPLAM"
predicted_indications: ["acne (disease)"]
---

# Risdiplam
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

## Risdiplam : De l'Amyotrophie Spinale à l'Acné
{: .text-alpha }

## Résumé en Une Phrase

Le risdiplam est un modulateur d'épissage du gène SMN2, connu sous le nom commercial Evrysdi, et il est utilisé dans l'amyotrophie spinale.
Le modèle TxGNN le prédit comme potentiellement efficace pour l'**acné**, mais cette prédiction repose uniquement sur un score du modèle.
**Aucun essai clinique** et **aucune publication** ne la soutiennent actuellement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non précisée dans les données d'AMM compilées (le texte d'indication est vide) |
| Nouvelle Indication Prédite | Acné |
| Score de Prédiction TxGNN | 0,9945 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Risdiplam (traduction non officielle) : « Le risdiplam est un modificateur de l'épissage du gène de survie du motoneurone 2 (SMN2) conçu pour traiter les patients atteints d'amyotrophie spinale (SMA) causée par des mutations du chromosome 5q entraînant un déficit en protéine SMN. À l'aide d'essais in vitro et d'études sur des modèles animaux transgéniques de SMA, il a été démontré que le risdiplam augmente l'inclusion de l'exon 7 dans les transcrits d'acide ribonucléique messager (ARNm) de SMN2 ainsi que la production de protéine SMN complète dans le cerveau. » Texte original en anglais : "Risdiplam is a survival of motor neuron 2 (SMN2) splicing modifier designed to treat patients with spinal muscular atrophy (SMA) caused by mutations in chromosome 5q that lead to SMN protein deficiency. Using in vitro assays and studies in transgenic animal models of SMA, risdiplam was shown to increase exon 7 inclusion in SMN2 messenger ribonucleic acid (mRNA) transcripts and production of full-length SMN protein in the brain." ([DailyMed: Evrysdi (risdiplam) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eceb9a99-7191-4be5-87c3-0102707cf98e), version du 2026-11-02 ; consulté le 2026-11-19). D'après les informations générales, le risdiplam est un modulateur d'épissage de SMN2, approuvé dans l'amyotrophie spinale. Les données compilées pour ce rapport ne contiennent toutefois pas de texte d'indication officiel pour confirmer cet usage.

Il n'existe pas de lien évident entre la modulation de l'épissage de SMN2 et la physiopathologie de l'acné : production de sébum, hyperkératinisation folliculaire, colonisation par *Cutibacterium acnes* et inflammation. Un lien éventuel serait spéculatif, par exemple via des effets d'épissage hors cible sur des gènes de voies inflammatoires ou sébacées. Aucune donnée disponible ne l'étaye.

Le score élevé du modèle (0.9945 pour l'acné) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Cette prédiction doit donc être considérée comme une hypothèse très préliminaire.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68009899 | EVRYSDI 0,75 mg/mL, poudre pour solution buvable | Poudre pour solution buvable | ROCHE REGISTRATION (ALLEMAGNE) | Active |
| 69544050 | EVRYSDI 5 mg, comprimé pelliculé | Comprimé pelliculé | ROCHE REGISTRATION (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-risdiplam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de EVRYSDI 0,75 mg/mL, poudre pour solution buvable (code CIS 68009899), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Evrysdi est indiqué dans le traitement de l’amyotrophie spinale (SMA) 5q chez les patients avec un diagnostic clinique de SMA de Type 1, Type 2 ou Type 3 ou avec une à quatre copies du gène SMN2.

Source : [EVRYSDI 0,75 mg/mL, poudre pour solution buvable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/evrysdi-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 68009899 ; date d'AMM : 2021-03-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-risdiplam-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** (2 interactions de niveau modéré identifiées) :
  - Metformine : niveau modéré
  - Méthylnaltrexone : niveau modéré

Veuillez consulter la notice pour les mises en garde et contre-indications, qui ne sont pas disponibles dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication ni justification mécanistique plausible.
- Les données de sécurité de la notice sont absentes.

<!-- review:begin fr-lic-20261106-risdiplam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée, et les données de sécurité de la notice sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-risdiplam-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde et contre-indications), car l'absence de ces données bloque le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Établir un lien biologique plausible entre la modulation de SMN2 et la physiopathologie de l'acné, par des études précliniques ou de mécanisme
- Évaluer la compatibilité des voies d'administration (la forme actuelle est une solution buvable, la forme topique n'étant pas documentée)
- Confirmer l'indication d'origine et le statut réglementaire actuel du produit

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Evrysdi (risdiplam) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eceb9a99-7191-4be5-87c3-0102707cf98e) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de EVRYSDI 0,75 mg/mL, poudre pour solution buvable est citée | Section sourcée ajoutée | [EVRYSDI 0,75 mg/mL, poudre pour solution buvable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/evrysdi-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

