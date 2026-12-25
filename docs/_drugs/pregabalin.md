---
layout: default
title: Pregabalin
parent: Prédiction du modèle uniquement (L5)
nav_order: 627
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "pregabalin"
predicted_indications: ["tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "inclusion body myositis", "migraine disorder", "migraine with brainstem aura"]
description: "Pregabalin : nouvelle indication prédite, Tendinitis (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Pregabalin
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

## Pregabalin: Tendinitis
{: .text-alpha }

## Résumé en Une Phrase

Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **tendinite**, mais **aucun essai clinique** et **aucune publication directement pertinente** ne soutiennent actuellement cette direction.
La prédiction repose donc uniquement sur le modèle (les articles retrouvés concernent surtout l'analgésie après chirurgie de l'épaule, des cas de compression nerveuse et un effet indésirable d'un antibiotique).

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Tendinitis |
| Score de Prédiction TxGNN | 0.9971 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Pregabalin (traduction non officielle) : « La prégabaline se lie avec une forte affinité au site alpha 2 ‑delta (une sous-unité auxiliaire des canaux calciques voltage‑dépendants) dans les tissus du système nerveux central. Bien que le mécanisme d'action de la prégabaline n'ait pas été entièrement élucidé, les résultats obtenus chez des souris génétiquement modifiées et avec des composés structurellement apparentés à la prégabaline (tels que la gabapentine) suggèrent que la liaison à la sous-unité alpha 2 ‑delta pourrait être impliquée dans les effets anti‑nociceptifs et antiépileptiques de la prégabaline chez l'animal. » Texte original en anglais : "Pregabalin binds with high affinity to the alpha 2 ‑delta site (an auxiliary subunit of voltage‑gated calcium channels) in central nervous system tissues. Although the mechanism of action of pregabalin has not been fully elucidated, results with genetically modified mice and with compounds structurally related to pregabalin (such as gabapentin) suggest that binding to the alpha 2 ‑delta subunit may be involved in pregabalin’s anti‑nociceptive and antiseizure effects in animals." ([DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd), version du 2026-03-12 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques générales, la prégabaline se fixe sur la sous-unité alpha-2-delta des canaux calciques voltage-dépendants et réduit la libération de neurotransmetteurs excitateurs. Cela peut atténuer les composantes neuropathiques et la sensibilisation centrale des douleurs musculo-squelettiques chroniques.

Ses indications d'origine (fibromyalgie, syndrome myofascial, névralgie post-zostérienne) sont des douleurs chroniques où cette modulation joue un rôle. La tendinite est une douleur musculo-squelettique ; un bénéfice symptomatique est donc concevable.

Le lien reste toutefois **indirect** : la littérature retrouvée ne traite ni l'inflammation tendineuse ni le traitement des tendinopathies. Le score très élevé du modèle est une prédiction et n'est pas étayé par des preuves cliniques directes.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement pour la tendinite.

---

## Preuves de la Littérature

Aucune de ces publications ne porte sur le traitement de la tendinite par la prégabaline. Les plus proches :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [34052386](https://pubmed.ncbi.nlm.nih.gov/34052386/) | 2022 | ECR | Arthroscopy | Après réparation arthroscopique de la coiffe des rotateurs, la prégabaline orale a donné des scores de douleur postopératoire équivalents à ceux d'un bloc interscalénique (analgésie périopératoire, pas tendinite) |
| [32839073](https://pubmed.ncbi.nlm.nih.gov/32839073/) | 2021 | Cohorte rétrospective | J Orthop Sci | Évaluation de l'effet analgésique et d'épargne des opioïdes de la prégabaline après chirurgie de la coiffe des rotateurs |
| [41017607](https://pubmed.ncbi.nlm.nih.gov/41017607/) | 2025 | Cas / revue | Praxis | Handicap associé aux fluoroquinolones après ciprofloxacine (atteintes tendineuses parmi les effets indésirables) |
| [37051935](https://pubmed.ncbi.nlm.nih.gov/37051935/) | 2023 | Cas clinique | Pain Pract | Atteinte du nerf cutané fémoral postérieur après un marathon, liée à une tendinite des ischio-jambiers |
| [40818536](https://pubmed.ncbi.nlm.nih.gov/40818536/) | 2025 | Éditorial | Arthroscopy | Syndrome du piriforme et traitement par neurolyse du nerf sciatique |

Une étude préclinique chez le rat sur un extrait végétal (PMID 39703364) a aussi été retrouvée ; elle n'est pas pertinente.

---

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné. Cinq exemples :

<!-- review:begin fr-lic-20261106-pregabalin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM sont annulées. Le texte d'indication approuvée n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pregabalin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66368704 | PREGABALINE EVOLUGEN PHARMA 50 mg, gélule | Gélule | EVOLUPHARM | Active |
| 63595091 | PREGABALINE HCS 100 mg, gélule | Gélule | HCS (BELGIQUE) | Active |
| 67326252 | PREGABALINE SANDOZ 50 mg, gélule | Gélule | SANDOZ (AUTRICHE) | Active |
| 64748031 | PREGABALINE EG LABO 25 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61031964 | PREGABALINE ARROW 100 mg, gélule | Gélule | ARROW GENERIQUES | Active |
| 62285549 | PREGABALINE BIOGARAN 75 mg, gélule | Gélule | BIOGARAN | Active |
| 69208950 | PREGABALINE SANDOZ 150 mg, gélule | Gélule | SANDOZ (AUTRICHE) | Active |
| 68374652 | PREGABALINE EG LABO 150 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66862998 | PREGABALINE UPSA 150 mg, gélule | Gélule | UPSA | Active |
| 69451945 | PREGABALINE UPSA 50 mg, gélule | Gélule | UPSA | Active |
| 69967100 | PREGABALINE ZENTIVA 50 mg, gélule | Gélule | ZENTIVA (REPUBLIQUE TCHEQUE) | Active |
| 66664062 | PREGABALINE VIATRIS PHARMA 300 mg, gélule | Gélule | VIATRIS HEALTHCARE (IRLANDE) | Active |
| 63096099 | LYRICA 75 mg, gélule | Gélule | UPJOHN (PAYS-BAS) | Active |
| 62303075 | PREGABALINE ACCORD 100 mg, gélule | Gélule | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 61236257 | PREGABALINE EVOLUGEN PHARMA 150 mg, gélule | Gélule | EVOLUPHARM | Active |
| 63897481 | PREGABALINE BIOGARAN 25 mg, gélule | Gélule | BIOGARAN | Active |
| 66220723 | PREGABALINE VIATRIS PHARMA 75 mg, gélule | Gélule | VIATRIS HEALTHCARE (IRLANDE) | Active |
| 60165394 | PREGABALINE CRISTERS PHARMA 25 mg, gélule | Gélule | SUN PHARMA FRANCE | Active |
| 60658330 | PREGABALINE ACCORD 300 mg, gélule | Gélule | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 69277601 | PREGABALINE CRISTERS PHARMA 200 mg, gélule | Gélule | SUN PHARMA FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-pregabalin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PREGABALINE CRISTERS PHARMA 25 mg, gélule (code CIS 60165394), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Douleurs neuropathiques
> La prégabaline est indiquée dans le traitement des douleurs neuropathiques périphériques et centrales chez l'adulte.
> Epilepsie
> La prégabaline est indiquée chez l'adulte en association dans le traitement des crises épileptiques partielles avec ou sans généralisation secondaire.

Source : [PREGABALINE CRISTERS PHARMA 25 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60165394/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60165394 ; date d'AMM : 2015-09-07 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pregabalin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : trouble anxieux, trouble névrotique, trouble dysthymique, thrombocytopénie, angio-œdème (acquis, héréditaire, induit par les bloqueurs du système rénine-angiotensine, non histaminique), myopathie, maladie musculaire, maladie du muscle squelettique, paralysie périodique familiale, rhabdomyolyse, fasciite nodulaire, insuffisance rénale, bloc auriculo-ventriculaire.
  - À noter : le trouble anxieux figure à la fois comme indication d'origine et comme contre-indication dans le graphe, une incohérence à vérifier.
  - La présence de maladies musculaires et de la rhabdomyolyse est à considérer pour des indications musculo-squelettiques.
- **Interactions médicamenteuses** : 183 interactions recensées. Parmi les principales :
  - **Majeures** : morphine, morphine liposomale
  - **Modérées** : pioglitazone, rosiglitazone, troglitazone, difénoxine, diphénoxylate, dronabinol, nabilone, métoclopramide, opium, sibutramine

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Aucun essai clinique ni publication directe ne soutient l'usage dans la tendinite (niveau L4). Le score de 0,9971 est une prédiction seule.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice officielle (mises en garde, contre-indications) auprès de l'ANSM
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Confirmer le statut réglementaire actuel de la prégabaline en France
- Mener des études précliniques ou cliniques spécifiques à la tendinopathie
- Évaluer le risque lié aux atteintes musculaires et aux interactions avec les opioïdes

**Autres indications prédites (pour information) :**

| Indication | Score TxGNN | Niveau de preuve | Recommandation | Remarque |
|------|------|------|------|------|
| Migraine | 0,9947 | L2 | Question de recherche | Petits ECR pédiatriques (prégabaline vs propranolol et valproate) ; l'essai de phase 3 chez l'adulte (NCT00447369) a été retiré sans données |
| Migraine avec aura du tronc cérébral | 0,9943 | L5 | Hold | Données précliniques sur la dépression corticale envahissante |
| Myosite par fibrose | 0,9971 | L5 | Hold | Prédiction seule |
| Myosite granulomateuse idiopathique | 0,9971 | L5 | Hold | Prédiction seule |
| Myosite à inclusions | 0,9952 | L5 | Hold | Prédiction seule |

La migraine est l'indication prédite la mieux étayée (L2). Elle mérite une évaluation distincte.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 20 AMM sont annulées » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PREGABALINE CRISTERS PHARMA 25 mg, gélule est citée | Section sourcée ajoutée | [PREGABALINE CRISTERS PHARMA 25 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60165394/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

