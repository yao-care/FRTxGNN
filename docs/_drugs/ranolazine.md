---
layout: default
title: Ranolazine
parent: Prédiction du modèle uniquement (L5)
nav_order: 652
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Ranolazine : nouvelle indication prédite, Syndrome néphrogénique d'antidiurèse inappropriée (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées"
monitor_inn: "RANOLAZINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ranolazine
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

## Ranolazine : De l'Indication Originale Non Renseignée au Syndrome Néphrogénique d'Antidiurèse Inappropriée
{: .text-alpha }

## Résumé en Une Phrase

Ranolazine est un inhibiteur du courant sodique tardif, commercialisé en France sous le nom RANEXA (comprimés à libération prolongée). Les données compilées pour ce rapport n'indiquent pas son indication originale.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome néphrogénique d'antidiurèse inappropriée (NSIAD)**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées |
| Nouvelle Indication Prédite | Syndrome néphrogénique d'antidiurèse inappropriée |
| Score de Prédiction TxGNN | 0,9965 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ranolazine (traduction non officielle) : « Le mécanisme d'action responsable des effets antiangineux de la ranolazine n'a pas été déterminé. La ranolazine exerce des effets anti-ischémiques et antiangineux qui ne dépendent pas d'une réduction de la fréquence cardiaque ou de la pression artérielle. Elle n'affecte pas le double produit (fréquence × pression), une mesure du travail myocardique, lors d'un effort maximal. » Texte original en anglais : "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e), version du 2025-01-29 ; consulté le 2026-11-19). D'après les connaissances générales, la ranolazine inhibe le courant sodique tardif (INaL) et peut aussi agir sur d'autres canaux ioniques, notamment hERG et, dans une moindre mesure, le courant sodique de pointe.

Le NSIAD est causé par des mutations avec gain de fonction du récepteur V2 de la vasopressine (AVPR2, par exemple R137C/R137L) ou, dans certains cas, par une anomalie de signalisation liée à GNAS. Le récepteur est alors activé en permanence, ce qui provoque une rétention d'eau indépendante de la vasopressine.

**Aucun lien mécanistique établi n'a été identifié.** La ranolazine n'a pas d'action connue sur le récepteur V2, sur la signalisation AMPc/aquaporine-2 ni sur la gestion rénale de l'eau. Le score très élevé (0.9965) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. La similarité avec l'indication originale reste à évaluer.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63170891 | RANEXA 375 mg, comprimé à libération prolongée | Comprimé à libération prolongée | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |
| 64679592 | RANEXA 500 mg, comprimé à libération prolongée | Comprimé à libération prolongée | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les autorisations du tableau ci-dessus sont détenues par MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG ; leur statut à jour figure dans l'Aperçu rapide et dans ce tableau.

<!-- review:begin fr-lic-20261201s-ranolazine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les deux autorisations sont détenues par MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG et sont valides (2 AMM valides sur 2) ; le médicament est commercialisé. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-ranolazine-1 -->

<!-- review:begin fr-lsmpc-20261225-ranolazine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RANEXA 375 mg, comprimé à libération prolongée (code CIS 63170891), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Ranexa est indiqué chez l’adulte en association dans le traitement symptomatique des patients atteints d’angine de poitrine (angor) stable mal contrôlés ou intolérants aux antiangoreux de première intention (comme les bêtabloquants et/ou les antagonistes calciques).

Source : [RANEXA 375 mg, comprimé à libération prolongée — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ranexa-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 63170891 ; date d'AMM : 2008-07-09 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ranolazine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie de TxGNN/PrimeKG, et non texte de la notice) : syndrome du QT long, syndrome du QT long familial, torsades de pointes, maladie rénale, pyo-uretère, cirrhose du foie.
- **Interactions médicamenteuses** : 100 interactions recensées ; les principales sont listées ci-dessous (extrait des 20 premières).
  - **Majeures** : aprépitant, dexaméthasone, clarithromycine, dolasétron, éliglustat.
  - **Modérées** : famotidine, metformine, lopéramide, bisacodyl, budésonide (y compris nasal), canagliflozine, dapagliflozine, empagliflozine, acide picosulfurique, polyéthylène glycol (3350 avec électrolytes), sulfate de sodium.
  - **Mineures** : bupropion, lorcasérine, cimétidine.

Les mises en garde et contre-indications issues de la notice de l'ANSM n'ont pas pu être exploitées ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, et aucun lien mécanistique plausible n'a été identifié entre la ranolazine et le NSIAD.
- Les contre-indications liées au graphe de connaissances (QT long, atteinte rénale, cirrhose) et l'absence d'AMM valide en France renforcent la prudence.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (par exemple via l'API DrugBank) afin de vérifier la plausibilité mécanistique.
- Mises en garde et contre-indications de la notice ANSM (téléchargement et analyse du PDF) ; cette lacune bloque le passage à l'étape de criblage de sécurité.
- Indication originale de l'AMM, actuellement non renseignée.
- Données précliniques ou études de mécanisme sur les voies V2/AMPc/aquaporine-2.
- Compatibilité des voies d'administration, à évaluer.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-12-01 | « les deux autorisations valides » → titulaire conservé, renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RANEXA 375 mg, comprimé à libération prolongée est citée | Section sourcée ajoutée | [RANEXA 375 mg, comprimé à libération prolongée — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ranexa-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

