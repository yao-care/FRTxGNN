---
layout: default
title: Desmopressin
parent: Prédiction du modèle uniquement (L5)
nav_order: 226
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "desmopressin"
predicted_indications: ["congenital prothrombin deficiency", "inherited thrombophilia", "Glanzmann thrombasthenia", "primary release disorder of platelets", "Scott syndrome", "flood factor deficiency"]
description: "Desmopressin : nouvelle indication prédite, Déficit congénital en prothrombine (congenital prothrombin deficiency) (niveau de preuve L5)."
---

# Desmopressin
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

## Desmopressin: Déficit congénital en prothrombine (congenital prothrombin deficiency)
{: .text-alpha }

## Résumé en Une Phrase

La desmopressine est un analogue synthétique de la vasopressine, utilisé en France sous plusieurs formes (comprimés sublinguaux, lyophilisat oral, spray nasal, solution injectable).
Le modèle TxGNN prédit qu'elle pourrait être utile pour le **déficit congénital en prothrombine (congenital prothrombin deficiency)**, mais le niveau de preuve est **L5** : aucun essai clinique et aucune publication ne portent directement sur cette association. La seule référence disponible est une revue générale de 1993 sur les maladies hémorragiques congénitales.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Déficit congénital en prothrombine (congenital prothrombin deficiency) |
| Score de Prédiction TxGNN | 0.9970 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Desmopressin (traduction non officielle) : « L'acétate de desmopressine augmente les taux plasmatiques d'activité du facteur VIII chez les patients atteints d'hémophilie et de maladie de von Willebrand de type I. Les effets antidiurétiques de l'acétate de desmopressine sont médiés par la stimulation des récepteurs de la vasopressine 2 (V2), augmentant ainsi la réabsorption de l'eau dans le rein, et réduisant par conséquent la production d'urine. L'acétate de desmopressine est une hormone de substitution de l'hormone antidiurétique dans le traitement du diabète insipide central. » Texte original en anglais : "Desmopressin acetate increases plasma levels of factor VIII activity in patients with hemophilia and von Willebrand's disease Type I. The antidiuretic effects of desmopressin acetate are mediated by stimulation of vasopressin 2 (V2) receptors, thereby increasing water re-absorption in the kidney, and hence reducing urine production. Desmopressin acetate is a replacement hormone for antidiuretic hormone in the treatment of central diabetes insipidus." ([DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244), version du 2022-09-28 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, la desmopressine active le récepteur V2 et provoque la libération du facteur VIII et du facteur de von Willebrand depuis les réserves endothéliales.

Ce mécanisme ne concerne pas la prothrombine (facteur II). Il n'existe aucun effet direct connu de la desmopressine sur son taux. Le lien mécanistique est donc faible.

Le score élevé du modèle reflète probablement une proximité dans le réseau de relations avec d'autres maladies hémorragiques, et non une preuve biologique ou clinique propre au déficit en prothrombine. Cette prédiction doit être considérée comme une hypothèse de recherche.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [7684674](https://pubmed.ncbi.nlm.nih.gov/7684674/) | 1993 | Revue | Drugs | Revue générale des options de traitement rationnelles dans les maladies hémorragiques congénitales courantes (hémophilie A, maladie de von Willebrand). Elle ne démontre pas d'effet de la desmopressine dans le déficit en prothrombine. |

## Informations de Marché en France

Au moins 20 AMM figurent dans les données compilées (la liste peut être partielle). Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261201s-desmopressin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « La desmopressine est commercialisée en France ; toutes ces AMM sont valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-desmopressin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69836880 | DESMOPRESSINE EG 60 microgrammes, comprimé sublingual | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61596554 | DESMOPRESSINE SANDOZ 240 microgrammes, comprimé sublingual | Comprimé | SANDOZ | Active |
| 64694815 | DESMOPRESSINE ZENTIVA 120 microgrammes, comprimé sublingual | Comprimé | ZENTIVA FRANCE | Active |
| 62822682 | MINIRIN 0,1 mg, comprimé | Comprimé | FERRING (FRANCE) | Active |
| 68239932 | DESMOPRESSINE TEVA 120 microgrammes, comprimé sublingual | Comprimé | TEVA (PAYS-BAS) | Active |
| 67310718 | DESMOPRESSINE EG 120 microgrammes, comprimé sublingual | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 64727382 | DESMOPRESSINE BIOGARAN 240 microgrammes, comprimé sublingual | Comprimé | BIOGARAN | Active |
| 68867442 | DESMOPRESSINE ZENTIVA 240 microgrammes, comprimé sublingual | Comprimé | ZENTIVA FRANCE | Active |
| 68826207 | DESMOPRESSINE ZENTIVA 60 microgrammes, comprimé sublingual | Comprimé | ZENTIVA FRANCE | Active |
| 64479727 | MINIRINMELT 60 microgrammes, lyophilisat oral | Lyophilisat | FERRING (FRANCE) | Active |
| 68591296 | DESMOPRESSINE SANDOZ 60 microgrammes, comprimé sublingual | Comprimé | SANDOZ | Active |
| 61396361 | OCTIM 150 microgrammes/dose, solution pour pulvérisation nasale | Solution pour pulvérisation | FERRING (FRANCE) | Active |
| 64685392 | DESMOPRESSINE BIOGARAN 60 microgrammes, comprimé sublingual | Comprimé | BIOGARAN | Active |
| 66842127 | MINIRINMELT 240 microgrammes, lyophilisat oral | Lyophilisat | FERRING (FRANCE) | Active |
| 63040150 | DESMOPRESSINE TEVA 60 microgrammes, comprimé sublingual | Comprimé | TEVA (PAYS-BAS) | Active |
| 67275313 | MINIRINMELT 120 microgrammes, lyophilisat oral | Lyophilisat | FERRING (FRANCE) | Active |
| 63901314 | DESMOPRESSINE TEVA 240 microgrammes, comprimé sublingual | Comprimé | TEVA (PAYS-BAS) | Active |
| 62263894 | MINIRIN SPRAY 10 microgrammes par dose, solution endonasale en flacon pulvérisateur | Solution | FERRING (FRANCE) | Active |
| 68095745 | DESMOPRESSINE SANDOZ 120 microgrammes, comprimé sublingual | Comprimé | SANDOZ | Active |
| 67576220 | MINIRIN 4 microgrammes/mL, solution injectable | Solution injectable | FERRING (FRANCE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-desmopressin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de OCTIM 150 microgrammes/dose, solution pour pulvérisation nasale (code CIS 61396361), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Prévention et traitement des accidents hémorragiques survenant au cours de :
> · l'hémophilie A mineure (taux de facteur VIII supérieur à 5 %),
> · la maladie de Willebrand à l'exception des formes sévères (type 3 ou type 2B),
> · et chez les conductrices d'hémophilie A à risque hémorragique.

Source : [OCTIM 150 microgrammes/dose, solution pour pulvérisation nasale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61396361/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61396361 ; date d'AMM : 1996-07-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-desmopressin-1 -->

## Considérations de Sécurité

- **Contre-indications ou maladies à risque signalées dans les données compilées** : hypertension, cardiopathie coronarienne, insuffisance rénale, mucoviscidose, polydipsie, intoxication par l'eau, diabète insipide dipsogène, rhinite allergique ou vasomotrice, pharyngite, rhume et infections respiratoires. Ces éléments ne proviennent pas du texte d'une notice et doivent être vérifiés.
- **Interactions médicamenteuses** : 172 interactions sont recensées. Plusieurs sont de niveau majeur, notamment avec les corticoïdes (hydrocortisone, dexaméthasone, prednisolone, prednisone, triamcinolone, bétaméthasone, budésonide, béclométasone). Des interactions modérées existent avec l'épinéphrine, le lopéramide, la morphine, l'opium et le chlorpropamide.
- Les mises en garde de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Aucune étude ne porte sur l'usage de la desmopressine dans le déficit congénital en prothrombine (niveau L5), et le mécanisme connu (libération du facteur VIII et du facteur de von Willebrand) n'agit pas sur la prothrombine. Le score élevé du modèle ne suffit pas à justifier une évaluation clinique.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action et démonstration d'un effet biologique sur le taux de prothrombine
- Recherche d'études précliniques ou de cas cliniques spécifiques à cette maladie
- Mises en garde et contre-indications issues de la notice
- Évaluation de la sécurité, notamment du risque d'hyponatrémie et des événements thrombotiques

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |
| 2026-12-01 | « toutes ces AMM sont valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de OCTIM 150 microgrammes/dose, solution pour pulvérisation nasale est citée | Section sourcée ajoutée | [OCTIM 150 microgrammes/dose, solution pour pulvérisation nasale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61396361/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

