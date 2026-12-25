---
layout: default
title: Alfacalcidol
parent: Prédiction du modèle uniquement (L5)
nav_order: 34
evidence_level: L5
indication_count: 3
monitor_inn: "ALFACALCIDOL"
predicted_indications: ["craniofacial conodysplasia", "acromesomelic dysplasia, Campailla Martinelli type", "renal tubular acidosis"]
last_modified_at: 2026-12-25
description: "Alfacalcidol : nouvelle indication prédite, Conodysplasie crânio-faciale (niveau de preuve L5). Indication d'origine : Hyperparathyroïdie, ostéite fibreuse, hypoparathyroïdie…"
---

# Alfacalcidol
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

## Alfacalcidol : De l'hyperparathyroïdie à la conodysplasie crânio-faciale
{: .text-alpha }

## Résumé en Une Phrase

Alfacalcidol est un analogue actif de la vitamine D. Le graphe de connaissances utilisé par le modèle enregistre pour lui des relations avec l'hyperparathyroïdie, l'ostéite fibreuse, l'hypoparathyroïdie et l'ostéodystrophie rénale.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **conodysplasie crânio-faciale**, une dysplasie squelettique rare.
Actuellement, **aucun essai clinique** et **aucune publication** ne soutiennent cette direction : il s'agit d'une prédiction du modèle uniquement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Hyperparathyroïdie, ostéite fibreuse, hypoparathyroïdie, ostéodystrophie rénale (relations enregistrées dans le graphe de connaissances ; les textes d'indication des AMM ne sont pas renseignés dans les données compilées) |
| Nouvelle Indication Prédite | Conodysplasie crânio-faciale |
| Score de Prédiction TxGNN | 0,9955 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 10 sur 10) |
| Nombre d'AMM | 10 (valides : 10) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Alfacalcidol est (traduction non officielle) : « Agoniste des récepteurs de la vitamine D ». Texte original en anglais : "Vitamin D receptor agonist" ([ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669), CC BY-SA 3.0 ; consulté le 2026-11-19). Alfacalcidol est un analogue de la vitamine D hydroxylé en position 1-alpha, transformé dans le foie en calcitriol, la forme active de la vitamine D. Il intervient dans l'équilibre du calcium et du phosphate et dans la minéralisation osseuse.

Les relations enregistrées dans le graphe de connaissances (hyperparathyroïdie, ostéodystrophie rénale, etc.) concernent des troubles du métabolisme phosphocalcique et osseux. La conodysplasie crânio-faciale est une dysplasie squelettique. Le modèle a probablement établi le rapprochement à partir de phénotypes osseux communs.

Cette hypothèse reste très spéculative. Le mécanisme d'action est cité plus haut, avec sa source ([ChEMBL](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669)). Le score élevé du modèle ne suffit pas à lui seul à justifier un développement.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

Les AMM compilées concernent des spécialités à base d'alfacalcidol seul ; leur statut à jour figure dans l'Aperçu rapide et dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261201s-alfacalcidol-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 10 AMM compilées sont valides et concernent des spécialités à base d'alfacalcidol seul. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-alfacalcidol-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65401076 | UN-ALFA 0,10 microgramme, solution buvable en gouttes | Solution buvable gouttes | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 68578562 | UN-ALFA 1 microgramme/0,5 ml, solution injectable IV en ampoule | Solution injectable | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 64661847 | ALFACALCIDOL THERAMEX 0,25 microgramme, capsule molle | Capsule molle | THERAMEX IRELAND (IRLANDE) | Active |
| 62092176 | UN ALFA 1 microgramme, capsule orale | Capsule | DIFARMED (ESPAGNE) | Active |
| 62626139 | ALFACALCIDOL THERAMEX 1 microgramme, capsule molle | Capsule molle | THERAMEX IRELAND (IRLANDE) | Active |
| 64856637 | UN ALFA 1 microgramme, capsule orale | Capsule | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 64696734 | UN-ALFA 0,50 microgramme, capsule molle | Capsule molle | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 67226483 | UN ALFA 0,25 microgramme, capsule orale | Capsule | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 66270765 | UN ALFA 0,25 microgramme, capsule orale | Capsule | DIFARMED (ESPAGNE) | Active |
| 65482434 | UN-ALFA 2 microgrammes/1 ml, solution injectable IV en ampoule | Solution injectable | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-alfacalcidol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ALFACALCIDOL THERAMEX 1 microgramme, capsule molle (code CIS 62626139), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Ostéodystrophie rénale :
> o traitement curatif de l'ostéodystrophie rénale radiologiquement évidente et/ou avec élévation des phosphatases alcalines et hypocalcémie (o traitement préventif de l'ostéodystrophie rénale uniquement chez l'enfant insuffisant rénal mais non chez l'adulte.
> · Rachitismes pseudo-carentiels.
> · Rachitismes et ostéomalacies par hypophosphatémie vitamino-résistante en association avec un supplément de PO4.
> · Hypoparathyroïdismes et pseudo-hypoparathyroïdismes.
> · Prévention de l'hypocalcémie post-parathyroïdectomie en cas d'hyperparathyroïdisme primaire ou tertiaire.

Source : [ALFACALCIDOL THERAMEX 1 microgramme, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62626139/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62626139 ; date d'AMM : 1991-04-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-alfacalcidol-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (L5), sans essai clinique ni publication portant sur la conodysplasie crânio-faciale, et sans lien mécanistique démontré.
- Les données de sécurité de la notice et le mécanisme d'action manquent également.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Récupération et analyse de la notice de l'ANSM (mises en garde et contre-indications)
- Revue de la littérature sur la physiopathologie de la conodysplasie crânio-faciale, afin de déterminer si une voie liée à la vitamine D est plausible
- Études précliniques ou de mécanisme si une piste biologique est identifiée

**Remarque sur une autre prédiction :** pour l'**acidose tubulaire rénale** (3e prédiction, score de 0,9927), les données compilées contiennent 5 rapports de cas. Ils décrivent l'ostéomalacie associée à cette acidose, dans certains cas traitée avec un dérivé actif de la vitamine D. Ils ne portent pas sur une efficacité démontrée dans l'acidose tubulaire elle-même. L'alfacalcidol y agirait plutôt comme traitement adjuvant des complications osseuses. Cette piste pourrait être explorée séparément comme question de recherche.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669) |
| 2026-11-20 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669) |
| 2026-12-01 | « 10 AMM valides » → sans nombre ni statut | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ALFACALCIDOL THERAMEX 1 microgramme, capsule molle est citée | Section sourcée ajoutée | [ALFACALCIDOL THERAMEX 1 microgramme, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62626139/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

