---
layout: default
title: Ethosuximide
parent: Prédiction du modèle uniquement (L5)
nav_order: 305
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "ethosuximide"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
description: "Ethosuximide : nouvelle indication prédite, Syndrome néphrogénique d'antidiurèse inappropriée (nephrogenic syndrome of inappropriate antidiuresis) (niveau de preuve L5). Indication d'origine : Non re…"
---

# Ethosuximide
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

## Ethosuximide: Syndrome néphrogénique d'antidiurèse inappropriée (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Résumé en Une Phrase

Ethosuximide est un antiépileptique, initialement utilisé pour le traitement de l'épilepsie-absence.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome néphrogénique d'antidiurèse inappropriée (NSIAD)**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome néphrogénique d'antidiurèse inappropriée (nephrogenic syndrome of inappropriate antidiuresis) |
| Score de Prédiction TxGNN | 0.9991 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ethosuximide (traduction non officielle) : « L'éthosuximide supprime l'activité paroxystique de pointes-ondes à trois cycles par seconde associée aux pertes de conscience, fréquente dans les crises d'absence (petit mal). La fréquence des crises épileptiformes est réduite, apparemment par une dépression du cortex moteur et une élévation du seuil du système nerveux central aux stimuli convulsivants. » Texte original en anglais : "Ethosuximide suppresses the paroxysmal three cycle per second spike and wave activity associated with lapses of consciousness which is common in absence (petit mal) seizures. The frequency of epileptiform attacks is reduced, apparently by depression of the motor cortex and elevation of the threshold of the central nervous system to convulsive stimuli." ([DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6), version du 2026-05-25 ; consulté le 2026-11-19). D'après les connaissances générales, l'éthosuximide est un bloqueur des canaux calciques de type T (Cav3.x), agissant principalement sur les neurones thalamiques, ce qui explique son efficacité dans l'épilepsie-absence.

Le NSIAD est causé par des mutations gain de fonction du récepteur V2 de la vasopressine (AVPR2, par exemple R137C/R137L). Ces mutations entraînent une activité constitutive du récepteur et une rétention d'eau indépendante de la vasopressine. Les canaux calciques de type T sont exprimés dans le tissu rénal, mais **aucun lien mécanistique établi** n'existe avec la signalisation constitutive du récepteur V2.

Le score très élevé de TxGNN (0.9991) provient du modèle TxGNN (deep learning) et peut refléter des similarités que le modèle a apprises entre maladies apparentées, et non une preuve biologique. Il ne doit **pas** être interprété comme une preuve d'efficacité. De plus, l'hyponatrémie/SIADH a été rapportée comme effet indésirable de certains anticonvulsivants, ce qui soulève un doute sur la plausibilité de la direction de l'effet. La similarité avec l'indication originale reste à évaluer.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68481191 | ZARONTIN 250 mg/5 ml, sirop | Sirop | ESSENTIAL PHARMA (M) (MALTE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-ethosuximide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZARONTIN 250 mg/5 ml, sirop (code CIS 68481191), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Chez l’adulte :
> · soit en monothérapie,
> · soit en association à un autre traitement antiépileptique:
> o traitement des épilepsies généralisées: absences, crises myocloniques et atoniques.

Source : [ZARONTIN 250 mg/5 ml, sirop — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68481191/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68481191 ; date d'AMM : 1988-07-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ethosuximide-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie, et non texte de la notice) : trouble anxieux, trouble névrotique, trouble dysthymique, maladie rénale, pyo-uretère, maladie hématologique, maladie hépatique, maladie de la vésicule biliaire, lupus érythémateux systémique (y compris pédiatrique), neutropénie, agranulocytose, porphyrie aiguë intermittente.
- **Interactions médicamenteuses** : 92 interactions recensées. Les 20 premières affichées sont toutes de niveau modéré : aprépitant, morphine (y compris liposomale), dronabinol, nabilone, métoclopramide, opium, sibutramine, éthanol, cobicistat, acide folique, déférasirox, prométhazine, lévoleucovorine, leucovorine, fostamatinib, chloroquine, méfloquine, hydroxychloroquine, chlorphéniramine. Les autres interactions n'ont pas été détaillées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication. Aucun lien mécanistique n'est établi, et la direction de l'effet est douteuse, certains antiépileptiques étant associés à l'hyponatrémie/SIADH.
- Les données de sécurité de la notice sont absentes, ce qui bloque le passage à l'évaluation de sécurité.

<!-- review:begin fr-lic-20261106-ethosuximide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'unique AMM française est annulée, et les données de sécurité de la notice sont absentes, ce qui bloque le passage à l'évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ethosuximide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), lacune bloquante.
- Compléter les données sur le mécanisme d'action (DrugBank).
- Mener une revue de littérature préclinique ciblée sur les canaux calciques de type T et la signalisation du récepteur V2 rénal.
- Évaluer la compatibilité des voies d'administration et la similarité avec l'indication originale.
- Réexaminer la pertinence de la prédiction au vu du risque d'hyponatrémie/SIADH associé à certains antiépileptiques.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'unique AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZARONTIN 250 mg/5 ml, sirop est citée | Section sourcée ajoutée | [ZARONTIN 250 mg/5 ml, sirop — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68481191/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

