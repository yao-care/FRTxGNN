---
layout: default
title: Olmesartan
parent: Prédiction du modèle uniquement (L5)
nav_order: 557
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
description: "Olmesartan : nouvelle indication prédite, Angor de Prinzmetal (Prinzmetal angina) (niveau de preuve L5). En France, AMM dans la BDPM : 20 (valides : 20)"
---

# Olmesartan
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **10** 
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

## Olmesartan: Angor de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Résumé en Une Phrase

L'olmésartan est un antagoniste des récepteurs de l'angiotensine II (type AT1), commercialisé en France sous plusieurs noms (Alteis, Olmetec, Coolmetec, Axeler, Sevikar). Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**angor de Prinzmetal**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette prédiction. Parmi les autres pistes prédites, la **migraine** est la mieux documentée (3 publications, dont une revue systématique).

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Angor de Prinzmetal (Prinzmetal angina) |
| Score de Prédiction TxGNN | 0.9984 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 20 sur 20) |
| Nombre d'AMM | 20 (valides : 20) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Olmesartan (traduction non officielle) : « L'angiotensine II est formée à partir de l'angiotensine I au cours d'une réaction catalysée par l'enzyme de conversion de l'angiotensine (ECA, kininase II). L'angiotensine II est le principal agent presseur du système rénine-angiotensine, ses effets comprenant une vasoconstriction, une stimulation de la synthèse et de la libération d'aldostérone, une stimulation cardiaque et une réabsorption rénale du sodium. […] L'olmésartan bloque les effets vasoconstricteurs de l'angiotensine II en bloquant sélectivement la liaison de l'angiotensine II au récepteur AT 1 du muscle lisse vasculaire. » Texte original en anglais : "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df), version du 2025-09-23 ; consulté le 2026-12-01). Sur la base des informations connues, l'olmésartan est un antagoniste des récepteurs AT1 de l'angiotensine II, classe utilisée dans le traitement de l'hypertension. Il pourrait être mécanistiquement applicable à des maladies où le tonus vasculaire joue un rôle.

Pour l'angor de Prinzmetal, l'angiotensine II contribue à la vasoconstriction et pourrait influencer le vasospasme coronarien. Ce raisonnement reste toutefois **spéculatif** : les inhibiteurs calciques et les dérivés nitrés restent la référence, et aucune donnée clinique n'a été fournie.

Plusieurs autres prédictions à score élevé (hypotrichose, alopécie, alopécie areata) n'ont aucun lien mécanistique identifié avec le blocage AT1. Leur score élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

### Autres pistes prédites

| Maladie | Score TxGNN | Niveau de preuve | Données disponibles |
|------|------|------|------|
| Migraine | 0,9964 | L3 | 3 publications (2 études de 2006 chez des patients hypertendus, 1 revue systématique de 2019 sur IEC/ARA II) |
| Hypertension pulmonaire | 0,9961 | L4 | 3 études précliniques chez le rongeur ; 1 essai COVID-19 non pertinent |
| Glaucome à angle ouvert | 0,9940 | L5 | 1 revue générale, soutien indirect uniquement |
| Alopécie, hypotrichose, alopécie areata, hypotrichose congénitale avec milia, migraine avec aura du tronc cérébral, cardiopathie cyphoscoliotique | 0,9947 à 0,9957 | L5 | Aucune |

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est actuellement enregistré pour l'angor de Prinzmetal.

*(Pour information : le seul essai identifié dans l'ensemble des prédictions, NCT04330300, est un essai de phase 4 sur les IEC/ARA II dans la COVID-19, suspendu et sans rapport avec l'angor de Prinzmetal.)*

---

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement pour l'angor de Prinzmetal.

Pour la piste la plus documentée (migraine) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31515634](https://pubmed.ncbi.nlm.nih.gov/31515634/) | 2019 | Revue systématique | Current Pain and Headache Reports | Efficacité des IEC et ARA II dans la prévention de la migraine épisodique chez l'adulte ; vise à identifier les lacunes de recherche |
| [16618270](https://pubmed.ncbi.nlm.nih.gov/16618270/) | 2006 | Étude clinique | Headache | Effets de l'olmésartan sur la fréquence et la sévérité des migraines chez des patients hypertendus ou préhypertendus (plan d'étude non confirmé) |
| [16942482](https://pubmed.ncbi.nlm.nih.gov/16942482/) | 2006 | Commentaire | Headache | Commentaire sur l'olmésartan, la migraine et la pression artérielle |

---

## Informations de Marché en France

Le texte d'indication n'est pas renseigné.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62597926 | ALTEIS 10 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 67258011 | OLMETEC 20 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 64220863 | ALTEIS 40 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 66152197 | OLMETEC 40 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 68573412 | OLMETEC 10 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 67581317 | ALTEIS 20 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 66793356 | ALTEISDUO 40 mg/25 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 67169242 | ALTEISDUO 40 mg/12,5 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 64476446 | AXELER 20 mg/5 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 61385500 | COOLMETEC 40 mg/25 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 65190921 | COOLMETEC 40 mg/12,5 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 63791663 | ALTEISDUO 20 mg/12,5 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 64127633 | SEVIKAR 40 mg/5 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 66838901 | COOLMETEC 20 mg/12,5 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 64380145 | AXELER 40 mg/5 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 61048216 | ALTEISDUO 20 mg/25 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 65107402 | AXELER 40 mg/10 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 67023718 | SEVIKAR 20 mg/5 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 64954736 | SEVIKAR 40 mg/10 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |
| 61687655 | COOLMETEC 20 mg/25 mg, comprimé pelliculé | Comprimé pelliculé | DAIICHI SANKYO FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-olmesartan-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ALTEIS 10 mg, comprimé pelliculé (code CIS 62597926), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de l'hypertension artérielle essentielle chez l’adulte.
> Traitement de l’hypertension artérielle chez les enfants et adolescents âgés de 6 à moins de 18 ans.

Source : [ALTEIS 10 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62597926/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62597926 ; date d'AMM : 2003-10-29 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-olmesartan-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 94 interactions recensées. Les plus importantes :
  - **Majeures** : chlorure de potassium, bicarbonate de potassium (risque d'hyperkaliémie).
  - **Modérées** : hydrocortisone, éluxadoline, exénatide, polyéthylène glycol avec électrolytes, et de nombreuses formes d'insuline (humaine, asparte, dégludec, détémir, glargine, glulisine, lispro, etc.).

Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour l'angor de Prinzmetal repose uniquement sur le modèle (L5), sans essai ni publication, et les traitements actuels (inhibiteurs calciques, dérivés nitrés) restent la référence.
- Le médicament est commercialisé en France (20 AMM valides sur 20), mais les mises en garde et contre-indications ne sont pas disponibles, ce qui empêche l'étape de criblage de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde, contre-indications, indications) : lacune bloquante.
- Obtenir les données sur le mécanisme d'action depuis DrugBank.
- Rechercher des données précliniques ou cliniques sur l'olmésartan dans le vasospasme coronarien.
- Piste alternative à approfondir : la **migraine** (L3). Analyser en détail les études de 2006 et la revue de 2019, en tenant compte du biais lié à la baisse de la pression artérielle. Le candésartan dispose d'un meilleur soutien par essais randomisés dans cette classe.
- Clarifier le statut réglementaire actuel.

<!-- review:begin fr-lic-20261106-olmesartan-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire actuel (raisons de l'annulation des AMM et disponibilité éventuelle de génériques). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-olmesartan-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (raisons de l'annulation des AMM et disponibilité éventuelle de génériques) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ALTEIS 10 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [ALTEIS 10 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62597926/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

