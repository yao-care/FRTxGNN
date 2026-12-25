---
layout: default
title: Clotrimazole
parent: Prédiction du modèle uniquement (L5)
nav_order: 191
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "CLOTRIMAZOLE"
predicted_indications: ["acne (disease)", "postmenopausal atrophic vaginitis"]
description: "Clotrimazole : nouvelle indication prédite, acné (acne (disease)) (niveau de preuve L5). En France, AMM dans la BDPM : 6 (valides : 6)"
---

# Clotrimazole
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

## Clotrimazole: acné (acne (disease))
{: .text-alpha }

## Résumé en Une Phrase

Le clotrimazole est un antifongique azolé à usage local, commercialisé en France sous forme de crèmes et de comprimés ou capsules vaginaux.
Le modèle TxGNN prédit qu'il pourrait être utile dans l'**acné (acne (disease))**, avec un score de 0.9986.
Les preuves restent très minces : **1 essai clinique** (une association de trois médicaments, suspendu) et **aucune publication**.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | acné (acne (disease)) |
| Score de Prédiction TxGNN | 0.9986 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 6 sur 6) |
| Nombre d'AMM | 6 (valides : 6) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Clotrimazole (traduction non officielle) : « Le clotrimazole est un agent antifongique à large spectre qui inhibe la croissance des levures pathogènes en modifiant la perméabilité des membranes cellulaires. L'action du clotrimazole est fongistatique à des concentrations de médicament allant jusqu'à 20 mcg/mL et peut être fongicide in vitro contre Candida albicans et d'autres espèces du genre Candida à des concentrations plus élevées. » Texte original en anglais : "Clotrimazole is a broad-spectrum antifungal agent that inhibits the growth of pathogenic yeasts by altering the permeability of cell membranes. The action of clotrimazole is fungistatic at concentrations of drug up to 20 mcg/mL and may be fungicidal in vitro against Candida albicans and other species of the genus Candida at higher concentrations." ([DailyMed: clotrimazole prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=980736aa-751a-4642-ab85-a309435fd02f), version du 2025-03-27 ; consulté le 2026-11-19). D'après les connaissances générales, le clotrimazole est un antifongique azolé qui inhibe la synthèse de l'ergostérol fongique (enzyme CYP51). Des activités antibactérienne et anti-inflammatoire ont aussi été décrites.

Ces propriétés pourraient avoir un lien avec la physiopathologie de l'acné (implication de *Cutibacterium acnes* et de *Malassezia*, inflammation). Ce lien reste toutefois indirect et hypothétique.

Le seul essai identifié teste une association fixe (bêclométasone + gentamicine + clotrimazole) : aucun effet ne peut être attribué au clotrimazole seul. Le score élevé est un résultat de calcul du modèle, non étayé par des preuves cliniques ou bibliographiques. Aucun essai ni publication n'étudie directement l'acné avec le clotrimazole seul ; le niveau de preuve est donc L5.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT01244256](https://clinicaltrials.gov/study/NCT01244256) | Phase 2/3 | Suspendu | 80 | Efficacité comparée d'une crème associant clotrimazole, gentamicine et bêclométasone dans des dermatoses surinfectées avec lésions bilatérales symétriques. Association de plusieurs médicaments : pertinence faible pour le clotrimazole seul, et indication « acné » peu claire. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67301480 | MYCOHYDRALIN 200 mg, comprimé vaginal | Comprimé | BAYER HEALTHCARE | Active |
| 62633525 | CLOTRIMAZOLE EG LABO CONSEIL 1%, crème | Crème | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67933494 | MYCOHYDRALIN 500 mg, comprimé vaginal | Comprimé | BB FARMA (ITALIE) | Active |
| 67777579 | MYCOHYDRALIN, crème | Crème | BAYER HEALTHCARE | Active |
| 60070359 | MYCOHYDRALIN 500 mg, capsule vaginale | Capsule | BAYER HEALTHCARE | Active |
| 68001621 | MYCOHYDRALIN 500 mg, comprimé vaginal | Comprimé | BAYER HEALTHCARE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le statut à jour des AMM du clotrimazole figure dans l'Aperçu rapide et dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261201s-clotrimazole-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le clotrimazole est commercialisé en France ; les 6 AMM recensées sont valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-clotrimazole-1 -->

<!-- review:begin fr-lsmpc-20261225-clotrimazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MYCOHYDRALIN 500 mg, capsule vaginale (code CIS 60070359), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement local des mycoses vaginales à levures sensibles, notamment à Candida.
> En cas d’atteinte vulvaire associée, il est recommandé de compléter le traitement vaginal par l’application d’une crème au clotrimazole à 1% sur les lésions.

Source : [MYCOHYDRALIN 500 mg, capsule vaginale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60070359/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60070359 ; date d'AMM : 2018-05-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-clotrimazole-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 100 interactions sont recensées. Parmi celles de niveau majeur figurent le fentanyl, l'alfentanil, l'amiodarone et l'hydrocodone. Des interactions de niveau modéré concernent notamment l'abémaciclib, le paclitaxel, l'acalabrutinib, la nifédipine, le lévonorgestrel, l'estradiol, l'alprazolam, la noréthistérone, l'amlodipine, l'apixaban et l'aprépitant.
- Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Etapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle. Le seul essai est suspendu et porte sur une association de médicaments, sans publication à l'appui.

**Pour avancer, les éléments suivants sont nécessaires :**
- Des études (précliniques ou cliniques) évaluant le clotrimazole seul dans l'acné
- Les données détaillées sur le mécanisme d'action
- Les mises en garde et contre-indications issues de la notice officielle
- Une évaluation de la voie d'administration et de la tolérance cutanée pour cet usage

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: clotrimazole prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=980736aa-751a-4642-ab85-a309435fd02f) |
| 2026-12-01 | « 6 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MYCOHYDRALIN 500 mg, capsule vaginale est citée | Section sourcée ajoutée | [MYCOHYDRALIN 500 mg, capsule vaginale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60070359/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

