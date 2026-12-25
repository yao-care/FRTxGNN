---
layout: default
title: Methoxsalen
parent: Prédiction du modèle uniquement (L5)
nav_order: 488
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Methoxsalen : nouvelle indication prédite, Réticulose pagétoïde localisée (niveau de preuve L5). Indication d'origine : Lymphome cutané primitif à cellules T (non hodgkinien)"
monitor_inn: "methoxsalen"
predicted_indications: ["localized pagetoid reticulosis", "neoplasm of mature B-cells", "small intestinal Burkitt lymphoma", "thyroid gland mucosa-associated lymphoid tissue lymphoma", "small intestinal mucosa-associated lymphoid tissue lymphoma", "breast mucosa-associated lymphoid tissue lymphoma", "tonsillar lymphoma", "vulvar inverted follicular keratosis"]
---

# Methoxsalen
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Méthoxsalène : Du Lymphome Cutané à Cellules T à la Réticulose Pagétoïde Localisée
{: .text-alpha }

## Résumé en Une Phrase

Le méthoxsalène (associé aux UVA, ou PUVA) est utilisé à l'origine pour le traitement du lymphome cutané primitif à cellules T et du vitiligo.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **réticulose pagétoïde localisée** (maladie de Woringer-Kolopp), mais **aucun essai clinique** ni **aucune publication** spécifique ne soutient actuellement cette prédiction.
Cette indication appartient au même spectre que l'indication d'origine : il s'agit donc davantage d'une extension naturelle que d'un véritable repositionnement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Lymphome cutané primitif à cellules T (non hodgkinien) ; vitiligo |
| Nouvelle Indication Prédite | Réticulose pagétoïde localisée |
| Score de Prédiction TxGNN | 0,9997 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Methoxsalen est (traduction non officielle) : « Inhibiteur de l'ADN ». Texte original en anglais : "DNA inhibitor" ([ChEMBL CHEMBL416 (methoxsalen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des connaissances générales, le méthoxsalène est un psoralène photosensibilisant : sous activation par les UVA, il se lie à l'ADN, forme des liaisons croisées et induit l'apoptose des lymphocytes T malins. Il est utilisé en PUVA ou en photophérèse extracorporelle.

La réticulose pagétoïde localisée est une variante indolente et épidermotrope du mycosis fongoïde, c'est-à-dire un lymphome cutané à cellules T. Le lien biologique avec l'indication d'origine est donc solide, puisque la maladie touche les mêmes cellules et la même localisation cutanée, accessible à la lumière UVA.

Il faut toutefois rester prudent : aucune étude n'a été fournie pour cette maladie précise. Le score élevé est une prédiction, et les preuves sont indirectes (extrapolées de l'indication cutanée d'origine).

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la réticulose pagétoïde localisée.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [23074497](https://pubmed.ncbi.nlm.nih.gov/23074497/) | 2006 | Revue (évaluation des technologies de santé) | Ontario Health Technology Assessment Series | Évaluation de l'efficacité, de la sécurité et du rapport coût-efficacité de la photophérèse extracorporelle dans le lymphome cutané à cellules T érythrodermique réfractaire et la maladie du greffon contre l'hôte chronique |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67527650 | MELADININE 0,75 POUR CENT, solution pour application locale | Solution pour application | MITEM PHARMA | Active |
| 60914559 | MELADININE 0,1 POUR CENT, solution pour application locale | Solution pour application | MITEM PHARMA | Active |
| 65406290 | METHOXSALENE MACOPHARMA 20 microgrammes/mL, solution pour la modification de la fraction… | Solution | MACO PHARMA | Active |
| 63866137 | UVADEX 20 microgrammes/ml, solution pour la modification de la fraction sanguine | Solution | THERAKOS EUROPE LIMITED (IRLANDE) | Active |
| 69898864 | MELADININE 10 mg, comprimé | Comprimé | MITEM PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-methoxsalen-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MELADININE 0,1 POUR CENT, solution pour application locale (code CIS 60914559), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Dans le cadre de la photochimiothérapie :
> Psoriasis, vitiligo, mycosis fongoïde, lymphomes T cutanés, lichen plan, pelade décalvante, photodermatoses, mastocytose cutané, dermatite atopique.

Source : [MELADININE 0,1 POUR CENT, solution pour application locale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60914559/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60914559 ; date d'AMM : 1995-03-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-methoxsalen-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Photosensibilisant (psoralène) utilisé en photochimiothérapie, activé par les UVA ; ne relève pas d'un cytotoxique conventionnel |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Examen cutané et ophtalmologique, fonction hépatique ; autres paramètres selon la notice |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

---

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : photosensibilité et réponse photoparoxystique ; porphyries (dont porphyrie cutanée tardive, porphyrie variégate, protoporphyrie érythropoïétique) ; maladies du foie et de la vésicule biliaire ; lupus érythémateux systémique ; mélanome et carcinomes cutanés (basocellulaire, épidermoïde, des glandes sudoripares, sébacé) ; xeroderma pigmentosum ; albinisme, syndrome de Waardenburg, piébaldisme, syndrome de Griscelli ; troubles de la biogenèse des peroxysomes.
- **Interactions Médicamenteuses** : 126 interactions répertoriées, dont les premières sont de niveau modéré. Principales : tétracyclines (doxycycline, tétracycline, minocycline, y compris topiques), sulfamides hypoglycémiants (chlorpropamide, glimépiride, glipizide, glibenclamide, tolbutamide, tolazamide, acétohexamide), sulfasalazine, fluoroquinolones (lévofloxacine), prométhazine, AINS (ibuprofène, flurbiprofène) et alosétron. Plusieurs de ces médicaments sont eux-mêmes photosensibilisants.
- **Risque général** : le PUVA comporte un risque photocarcinogène, ce qui pèse contre son usage dans des lésions bénignes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction est biologiquement plausible, car la maladie est une variante du lymphome cutané à cellules T déjà visé par le méthoxsalène. Elle repose toutefois uniquement sur le modèle (niveau L4), sans essai ni publication spécifique. Les autres prédictions (lymphomes B, MALT, de Burkitt, lésion bénigne vulvaire) ne sont pas soutenues mécanistiquement, notamment du fait de l'impossibilité d'activer le médicament par UVA dans les tissus profonds.

<!-- review:begin fr-lic-20261201s-methoxsalen-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Elle repose toutefois uniquement sur le modèle (niveau L4), sans essai ni publication spécifique, alors que le médicament est commercialisé en France (5 AMM valides sur 5). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-methoxsalen-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Une recherche bibliographique ciblée sur la réticulose pagétoïde localisée et le PUVA (séries de cas, revues)
- Les données sur le mécanisme d'action (DrugBank)
- Le texte de la notice de l'ANSM (mises en garde, contre-indications), bloquant pour l'évaluation de sécurité
- Un plan de surveillance du risque de cancers cutanés et de photosensibilité, ainsi qu'une revue des interactions médicamenteuses

<!-- review:begin fr-lic-20261106-methoxsalen-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le texte de la notice de l'ANSM (mises en garde, contre-indications), bloquant pour l'évaluation de sécurité / La clarification des indications autorisées pour les AMM annulées et de l'existence d'une présentation disponible en France » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-methoxsalen-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « La clarification des indications autorisées pour les AMM annulées et de l'existence d'une présentation disponible en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL416 (methoxsalen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416) |
| 2026-12-01 | « commercialisé, 5 AMM valides sur 5 » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MELADININE 0,1 POUR CENT, solution pour application locale est citée | Section sourcée ajoutée | [MELADININE 0,1 POUR CENT, solution pour application locale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60914559/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

