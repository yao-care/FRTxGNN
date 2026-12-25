---
layout: default
title: Tropicamide
parent: Prédiction du modèle uniquement (L5)
nav_order: 793
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "TROPICAMIDE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
description: "Tropicamide : nouvelle indication prédite, Syndrome de la queue de cheval (cauda equina syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : 4 (valides : 4)"
---

# Tropicamide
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

## Tropicamide: Syndrome de la queue de cheval (cauda equina syndrome)
{: .text-alpha }

## Resume en Une Phrase

Le tropicamide est un antagoniste muscarinique à courte durée d'action, utilisé en ophtalmologie pour obtenir une mydriase et une cycloplégie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome de la queue de cheval**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Predite | Syndrome de la queue de cheval (cauda equina syndrome) |
| Score de Prediction TxGNN | 0.9953 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Decision Recommandee | Hold |

## Pourquoi Cette Prediction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Tropicamide (traduction non officielle) : « Cette préparation anticholinergique bloque les réponses du muscle sphincter de l'iris et du muscle ciliaire à la stimulation cholinergique, provoquant une dilatation de la pupille (mydriase). La préparation la plus concentrée (1 %) paralyse également l'accommodation. » Texte original en anglais : "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), version du 2023-02-15 ; consulté le 2026-11-19). Sur la base des informations connues, le tropicamide est un antagoniste des récepteurs muscariniques (les données pharmacologiques indiquent une liaison aux récepteurs M2, M3, M4 et M5). Il est utilisé en collyre pour dilater la pupille lors des examens du fond d'œil.

Le lien hypothétique serait une action antimuscarinique sur l'hyperactivité du détrusor, responsable des troubles vésicaux associés au syndrome de la queue de cheval. Ce raisonnement reste toutefois fragile. Le tropicamide n'existe qu'en formulation ophtalmique, avec une exposition systémique minimale, ce qui rend peu plausible un effet sur la vessie ou le tissu nerveux. De plus, le syndrome de la queue de cheval est avant tout une urgence chirurgicale (décompression) : un antimuscarinique ne pourrait au mieux traiter qu'un symptôme, pas la compression sous-jacente.

Les deux autres prédictions du modèle vont dans le même sens, avec les mêmes limites :
- **Vessie neurogène** (terme signalé comme obsolète dans l'ontologie, à reclasser vers un terme actuel) : score de 0,9913. Des antimuscariniques établis (oxybutynine, toltérodine) existent déjà et sont bien plus plausibles que le tropicamide.
- **Syndrome de l'intestin irritable** : score de 0,9912. Des antispasmodiques approuvés (dicyclomine, hyoscyamine) couvrent déjà ce besoin.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Litterature

Aucune littérature associée disponible actuellement.

## Informations de Marche en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62915154 | MYDRIATICUM 0,5 POUR CENT, collyre | Collyre | THEA | Active |
| 64029712 | MYDRIATICUM 2 mg/0,4 ml, collyre en récipient unidose | Collyre | THEA | Active |
| 67423452 | MYDRIASERT, insert ophtalmique | Insert | THEA | Active |
| 65082408 | MYDRANE 0,2 mg/ml + 3,1 mg/ml + 10 mg/ml, solution injectable | Solution injectable | THEA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-tropicamide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MYDRIATICUM 0,5 POUR CENT, collyre (code CIS 62915154), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Mydriase à visée diagnostique.
> · Mydriase thérapeutique.

Source : [MYDRIATICUM 0,5 POUR CENT, collyre — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62915154/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62915154 ; date d'AMM : 1988-11-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tropicamide-1 -->

## Considerations de Securite

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : hypertension artérielle, glaucome à angle ouvert, glaucome à angle fermé, hypertension oculaire, diabète et acidocétose diabétique, arrêt cardiaque soudain, maladie de la conduction cardiaque, hyperthyroïdie (dont maladie de Basedow et thyrotoxicose), ischémie myocardique et maladie coronarienne.
- **Interactions médicamenteuses** : 14 interactions recensées, dont 10 avec des médicaments (atropine, chlorure de potassium, vancomycine, simvastatine, prednisolone, famotidine, warfarine, lidocaïne, fluconazole, brimonidine), toutes de niveau de gravité non précisé. Les 4 autres correspondent à des données de liaison aux récepteurs muscariniques M2 à M5.

Les mises en garde et contre-indications officielles de la notice ANSM n'ont pas pu être récupérées. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Etapes

**Decision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai ni publication. La formulation ophtalmique à faible exposition systémique, l'absence d'AMM valide et l'existence d'alternatives antimuscariniques approuvées rendent le repositionnement peu pertinent.

**Pour avancer, les elements suivants sont necessaires :**
- Récupérer et analyser la notice officielle de l'ANSM (mises en garde et contre-indications), une lacune bloquante pour le criblage de sécurité
- Compléter les données sur le mécanisme d'action du tropicamide
- Reclasser la vessie neurogène vers un terme d'ontologie actuel
- Évaluer, en cas de poursuite, la faisabilité d'une formulation systémique et son profil de sécurité
- Comparer avec les antimuscariniques déjà approuvés pour les indications visées

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MYDRIATICUM 0,5 POUR CENT, collyre est citée | Section sourcée ajoutée | [MYDRIATICUM 0,5 POUR CENT, collyre — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62915154/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

