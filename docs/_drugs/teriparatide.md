---
layout: default
title: Teriparatide
parent: Prédiction du modèle uniquement (L5)
nav_order: 745
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "teriparatide"
predicted_indications: ["duodenal ulcer (disease)", "non-syndromic esophageal malformation", "duodenal obstruction", "duodenogastric reflux", "esophageal disease", "Worth syndrome", "autosomal dominant neovascular inflammatory vitreoretinopathy", "succinyl-CoA:3-ketoacid CoA transferase deficiency", "amenorrhea (disease)"]
description: "Teriparatide : nouvelle indication prédite, Ulcère duodénal (duodenal ulcer (disease)) (niveau de preuve L5). En France, AMM dans la BDPM : 8 (valides : 8)"
---

# Teriparatide
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Teriparatide: Ulcère duodénal (duodenal ulcer (disease))
{: .text-alpha }

## Résumé en Une Phrase

Le tériparatide est un analogue de l'hormone parathyroïdienne (PTH 1-34), initialement utilisé pour traiter l'ostéoporose post-ménopausique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**ulcère duodénal**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette prédiction, qui reste purement algorithmique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Ulcère duodénal (duodenal ulcer (disease)) |
| Score de Prédiction TxGNN | 0.9986 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 8 sur 8) |
| Nombre d'AMM | 8 (valides : 8) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Teriparatide (traduction non officielle) : « L'hormone parathyroïdienne (PTH) endogène de 84 acides aminés est le principal régulateur du métabolisme du calcium et du phosphate dans l'os et le rein. Les actions physiologiques de la PTH comprennent la régulation du métabolisme osseux, la réabsorption tubulaire rénale du calcium et du phosphate, et l'absorption intestinale du calcium. […] Les actions biologiques de la PTH et du tériparatide sont médiées par la liaison à des récepteurs spécifiques de haute affinité situés à la surface des cellules. » Texte original en anglais : "Endogenous 84-amino acid parathyroid hormone (PTH) is the primary regulator of calcium and phosphate metabolism in bone and kidney. Physiological actions of PTH include regulation of bone metabolism, renal tubular reabsorption of calcium and phosphate, and intestinal calcium absorption. […] The biological actions of PTH and teriparatide are mediated through binding to specific high-affinity cell-surface receptors." ([DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c), version du 2026-08-31 ; consulté le 2026-11-19). On sait toutefois que le tériparatide est un fragment actif de la PTH humaine, qui se lie au récepteur PTH1R (et, dans les bases pharmacologiques, au PTH2R). Administré de façon intermittente, il stimule la formation osseuse. C'est ce qui justifie son usage dans l'ostéoporose chez les patients à haut risque de fracture.

Ce mécanisme est centré sur le remodelage osseux. Aucun lien mécanistique plausible n'a été identifié avec l'ulcère duodénal, qui relève de l'agression de la muqueuse gastro-duodénale (acidité, *Helicobacter pylori*, anti-inflammatoires), et non du métabolisme osseux. Le score élevé (0.9986) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ou clinique.

La prédiction est donc à considérer avec grande prudence. Elle n'est étayée par aucune donnée expérimentale ou clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte de l'indication approuvée n'est pas renseigné pour ces autorisations.

<!-- review:begin fr-lic-20261106-teriparatide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 8 AMM recensées sont toutes annulées. Le texte de l'indication approuvée n'est pas renseigné pour ces autorisations. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-teriparatide-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68877066 | TERIPARATIDE TEVA 20 microgrammes/80 microlitres, solution injectable en stylo prérempli | Solution injectable | TEVA (PAYS-BAS) | Active |
| 67114096 | MOVYMIA 20 microgrammes/80 microlitres, solution injectable | Solution injectable | STADA ARZNEIMITTEL AG | Active |
| 66987514 | TERIPARATIDE BIOGARAN 20 microgrammes/80 microlitres, solution injectable en stylo prérem… | Solution injectable | BIOGARAN | Active |
| 68681263 | TERROSA 20 microgrammes/80 microlitres, solution injectable | Solution injectable | GEDEON RICHTER | Active |
| 64408915 | SONDELBAY 20 microgrammes/80 microlitres, solution injectable en stylo prérempli | Solution injectable | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 61122200 | FORSTEO 20 microgrammes/80 microlitres, solution injectable en stylo prérempli | Solution injectable | ELI LILLY (PAYS BAS) | Active |
| 65852307 | LIVOGIVA 20 microgrammesg/80 microlitres, solution injectable en stylo prérempli | Solution injectable | THERAMEX IRELAND (IRLANDE) | Active |
| 65578240 | TERROSA 20 microgrammes/80 microlitres, solution injectable en stylo prérempli | Solution injectable | GEDEON RICHTER | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-teriparatide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FORSTEO 20 microgrammes/80 microlitres, solution injectable en stylo prérempli (code CIS 61122200), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> FORSTEO est indiqué chez les adultes.
> Traitement de l'ostéoporose chez les patients à risque élevé de fracture (voir rubrique 5.1) :
> ostéoporose post ménopausique et ostéoporose masculine. Chez les femmes ménopausées, une réduction significative de l'incidence des fractures vertébrales et périphériques, mais non des fractures de la hanche, a été démontrée.

Source : [FORSTEO 20 microgrammes/80 microlitres, solution injectable en stylo prérempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/forsteo-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61122200 ; date d'AMM : 2003-06-10 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-teriparatide-1 -->

## Considérations de Sécurité

- **Maladies en contre-indication (graphe de connaissances, et non texte de notice)** : hypercalcémie, hyperparathyroïdie, néphrocalcinose, lithiase urinaire, ostéosarcome, maladie de Paget osseuse (y compris juvénile), ostéomalacie, rachitisme, ostéodystrophie rénale, ostéite fibreuse, troubles du métabolisme du phosphore, hypotension.
- **Interactions médicamenteuses** (8 entrées, dont 6 interactions médicamenteuses) :
  - Modérées : digoxine, digitoxine, calcitriol (topique), calcipotriol (topique).
  - Mineures : hydrochlorothiazide, furosémide.

Les mises en garde et contre-indications issues de la notice officielle ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour l'ulcère duodénal repose uniquement sur le modèle (niveau L5). Elle n'a ni essai clinique, ni publication, ni lien mécanistique plausible avec l'action osseuse du tériparatide.

<!-- review:begin fr-lic-20261201s-teriparatide-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 8 AMM françaises sont toutes valides (8 sur 8) et le médicament est commercialisé en France. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-teriparatide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Un rationnel biologique crédible reliant l'agonisme PTH1R à la physiopathologie de l'ulcère duodénal, ainsi que des données précliniques.
- Les données détaillées sur le mécanisme d'action.
- Les mises en garde et contre-indications de la notice ANSM, à télécharger depuis le site de l'ANSM.
- La vérification du statut réglementaire actuel du tériparatide en France (8 AMM valides sur 8, médicament commercialisé).

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 8 AMM recensées sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c) |
| 2026-12-01 | puce « 8 AMM toutes valides » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FORSTEO 20 microgrammes/80 microlitres, solution injectable en stylo prérempli est citée | Section sourcée ajoutée | [FORSTEO 20 microgrammes/80 microlitres, solution injectable en stylo prérempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/forsteo-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

