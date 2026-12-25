---
layout: default
title: Paroxetine
parent: Prédiction du modèle uniquement (L5)
nav_order: 580
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "paroxetine"
predicted_indications: ["Ohdo syndrome and variants"]
description: "Paroxetine : nouvelle indication prédite, Syndrome d'Ohdo et ses variants (Ohdo syndrome and variants) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Paroxetine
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

## Paroxetine: Syndrome d'Ohdo et ses variants (Ohdo syndrome and variants)
{: .text-alpha }

## Résumé en Une Phrase

La paroxétine est un inhibiteur sélectif de la recapture de la sérotonine (ISRS), initialement utilisé pour traiter la dépression, les troubles anxieux, le trouble obsessionnel-compulsif, le trouble de stress post-traumatique et la phobie sociale.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome d'Ohdo et ses variants**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit uniquement d'une prédiction du modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome d'Ohdo et ses variants (Ohdo syndrome and variants) |
| Score de Prédiction TxGNN | 0.9911 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Paroxetine (traduction non officielle) : « Le mécanisme d'action de PAXIL CR dans le traitement du trouble dépressif majeur (TDM), du trouble panique (TP), du trouble d'anxiété sociale (TAS) et du trouble dysphorique prémenstruel (TDPM) est inconnu, mais il est présumé être lié à la potentialisation de l'activité sérotoninergique dans le système nerveux central résultant de l'inhibition de la recapture neuronale de la sérotonine (5-HT). » Texte original en anglais : "The mechanism of action of PAXIL CR in the treatment of major depressive disorder (MDD), panic disorder (PD), social anxiety disorder (SAD), and premenstrual dysphoric disorder (PMDD) is unknown, but is presumed to be linked to potentiation of serotonergic activity in the central nervous system resulting from inhibition of neuronal reuptake of serotonin (5-HT)." ([DailyMed: Paxil Cr (paroxetine hydrochloride) prescribing information, Apotex Corp](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=483bd97f-c4d0-4e23-aaa8-6334f4471e0c), version du 2026-09-30 ; consulté le 2026-11-19). Sur la base des informations connues, la paroxétine appartient à la classe des ISRS. Son efficacité dans la dépression et les troubles anxieux est établie, mais son lien mécanistique avec le syndrome d'Ohdo n'est pas démontré.

Le syndrome d'Ohdo (y compris la variante Say-Barber-Biesecker-Young-Simpson) est une maladie génétique rare, couramment associée à des mutations de *KAT6B*, caractérisée par une déficience intellectuelle, un blépharophimosis et une hypotonie. Sa physiopathologie relève de mécanismes épigénétiques et développementaux, sans lien évident avec la pharmacologie sérotoninergique de la paroxétine.

Un lien éventuel serait indirect, par exemple le traitement symptomatique d'une anxiété, d'une dépression ou de troubles du comportement associés. Cette hypothèse reste spéculative. Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées (phénotypes neuropsychiatriques ou développementaux partagés), et non une preuve biologique ni un véritable mécanisme thérapeutique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68085224 | DIVARIUS 20 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | CHIESI | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-paroxetine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DIVARIUS 20 mg, comprimé pelliculé sécable (code CIS 68085224), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de :
> · Episode dépressif majeur,
> · Troubles Obsessionnels Compulsifs,
> · Trouble Panique avec ou sans agoraphobie,
> · Trouble Anxiété Sociale / Phobie sociale,
> · Trouble Anxiété Généralisée,
> · Etat de stress post-traumatique.

Source : [DIVARIUS 20 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68085224/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68085224 ; date d'AMM : 2002-10-30 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-paroxetine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : épilepsie, trouble bipolaire, trouble affectif majeur, maladie du foie, maladie de la vésicule biliaire, troubles de la coagulation sanguine, syndrome malin des neuroleptiques, syndrome de sécrétion inappropriée d'ADH, syndrome néphrogénique d'antidiurèse inappropriée, syndrome sérotoninergique, akathisie d'origine médicamenteuse.
- **Interactions médicamenteuses** : 327 interactions recensées. Parmi celles retrouvées, les interactions **majeures** concernent le bupropion, la lorcasérine, la diéthylpropione, le dolasétron, l'eliglustat, le palonosétron et la phentermine. Des interactions **modérées** concernent notamment la morphine, l'acide acétylsalicylique (risque hémorragique), la chlorpropamide, la cimétidine, la clarithromycine, le dronabinol, l'éluxadoline, le glimépiride, le répaglinide et certains laxatifs de préparation colique. L'interaction avec l'aprépitant est mineure.

Les mises en garde et contre-indications de la notice officielle n'ont pas pu être consultées. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication et sans mécanisme plausible clairement identifié.

<!-- review:begin fr-lic-20261106-paroxetine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication et sans mécanisme plausible clairement identifié. De plus, l'AMM française est annulée et les données de sécurité de la notice manquent. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-paroxetine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications), qui est une lacune bloquante pour le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Rechercher d'éventuelles preuves précliniques ou cliniques liant la paroxétine au syndrome d'Ohdo, ou à ses symptômes neuropsychiatriques associés
- Évaluer la pertinence d'une voie d'administration et d'une population cible (compatibilité de voie non encore évaluée)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et les données de sécurité de la notice manquent » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Paxil Cr (paroxetine hydrochloride) prescribing information, Apotex Corp](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=483bd97f-c4d0-4e23-aaa8-6334f4471e0c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DIVARIUS 20 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [DIVARIUS 20 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68085224/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

