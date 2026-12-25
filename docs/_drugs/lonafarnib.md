---
layout: default
title: Lonafarnib
parent: Prédiction du modèle uniquement (L5)
nav_order: 458
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Lonafarnib : nouvelle indication prédite, Lèpre (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM"
monitor_inn: "LONAFARNIB"
predicted_indications: ["leprosy"]
---

# Lonafarnib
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

## Lonafarnib : Du Syndrome de progéria à la Lèpre
{: .text-alpha }

## Résumé en Une Phrase

Lonafarnib est un inhibiteur de la farnésyltransférase dont l'indication d'origine n'est pas renseignée dans les données d'AMM compilées pour ce rapport (le produit est connu sous le nom de marque Zokinvy).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **lèpre**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM |
| Nouvelle Indication Prédite | Lèpre |
| Score de Prédiction TxGNN | 0,9914 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Lonafarnib (traduction non officielle) : « Le lonafarnib inhibe la farnésyltransférase afin d'empêcher la farnésylation et l'accumulation subséquente de la progérine et des protéines de type progérine dans la membrane nucléaire interne. » Texte original en anglais : "Lonafarnib inhibits farnesyltransferase to prevent farnesylation and subsequent accumulation of progerin and progerin-like proteins in the inner nuclear membrane." ([DailyMed: Zokinvy (lonafarnib) prescribing information, Sentynl Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97391d0c-943e-4c5a-8423-68e163aa7f50), version du 2025-07-02 ; consulté le 2026-11-19). Sur la base des informations connues, lonafarnib est un inhibiteur de la farnésyltransférase : il bloque la prénylation des protéines. Il est utilisé dans le syndrome de progéria de Hutchinson-Gilford et dans les laminopathies progéroïdes.

Le lien avec la lèpre reste **spéculatif**. *Mycobacterium leprae* survit dans les macrophages et les cellules de Schwann de l'hôte. Or, les petites GTPases prénylées de l'hôte (Ras, Rho, Rab) interviennent dans la maturation des phagosomes, le trafic intracellulaire et la signalisation inflammatoire. Inhiber la prénylation pourrait, en théorie, modifier ces processus.

Aucune donnée directe ou indirecte ne soutient ce lien. Le score TxGNN est très élevé (0,9914), mais il s'agit d'une prédiction de modèle qui ne peut être validée ici, faute d'essais et de publications.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61837140 | ZOKINVY 75 mg, gélule | Gélule | TMC PHARMA (EU) (IRLANDE) | Active |
| 66601425 | ZOKINVY 50 mg, gélule | Gélule | TMC PHARMA (EU) (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-lonafarnib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZOKINVY 75 mg, gélule (code CIS 61837140), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Zokinvy est indiqué pour le traitement de patients âgés de 12 mois et plus ayant un diagnostic génétiquement confirmé de syndrome de Hutchinson-Gilford (progéria) ou de laminopathie progéroïde présentant soit une mutation LMNA hétérozygote avec accumulation de protéines de type progérine, soit une mutation ZMPSTE24 homozygote ou hétérozygote composite.

Source : [ZOKINVY 75 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zokinvy-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61837140 ; date d'AMM : 2022-07-18 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-lonafarnib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de la farnésyltransférase) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Veuillez consulter les mises en garde et précautions de la notice |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

**Interactions médicamenteuses** : 100 interactions ont été recensées. Parmi les premières listées, les interactions de niveau **majeur** concernent :
- Lopéramide
- Aprépitant
- Triamcinolone
- Dexaméthasone
- Budésonide
- Cimétidine
- Clarithromycine
- Éliglustat
- Naloxégol

Des interactions de niveau **modéré** figurent notamment avec l'hydrocortisone, l'oméprazole, la bétaméthasone, le chlorpropamide, la saxagliptine, l'empagliflozine, l'oxandrolone et la naldémédine.

Ces interactions suggèrent une vigilance particulière vis-à-vis des médicaments métabolisés par les mêmes voies enzymatiques, en particulier les corticoïdes et les inhibiteurs enzymatiques (clarithromycine, cimétidine).

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication.

<!-- review:begin fr-lic-20261106-lonafarnib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication. De plus, les AMM françaises sont toutes annulées et les données de sécurité issues de la notice sont absentes, ce qui bloque le passage à l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lonafarnib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde et contre-indications) auprès de l'ANSM
- Compléter les données sur le mécanisme d'action (DrugBank)
- Mener une revue de la littérature préclinique sur la prénylation et l'infection par *M. leprae*
- Établir la compatibilité de voie d'administration et la similarité avec l'indication d'origine, actuellement non évaluées
- Fournir des données précliniques ou des essais exploratoires validant le lien avec la lèpre

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, les AMM françaises sont toutes annulées et les données de sécurité issues de la notice sont absentes, ce qui bloque le passage à l' » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zokinvy (lonafarnib) prescribing information, Sentynl Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97391d0c-943e-4c5a-8423-68e163aa7f50) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZOKINVY 75 mg, gélule est citée | Section sourcée ajoutée | [ZOKINVY 75 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zokinvy-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

