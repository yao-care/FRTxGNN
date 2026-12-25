---
layout: default
title: Morphine
parent: Prédiction du modèle uniquement (L5)
nav_order: 516
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "MORPHINE"
predicted_indications: ["myofascial pain syndrome", "manic bipolar affective disorder", "Tourette syndrome", "restless legs syndrome", "attention deficit hyperactivity disorder, inattentive type", "migraine disorder", "trichotillomania", "methemoglobinemia", "migraine with brainstem aura", "specific developmental disorder"]
description: "Morphine : nouvelle indication prédite, Syndrome myofascial douloureux (myofascial pain syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Morphine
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

## Morphine: Syndrome myofascial douloureux (myofascial pain syndrome)
{: .text-alpha }

## Résumé en Une Phrase

La morphine est un analgésique opioïde dont les AMM recensées en France comprennent plusieurs formes, notamment des comprimés enrobés à libération prolongée (MOSCONTIN).
Le modèle TxGNN prédit qu'elle pourrait être utile pour le **syndrome myofascial douloureux (myofascial pain syndrome)**, mais aucun essai clinique n'est enregistré et aucune des **10 publications** retrouvées n'étudie directement la morphine dans cette maladie : le niveau de preuve est **L5**.

<!-- review:begin fr-lic-20261201p-morphine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « commercialisé en France sous forme de comprimés enrobés à libération prolongée (MOSCONTIN). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-morphine-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome myofascial douloureux (myofascial pain syndrome) |
| Score de Prédiction TxGNN | 0.9975 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Morphine (traduction non officielle) : « La morphine est un agoniste opioïde complet, relativement sélectif du récepteur opioïde mu, bien qu'elle puisse se lier à d'autres récepteurs opioïdes à des doses plus élevées. La principale action thérapeutique de la morphine est l'analgésie. Comme pour tous les agonistes opioïdes complets, il n'existe pas d'effet plafond pour l'analgésie avec la morphine. » Texte original en anglais : "Morphine is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of morphine is analgesia. Like all full opioid agonists, there is no ceiling effect for analgesia with morphine." ([DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698), version du 2026-08-14 ; consulté le 2026-11-19). D'après les connaissances générales, la morphine agit comme agoniste des récepteurs opioïdes mu et module la transmission de la douleur.

Ce mécanisme pourrait en théorie intéresser les douleurs musculo-squelettiques chroniques. Toutefois, la littérature retrouvée est indirecte : analgésie périopératoire, douleurs orofaciales, infiltration associée à la dexmédétomidine, programmes d'étirements. Aucune étude ne démontre l'efficacité de la morphine dans le syndrome myofascial douloureux, et l'usage prolongé des opioïdes est généralement déconseillé dans cette affection. La prédiction reste donc une hypothèse de recherche.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune de ces publications ne teste la morphine dans le syndrome myofascial douloureux.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [41664327](https://pubmed.ncbi.nlm.nih.gov/41664327/) | 2026 | ECR | Asian Spine Journal | Dexmédétomidine + morphine versus ropivacaïne seule en infiltration myofasciale lors d'une fusion rachidienne : douleur postopératoire, et non syndrome myofascial |
| [35066974](https://pubmed.ncbi.nlm.nih.gov/35066974/) | 2022 | Cohorte rétrospective | Pain Practice | Programme d'étirements structuré chez des patients souffrant de « douleur héritée » : résolution de la douleur myofasciale et consommation d'opioïdes |
| [39793344](https://pubmed.ncbi.nlm.nih.gov/39793344/) | 2025 | ECR | Eur J Obstet Gynecol Reprod Biol | Bloc du nerf pudendal lors d'injections de toxine botulinique pour douleur pelvienne myofasciale ; médicament étudié différent |
| [21419546](https://pubmed.ncbi.nlm.nih.gov/21419546/) | 2011 | Revue | J Oral Maxillofac Surg | Opioïdes au long cours dans le dysfonctionnement de l'articulation temporo-mandibulaire : données insuffisantes pour soutenir ou réfuter |
| [16967674](https://pubmed.ncbi.nlm.nih.gov/16967674/) | 2006 | Revue | J Calif Dent Assoc | Médicaments oraux, perfusions et injections pour le diagnostic différentiel des douleurs orofaciales |
| [16713811](https://pubmed.ncbi.nlm.nih.gov/16713811/) | 2006 | Revue | J Oral Maxillofac Surg | Arthrocentèse de l'articulation temporo-mandibulaire suivie de morphine intra-articulaire |
| [17870625](https://pubmed.ncbi.nlm.nih.gov/17870625/) | 2008 | Étude comparative | Eur J Pain | Analgésie péridurale versus cryoanalgésie intercostale après thoracotomie |
| [21691691](https://pubmed.ncbi.nlm.nih.gov/21691691/) | 2011 | Série de cas | Rev Assoc Med Bras | Prise en charge de 56 patients avec syndrome douloureux post-chirurgie du dos |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60576901 | MOSCONTIN 60 mg, comprimé enrobé à libération prolongée | Comprimé enrobé à libération prolongée | MUNDIPHARMA | Active |
| 60874417 | MOSCONTIN 100 mg, comprimé enrobé à libération prolongée | Comprimé enrobé à libération prolongée | MUNDIPHARMA | Active |
| 66828412 | MOSCONTIN 10 mg, comprimé enrobé à libération prolongée | Comprimé enrobé à libération prolongée | MUNDIPHARMA | Active |
| 66799334 | MOSCONTIN 30 mg, comprimé enrobé à libération prolongée | Comprimé enrobé à libération prolongée | MUNDIPHARMA | Active |
| 60328261 | ACTISKENAN 5 mg, comprimé orodispersible | Comprimé orodispersible | ETHYPHARM | Active |
| 60651453 | MORPHINE (SULFATE) LAVOISIER 1 mg/ml, solution injectable | Solution injectable | LABORATOIRES CHAIX ET DU MARAIS | Active |
| 60696651 | SKENAN L.P. 200 mg, microgranules à libération prolongée en gélule | Microgranule à libération prolongée en gélule | ETHYPHARM | Active |
| 60765898 | ACTISKENAN 2,5 mg, comprimé orodispersible | Comprimé orodispersible | ETHYPHARM | Active |
| 60907447 | SEVREDOL 10 mg, comprimé pelliculé | Comprimé pelliculé | MUNDIPHARMA | Active |
| 61227030 | SKENAN L.P. 10 mg, microgranules à libération prolongée en gélule | Microgranule à libération prolongée en gélule | ETHYPHARM | Active |
| 61454213 | MORPHINE (SULFATE) LAVOISIER 50 mg/ml, solution injectable | Solution injectable | LABORATOIRES CHAIX ET DU MARAIS | Active |
| 62417470 | ACTISKENAN 5 mg, gélule | Gélule | ETHYPHARM | Active |
| 62469549 | ACTISKENAN 1 mg, comprimé orodispersible | Comprimé orodispersible | ETHYPHARM | Active |
| 62820286 | ACTISKENAN 30 mg, gélule | Gélule | ETHYPHARM | Active |
| 63175461 | SKENAN L.P. 60 mg, microgranules à libération prolongée en gélule | Microgranule à libération prolongée en gélule | ETHYPHARM | Active |
| 63454500 | ACTISKENAN 10 mg, comprimé orodispersible | Comprimé orodispersible | ETHYPHARM | Active |
| 63594630 | ACTISKENAN 20 mg, comprimé orodispersible | Comprimé orodispersible | ETHYPHARM | Active |
| 64288864 | ACTISKENAN 10 mg, gélule | Gélule | ETHYPHARM | Active |
| 64373026 | ACTISKENAN 30 mg, comprimé orodispersible | Comprimé orodispersible | ETHYPHARM | Active |
| 65036909 | ORAMORPH 10 mg/5 ml, solution buvable en récipient unidose | Solution buvable | MOLTENI & ALITTI | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-morphine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ACTISKENAN 5 mg, comprimé orodispersible (code CIS 60328261), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Douleurs sévères qui ne peuvent être correctement traitées que par des opioïdes.

Source : [ACTISKENAN 5 mg, comprimé orodispersible — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60328261/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60328261 ; date d'AMM : 2021-07-21 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-morphine-1 -->

## Considérations de Sécurité

- **Contre-indications relevées dans les données compilées** (hors texte de notice) : hypertension, hypotension orthostatique, syndrome du QT long, torsades de pointes, insuffisance hépatique, épilepsie, bronchopneumopathie chronique obstructive, ulcère gastrique, maladie rénale, pancréatite, maladie de la vésicule biliaire, hypothyroïdie, troubles psychotiques et mentaux, carence en potassium.
- **Interactions médicamenteuses** : 100 interactions recensées. Les interactions majeures incluent le fentanyl, la dihydrocodéine, la codéine, le tramadol, le butalbital, l'éthanol, l'alprazolam et la dichloralphénazone (risque cumulatif de dépression respiratoire et du système nerveux central). Des interactions modérées existent, par exemple avec la chlorphénamine, la nifédipine, l'hydrochlorothiazide, la cétirizine et la metformine.

Veuillez consulter la notice pour les mises en garde officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Cette prédiction repose uniquement sur le modèle : aucun essai clinique n'existe et aucune publication ne teste la morphine dans le syndrome myofascial douloureux (niveau L5). L'usage prolongé des opioïdes est de plus déconseillé dans cette affection, avec un risque de dépendance et de tolérance.

**Pour avancer, les éléments suivants sont nécessaires :**
- Études cliniques dédiées évaluant la morphine dans le syndrome myofascial douloureux
- Données détaillées sur le mécanisme d'action
- Informations de sécurité issues de la notice (mises en garde et contre-indications)
- Évaluation du rapport bénéfice/risque face aux alternatives non opioïdes

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698) |
| 2026-12-01 | « commercialisé sous forme de comprimés LP (MOSCONTIN) » → plusieurs formes, dont MOSCONTIN | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ACTISKENAN 5 mg, comprimé orodispersible est citée | Section sourcée ajoutée | [ACTISKENAN 5 mg, comprimé orodispersible — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60328261/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

