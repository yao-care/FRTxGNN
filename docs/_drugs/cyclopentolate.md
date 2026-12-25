---
layout: default
title: Cyclopentolate
parent: Prédiction du modèle uniquement (L5)
nav_order: 202
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "CYCLOPENTOLATE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
description: "Cyclopentolate : nouvelle indication prédite, Syndrome de la queue de cheval (cauda equina syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Cyclopentolate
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

## Cyclopentolate: Syndrome de la queue de cheval (cauda equina syndrome)
{: .text-alpha }

## Résumé en Une Phrase

Le cyclopentolate est un anticholinergique (antagoniste muscarinique) utilisé en collyre, initialement indiqué pour obtenir une cycloplégie (paralysie de l'accommodation).
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome de la queue de cheval**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome de la queue de cheval (cauda equina syndrome) |
| Score de Prédiction TxGNN | 0.9954 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cyclopentolate (traduction non officielle) : « Cette préparation anticholinergique bloque les réponses du muscle sphincter de l'iris et du muscle accommodateur du corps ciliaire à la stimulation cholinergique, ce qui produit une dilatation pupillaire (mydriase) et une paralysie de l'accommodation (cycloplégie). Elle agit rapidement, mais sa durée d'action est plus courte que celle de l'atropine. » Texte original en anglais : "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the accommodative muscle of the ciliary body to cholinergic stimulation, producing pupillary dilation (mydriasis) and paralysis of accommodation (cycloplegia). It acts rapidly, but has a shorter duration than atropine." ([DailyMed: Cyclogyl (cyclopentolate hydrochloride) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d008c76-7210-4ace-90fa-7cd22762e12e), version du 2024-06-25 ; consulté le 2026-11-19). Sur la base des informations connues, le cyclopentolate fait partie de la classe des antagonistes muscariniques. Son efficacité dans la cycloplégie et la mydriase par voie ophtalmique est établie.

Un raisonnement théorique est possible : le syndrome de la queue de cheval provoque souvent des troubles vésicaux, et le blocage des récepteurs muscariniques pourrait réduire l'hyperactivité du détrusor. Cependant, cette hypothèse reste fragile : le cyclopentolate est un agent ophtalmique sans usage systémique ou urologique établi, et il n'agit pas sur la pathologie sous-jacente, qui est une compression neurologique.

Le score élevé (0,9954) reflète une prédiction du modèle uniquement, sans aucune preuve clinique ou bibliographique.

### Autres indications prédites (pour information)

| Rang | Indication prédite | Score TxGNN | Niveau de preuve | Commentaire |
|------|------|------|------|------|
| 2 | Vessie neurogène (terme obsolète dans l'ontologie) | 0,9940 | L5 | Les antimuscariniques (oxybutynine, toltérodine) sont un traitement établi de l'hyperactivité neurogène du détrusor, d'où une plausibilité au niveau de la classe. Aucune donnée sur l'exposition systémique ou la sécurité du cyclopentolate. Le terme devrait être reclassé vers « hyperactivité neurogène du détrusor ». |
| 3 | Syndrome de l'intestin irritable | 0,9927 | L5 | Les antispasmodiques anticholinergiques (dicyclomine, hyoscyamine) sont utilisés pour les douleurs abdominales. Aucun développement oral ou digestif du cyclopentolate ; effets anticholinergiques systémiques problématiques possibles (constipation, effets centraux). |

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69255195 | SKIACOL 0,5 POUR CENT, collyre | Collyre en solution | LABORATOIRES ALCON | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cyclopentolate-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SKIACOL 0,5 POUR CENT, collyre (code CIS 69255195), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Chez l’adulte et l’enfant de 1 an et plus :
> · Cycloplégie et mydriase avant les mesures de réfraction.
> · Diagnostic des ésotropies post-chirurgicales.
> · Dilatation pré-opératoire pour cataracte, photocoagulation.

Source : [SKIACOL 0,5 POUR CENT, collyre — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69255195/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 69255195 ; date d'AMM : 1988-03-01 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cyclopentolate-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie du graphe, et non texte de la notice) : hypertension, diabète et acidocétose diabétique, hyperplasie bénigne de la prostate, maladies cardiovasculaires (cardiopathie, maladie coronarienne, arrêt cardiaque soudain, troubles de la conduction cardiaque, artériosclérose, athérosclérose), glaucome à angle fermé, hyperthyroïdie (maladie de Basedow, thyrotoxicose), lésions ou maladies cérébrales, syndrome de Down.
- **Interactions médicamenteuses** : aucune interaction retrouvée dans les données compilées.

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être compilées. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai, aucune publication. Le rationnel mécanistique reste théorique pour un collyre sans usage systémique, et les contre-indications du graphe sont nombreuses.

<!-- review:begin fr-lic-20261106-cyclopentolate-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai, aucune publication, et le produit n'est plus commercialisé en France (AMM annulée). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cyclopentolate-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Compléter les données sur le mécanisme d'action (DrugBank)
- Rechercher des essais cliniques et des publications sur les trois indications prédites
- Reclasser le terme obsolète « vessie neurogène » vers « hyperactivité neurogène du détrusor » avant toute évaluation
- Évaluer la compatibilité de voie d'administration (collyre vs voie systémique) et l'exposition systémique requise
- Comparer avec les antimuscariniques déjà établis (oxybutynine, toltérodine, dicyclomine) pour juger de l'intérêt réel

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et le produit n'est plus commercialisé en France (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cyclogyl (cyclopentolate hydrochloride) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d008c76-7210-4ace-90fa-7cd22762e12e) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SKIACOL 0,5 POUR CENT, collyre est citée | Section sourcée ajoutée | [SKIACOL 0,5 POUR CENT, collyre — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69255195/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

