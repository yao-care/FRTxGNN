---
layout: default
title: Metyrapone
parent: Prédiction du modèle uniquement (L5)
nav_order: 495
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Metyrapone : nouvelle indication prédite, Hyperthermie maligne d'effort (niveau de preuve L5). Indication d'origine : Non renseignée dans les AMM disponibles (usage connu : test diagnosti…"
monitor_inn: "metyrapone"
predicted_indications: ["exercise-induced malignant hyperthermia", "King-Denborough syndrome", "central core myopathy", "moderate multiminicore disease with hand involvement", "congenital multicore myopathy with external ophthalmoplegia", "myopathy, centronuclear", "familial periodic paralysis", "renal tubular acidosis", "malignant hyperthermia of anesthesia"]
---

# Metyrapone
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Métyrapone : De l'usage diagnostique et endocrinien à l'hyperthermie maligne d'effort
{: .text-alpha }

## Résumé en Une Phrase

Le métyrapone est un inhibiteur de la synthèse du cortisol, utilisé comme outil diagnostique de la fonction hypothalamo-hypophysaire et, occasionnellement, dans le traitement du syndrome de Cushing.
Le modèle TxGNN le prédit comme potentiellement efficace pour l'**hyperthermie maligne d'effort**, mais **aucun essai clinique** et **aucune publication** ne soutiennent cette prédiction.
La seule publication identifiée pour l'ensemble des indications prédites concerne la paralysie périodique familiale (rang 8) et date de 1971.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les AMM disponibles (usage connu : test diagnostique de la fonction hypothalamo-hypophysaire, syndrome de Cushing) |
| Nouvelle Indication Prédite | Hyperthermie maligne d'effort |
| Score de Prédiction TxGNN | 0,9995 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Metyrapone (traduction non officielle) : « L'effet pharmacologique de Metopirone consiste à réduire la production de cortisol et de corticostérone en inhibant la réaction de 11-bêta-hydroxylation dans le cortex surrénalien. La suppression du puissant mécanisme de rétrocontrôle inhibiteur exercé par le cortisol entraîne une augmentation de la production d'hormone adrénocorticotrope (ACTH) par l'hypophyse. » Texte original en anglais : "The pharmacological effect of Metopirone is to reduce cortisol and corticosterone production by inhibiting the 11-beta-hydroxylation reaction in the adrenal cortex. Removal of the strong inhibitory feedback mechanism exerted by cortisol results in an increase in adrenocorticotropic hormone (ACTH) production by the pituitary." ([DailyMed: Metopirone (metyrapone) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4046b167-7a46-8f4a-e063-6394a90a147f), version du 2026-05-19 ; consulté le 2026-11-19). Selon les informations pharmacologiques connues, le métyrapone inhibe la 11-bêta-hydroxylase (CYP11B1) et, dans une moindre mesure, CYP11B2, ce qui réduit la synthèse du cortisol.

**Cette prédiction est mécanistiquement peu plausible.** L'hyperthermie maligne est principalement liée à des variants de RYR1 ou CACNA1S, qui provoquent une libération incontrôlée de calcium par le réticulum sarcoplasmique. L'inhibition de la stéroïdogenèse surrénalienne ne cible pas cette voie. Le score élevé provient du modèle TxGNN (apprentissage profond) et reflète très probablement des similarités apprises par le modèle entre maladies apparentées (myopathies, hyperthermie), et non une preuve biologique ou une justification pharmacologique.

Les autres indications prédites (hyperthermie maligne de susceptibilité, syndrome de King-Denborough, myopathies à cores, myopathie centronucléaire, acidose tubulaire rénale) relèvent du même constat : pas de lien mécanistique établi et aucune donnée clinique fournie.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Aucune littérature n'est disponible pour l'indication principale. La seule publication identifiée parmi les indications prédites concerne une autre indication (paralysie périodique familiale) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [4322666](https://pubmed.ncbi.nlm.nih.gov/4322666/) | 1971 | Étude physiologique/clinique de petite taille (type incertain) | J Clin Invest | Chez un patient de 19 ans atteint de paralysie périodique hyperkaliémique, la paralysie a été induite par le chlorure de potassium, la corticotropine et divers glucocorticoïdes, mais pas par les minéralocorticoïdes ni par l'ACTH associée au métyrapone |

Cette publication est ancienne, porte sur un seul patient et n'étudie pas le métyrapone comme traitement. Elle ne soutient pas l'indication principale.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68806037 | METYRAPONE ESTEVE 250 mg, capsule molle | Capsule molle | ESTEVE PHARMACEUTICALS (ESPAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-metyrapone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de METYRAPONE ESTEVE 250 mg, capsule molle (code CIS 68806037), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Test pour le diagnostic du déficit en ACTH et le diagnostic différentiel du syndrome de Cushing ACTH- dépendant.
> Traitement des patients présentant un syndrome de Cushing endogène.

Source : [METYRAPONE ESTEVE 250 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68806037/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68806037 ; date d'AMM : 2015-02-05 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-metyrapone-1 -->

## Cytotoxicité

Le métyrapone n'est pas un médicament antineoplasique cytotoxique conventionnel. Cette section est donc omise.

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : maladie d'Addison, insuffisance surrénalienne (primaire chronique et autres formes), insuffisance surrénalienne cortico-déficiente familiale, hypoplasie surrénalienne congénitale liée à l'X, hypoplasie surrénalienne familiale avec absence de LH hypophysaire, déficit partiel en CYP11A1, hyperplasie congénitale des surrenales, insuffisance corticosurrénalienne.
- **Interactions médicamenteuses** (12 relevées, niveau modéré) :
  - Œstrogènes : éthinylestradiol, estradiol (y compris topique), œstrogènes conjugués (y compris topiques), mestranol, œstrogènes estérifiés, sulfate d'estrone (y compris topique).
  - Cyproheptadine.
  - Cibles pharmacologiques : CYP11B1 et CYP11B2.

Les mises en garde et contre-indications issues de la notice ANSM ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, et sans lien mécanistique plausible avec la physiopathologie de l'hyperthermie maligne (RYR1).
- Les données de sécurité de la notice sont absentes.

<!-- review:begin fr-lic-20261106-metyrapone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le produit n'a plus d'AMM valide en France, et les données de sécurité de la notice sont absentes. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-metyrapone-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir et analyser la notice ANSM (mises en garde, contre-indications), un manque bloquant pour toute étape de sécurité.
- Compléter les données sur le mécanisme d'action via DrugBank.
- Démontrer un lien biologique entre l'inhibition de CYP11B1 et la voie RYR1/calcium, par exemple par des études précliniques.
- Réexaminer les autres indications prédites ; la paralysie périodique familiale (L4) est la seule disposant d'un signal bibliographique, mais indirect et ancien.
- Clarifier le statut réglementaire et la disponibilité d'autres spécialités à base de métyrapone.

<!-- review:begin fr-lic-20261106-metyrapone-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire (AMM annulée) et la disponibilité d'autres spécialités à base de métyrapone. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-metyrapone-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « e produit n'a plus d'AMM valide en France, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Metopirone (metyrapone) prescribing information, ESTEVE PHARMACEUTICALS, S.A.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4046b167-7a46-8f4a-e063-6394a90a147f) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de METYRAPONE ESTEVE 250 mg, capsule molle est citée | Section sourcée ajoutée | [METYRAPONE ESTEVE 250 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68806037/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

