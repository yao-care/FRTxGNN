---
layout: default
title: Econazole
parent: Prédiction du modèle uniquement (L5)
nav_order: 268
evidence_level: L5
indication_count: 2
monitor_inn: "econazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-12-25
description: "Econazole : nouvelle indication prédite, Infection ectothrix (ectothrix infectious disease) (niveau de preuve L5). Indication d'origine : Aucun texte d'indication n'est disponible dans les AMM compil…"
---

# Econazole
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **2** 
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

## Éconazole : Des mycoses cutanées à dermatophytes à l'infection ectothrix
{: .text-alpha }

## Résumé en Une Phrase

L'éconazole est un antifongique imidazolé à usage local, initialement utilisé pour traiter les mycoses cutanées (pied d'athlète, teigne du corps, candidose cutanée, pityriasis versicolor).
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**infection ectothrix** (infection du cheveu par des dermatophytes), mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Aucun texte d'indication n'est disponible dans les AMM compilées ; la relation enregistrée dans le graphe de connaissances est : pied d'athlète (tinea pedis), teigne du corps, candidose cutanée, pityriasis versicolor |
| Nouvelle Indication Prédite | Infection ectothrix (ectothrix infectious disease) |
| Score de Prédiction TxGNN | 0,9997 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Econazole (traduction non officielle) : « Ecoza mousse topique est un antifongique azolé. […] Le nitrate d'éconazole, un agent antifongique azolé, inhibe l'enzyme 14 alpha-lanostérol déméthylase fongique dépendante du cytochrome P-450. Cette enzyme a pour fonction de convertir le lanostérol en ergostérol. L'accumulation de 14 alpha-méthylstérols est corrélée à la perte consécutive d'ergostérol dans la paroi cellulaire fongique et pourrait être responsable de l'activité fongistatique de l'éconazole. » Texte original en anglais : "Ecoza topical foam is an azole antifungal. […] Econazole nitrate, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. The accumulation of 14 alpha-methyl sterols correlates with the subsequent loss of ergosterol in the fungal cell wall and may be responsible for the fungistatic activity of econazole." ([DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577), version du 2023-12-04 ; consulté le 2026-11-19). D'après les connaissances générales sur la classe, les imidazolés inhibent la lanostérol 14-alpha-déméthylase des champignons et perturbent la synthèse de l'ergostérol. Ce mécanisme n'est pas confirmé par les données fournies.

L'infection ectothrix est une infection dermatophytique du cheveu, où les arthroconidies forment un manchon à l'extérieur de la tige pilaire. Son score de 0.9997 provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Une limite importante : la pénétration d'un traitement local dans le follicule et la tige pilaire est réputée limitée, et les teignes du cuir chevelu nécessitent en général un traitement systémique. Cette limite relève de connaissances générales et n'est pas étayée par les données compilées. La prédiction pour l'infection endothrix (score 0,9997), où le champignon se développe à l'intérieur du cheveu, soulève la même difficulté, en plus marquée.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

L'éconazole est commercialisé en France sous de nombreuses formes. Les données compilées recensent de nombreuses AMM (statut des AMM en France : voir l'Aperçu rapide) ; la liste peut être partielle. Le texte des indications approuvées n'est pas renseigné dans ces enregistrements.

<!-- review:begin fr-lic-20261201s-econazole-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les données compilées recensent au moins 20 AMM (19 valides, 1 annulée) ; » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-econazole-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62326387 | PEVARYL 1 POUR CENT, solution pour application locale en flacon pulvérisateur | Solution pour application | KARO PHARMA (SUEDE) | Active |
| 66614426 | ECONAZOLE BIOGARAN L.P. 150 mg, ovule à libération prolongée | Ovule à libération prolongée | BIOGARAN | Active |
| 64190434 | ECONAZOLE ARROW 1 %, émulsion pour application cutanée | Émulsion pour application | ARROW GENERIQUES | Active |
| 61729741 | MYCOSEDERMYL 1 POUR CENT, crème | Crème | COOPER (ABRÉGÉ DE COOPERATION PHARMACEUTIQUE FRANCAISE) | Active |
| 68956300 | ECONAZOLE ZYDUS L.P. 150 mg, ovule à libération prolongée | Ovule à libération prolongée | ZYDUS FRANCE | Active |
| 68250551 | ECONAZOLE ARROW 1 %, poudre pour application cutanée | Poudre pour application | ARROW GENERIQUES | Active |
| 65435445 | GYNOPURA 1 %, crème pour application locale | Crème | BESINS HEALTHCARE FRANCE | Active |
| 69457211 | ECONAZOLE BIOGARAN 1 %, crème | Crème | BIOGARAN | Active |
| 65910326 | ECONAZOLE TEVA L.P. 150 mg, ovule à libération prolongée | Ovule à libération prolongée | TEVA SANTE | Active |
| 69474118 | ECONAZOLE VIATRIS 1%, solution pour application cutanée | Solution pour application | VIATRIS SANTE | Active |
| 61308938 | ECONAZOLE VIATRIS L.P. 150 mg, ovule à libération prolongée | Ovule à libération prolongée | VIATRIS SANTE | Active |
| 64412162 | ECONAZOLE TEVA SANTE 1 POUR CENT, crème | Crème | TEVA SANTE | Active |
| 60307032 | FONGILEINE 1 POUR CENT, poudre pour application cutanée | Poudre pour application | GIFRER BARBEZAT | Active |
| 66625604 | ECONAZOLE EG 1 %, émulsion pour application cutanée | Émulsion pour application | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 69369042 | ECONAZOLE EG L.P. 150 mg, ovule à libération prolongée | Ovule à libération prolongée | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61685323 | PEVARYL 1 %, crème | Crème | KARO PHARMA (SUEDE) | Active |
| 63220999 | MYLEUGYNE L.P. 150 mg, ovule à libération prolongée | Ovule à libération prolongée | LABORATOIRES IPRAD PHARMA | Active |
| 66395110 | ECONAZOLE ARROW 1 %, solution pour application cutanée | Solution pour application | ARROW GENERIQUES | Active |
| 62098492 | ECONAZOLE ARROW 1 %, crème | Crème | ARROW GENERIQUES | Active |
| 66860082 | MYCOAPAISYL 1 POUR CENT, poudre pour application cutanée | Poudre pour application | P&G HEALTH FRANCE | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-econazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ECONAZOLE VIATRIS L.P. 150 mg, ovule à libération prolongée (code CIS 61308938), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement local des mycoses vulvo-vaginales surinfectées ou non par des bactéries Gram +.

Source : [ECONAZOLE VIATRIS L.P. 150 mg, ovule à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61308938/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61308938 ; date d'AMM : 2004-11-19 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-econazole-1 -->

## Considérations de Sécurité

**Interactions Médicamenteuses** : 41 interactions sont recensées dans la base DDInter, toutes de niveau de gravité non précisé. Parmi les premières : clotrimazole, metformine, oméprazole, rosiglitazone, lansoprazole, lopéramide, glipizide, dexaméthasone, héparine et fluconazole.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5) : aucune étude citée ne porte directement sur l'infection ectothrix. Elle s'explique surtout par la proximité avec les dermatophytoses cutanées, et la pénétration pilaire d'un produit local est incertaine.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (DrugBank)
- Mises en garde et contre-indications issues des notices de l'ANSM
- Études de pénétration de l'éconazole dans le follicule et la tige pilaire
- Recherche d'essais cliniques ou de publications portant sur les teignes ectothrix et endothrix traitées par éconazole
- Évaluation de la compatibilité des voies d'administration (actuellement non évaluée)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577) |
| 2026-12-01 | « 19 valides, 1 annulée » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ECONAZOLE VIATRIS L.P. 150 mg, ovule à libération prolongée est citée | Section sourcée ajoutée | [ECONAZOLE VIATRIS L.P. 150 mg, ovule à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61308938/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

