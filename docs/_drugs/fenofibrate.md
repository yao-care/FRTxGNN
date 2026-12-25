---
layout: default
title: Fenofibrate
parent: Prédiction du modèle uniquement (L5)
nav_order: 320
evidence_level: L5
indication_count: 1
monitor_inn: "fenofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-25
description: "Fenofibrate : nouvelle indication prédite, Déficience en protéine de transfert des esters de cholestérol (cholesterol-ester transfer protein deficiency) (niveau de preuve L5). Indication d'origine : …"
---

# Fenofibrate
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

## Fenofibrate: Déficience en protéine de transfert des esters de cholestérol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Résumé en Une Phrase

Le fénofibrate est un hypolipémiant de la classe des fibrates, initialement utilisé pour traiter l'hypertriglycéridémie et d'autres hyperlipidémies.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **déficience en protéine de transfert des esters de cholestérol (CETP)**,
mais **aucun essai clinique** et **3 publications précliniques/mécanistiques** seulement (aucune n'étudie directement cette maladie chez l'humain) soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Déficience en protéine de transfert des esters de cholestérol (cholesterol-ester transfer protein deficiency) |
| Score de Prédiction TxGNN | 0.9961 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Fenofibrate (traduction non officielle) : « La fraction active d'Antara est l'acide fénofibrique. Les effets pharmacologiques de l'acide fénofibrique chez l'animal et chez l'homme ont été étudiés par l'administration orale de fénofibrate. Les effets modificateurs des lipides de l'acide fénofibrique observés en pratique clinique ont été expliqués in vivo chez des souris transgéniques et in vitro dans des cultures d'hépatocytes humains par l'activation du récepteur PPAR alpha. » Texte original en anglais : "The active moiety of Antara is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor." ([DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce), version du 2025-10-01 ; consulté le 2026-11-19). Sur la base des informations connues dans la littérature récupérée, le fénofibrate est un agoniste de PPARα qui augmente le cholestérol HDL et abaisse les triglycérides, en partie en stimulant l'expression de l'ApoA-I et de la protéine de transfert des phospholipides (PLTP).

Le lien avec la déficience en CETP reste indirect. Cette maladie se caractérise par un HDL-cholestérol très élevé et un transfert altéré des esters de cholestérol. Les travaux retrouvés portent sur l'association d'un agonisme PPARα et d'une inhibition de CETP chez la souris (PMID 20332533) et sur l'induction de PLTP à l'origine de l'élargissement des HDL (PMID 11342537). Ils donnent un lien biologique plausible, mais non démontré chez les patients.

Il faut en outre souligner que la déficience en CETP est typiquement un phénotype à HDL élevé : l'intérêt d'un agent qui augmente le HDL est donc faible, et aucune donnée n'indique un bénéfice clinique. Le score élevé de TxGNN est une prédiction computationnelle et ne remplace pas une preuve clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Étude préclinique (souris) | J Cardiovasc Pharmacol Ther | L'inhibition de CETP (torcétrapib) associée à l'agonisme PPARα (fénofibrate) modifie le profil lipidique chez des souris transgéniques ApoB100/CETP humaines |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Étude préclinique (souris) | J Biol Chem | L'induction du gène PLTP explique l'élargissement des HDL chez les souris traitées par le fénofibrate |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Étude préclinique/mécanistique | Front Physiol | Absence de corrélation entre HDL plasmatique, excrétion fécale de cholestérol et capacité d'efflux ; importance de la fonction des HDL |

Ces publications ne portent pas directement sur la déficience en CETP elle-même.

## Informations de Marché en France

Le fénofibrate est commercialisé en France (liste partielle, 20 AMM affichées sur au moins 20). Les textes d'indication ne sont pas renseignés dans les données compilées.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60004277 | FENOFIBRATE TEVA 100 mg, gélule | Gélule | TEVA SANTE | Active |
| 60187501 | FENOFIBRATE CRISTERS PHARMA 200 mg, gélule | Gélule | CRISTERS | Active |
| 67204056 | FENOFIBRATE VIATRIS 100 mg, gélule | Gélule | VIATRIS SANTE | Active |
| 62754046 | FENOFIBRATE VIATRIS 200 mg, gélule | Gélule | VIATRIS SANTE | Active |
| 64368641 | FENOFIBRATE SANDOZ 67 mg, gélule | Gélule | SANDOZ | Active |
| 68331868 | FENOFIBRATE CRISTERS PHARMA 145 mg, comprimé pelliculé | Comprimé pelliculé | SUN PHARMA FRANCE | Active |
| 69420661 | FENOFIBRATE BIOGARAN 300 mg, gélule | Gélule | BIOGARAN | Active |
| 62813683 | FENOFIBRATE ARROW LAB 200 mg, gélule | Gélule | ARROW GENERIQUES | Active |
| 60302512 | FENOFIBRATE BIOGARAN 200 mg, gélule | Gélule | VIATRIS MEDICAL | Active |
| 69553238 | FENOFIBRATE CRISTERS 200 mg, gélule | Gélule | CRISTERS | Active |
| 65700160 | FENOFIBRATE ZENTIVA 67 mg, gélule | Gélule | ZENTIVA FRANCE | Active |
| 68753129 | FENOFIBRATE VIATRIS 160 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 69288672 | FENOFIBRATE ARROW 145 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 68470444 | FENOFIBRATE CRISTERS 67 mg, gélule | Gélule | CRISTERS | Active |
| 62705088 | FENOFIBRATE VIATRIS 145 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 69196658 | FENOFIBRATE TEVA SANTE 67 mg, gélule | Gélule | TEVA SANTE | Active |
| 62575470 | FENOFIBRATE CRISTERS PHARMA 300 mg, gélule | Gélule | CRISTERS | Active |
| 61774284 | FEGENOR 200 mg, gélule | Gélule | PROVEPHARM | Active |
| 67701695 | FENOFIBRATE FOURNIER 67 Micronisé, gélule | Gélule | VIATRIS MEDICAL | Active |
| 69935871 | FENOFIBRATE SANDOZ 200 mg, gélule | Gélule | SANDOZ | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-fenofibrate-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FENOFIBRATE TEVA 100 mg, gélule (code CIS 60004277), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Réservé à l'adulte.
> FENOFIBRATE TEVA est indiqué en complément d'un régime alimentaire adapté et d'autres mesures non pharmacologiques (telles que exercice, perte de poids) dans les cas suivants :
> · Traitement d'une hypertriglycéridémie sévère associée ou non à un faible taux de HDL-cholestérol.
> · Hyperlipidémie mixte lorsqu'une statine est contre-indiquée ou non tolérée.
> · Hyperlipidémie mixte chez les patients à risque cardiovasculaire élevé, en association à une statine lorsque les taux de triglycérides et de cholestérol-HDL ne sont pas contrôlés de façon adéquate.

Source : [FENOFIBRATE TEVA 100 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60004277/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60004277 ; date d'AMM : 1996-12-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fenofibrate-1 -->

## Considérations de Sécurité

- **Contre-indications recensées dans le graphe de connaissances** (relations du graphe, et non texte de notice) : insuffisance hépatique, maladie hépatique, pancréatite, maladie de la vésicule biliaire, lithiase biliaire (cholélithiase, cholécystolithiase), insuffisance rénale, myopathie et maladies musculaires, rhabdomyolyse, thrombopénie, anémie, leucopénie, agranulocytose et neutropénies (dont formes congénitales).
- **Interactions médicamenteuses** : 199 interactions recensées. Celles listées sont de niveau modéré : sulfamides hypoglycémiants (acétohexamide, chlorpropamide, glimépiride, glipizide, glibenclamide), nombreuses insulines, ésoméprazole et acide chénodésoxycholique.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Aucun essai clinique ni étude directe sur la déficience en CETP n'existe ; seules des données précliniques indirectes soutiennent la prédiction (niveau L5). Le phénotype à HDL élevé rend en outre le rationnel thérapeutique faible.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action issues de DrugBank
- Mises en garde et contre-indications officielles issues de la notice ANSM
- Preuves cliniques ou observationnelles chez des patients ayant une déficience en CETP
- Justification clinique d'un bénéfice dans une maladie à HDL élevé

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FENOFIBRATE TEVA 100 mg, gélule est citée | Section sourcée ajoutée | [FENOFIBRATE TEVA 100 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60004277/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

