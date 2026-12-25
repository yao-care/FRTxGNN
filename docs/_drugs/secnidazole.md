---
layout: default
title: Secnidazole
parent: Prédiction du modèle uniquement (L5)
nav_order: 695
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "SECNIDAZOLE"
predicted_indications: ["postmenopausal atrophic vaginitis", "ulceration of vulva", "vaginal discharge", "vulvar neoplasm", "leukoplakia of vagina", "vulvovaginal candidiasis"]
description: "Secnidazole : nouvelle indication prédite, Vaginite atrophique postménopausique (postmenopausal atrophic vaginitis) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données local…"
---

# Secnidazole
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

## Secnidazole: Vaginite atrophique postménopausique (postmenopausal atrophic vaginitis)
{: .text-alpha }

## Résumé en Une Phrase

Le sécnidazole est un antimicrobien de la famille des 5-nitroimidazoles, initialement utilisé contre les infections vaginales et parasitaires (vaginose bactérienne, trichomonase, giardiase).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **vaginite atrophique postménopausique**, avec un score très élevé.
Aucun essai clinique ni aucune publication ne soutient toutefois cette prédiction : **0 essai clinique** et **0 publication**.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Vaginite atrophique postménopausique (postmenopausal atrophic vaginitis) |
| Score de Prédiction TxGNN | 0.9970 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Secnidazole (traduction non officielle) : « SOLOSEC est un médicament antimicrobien de la classe des nitroimidazolés. […] Le secnidazole, comme les autres 5-nitroimidazolés, pénètre dans les cellules bactériennes et de Trichomonas, où le groupement nitro est réduit par une ou plusieurs enzymes nitroréductases, ce qui conduit à la production d'anions radicalaires et d'une série d'intermédiaires, à une déplétion en thiols, à des lésions de l'ADN et à la mort des isolats sensibles de bactéries à Gram positif, de bactéries à Gram négatif et de T. vaginalis. » Texte original en anglais : "SOLOSEC is a nitroimidazole antimicrobial drug. […] Secnidazole, like other 5-nitroimidazoles, enters the bacterial and Trichomonas cells where the nitro group is reduced by nitroreductase enzyme(s) leading to the production of radical anions and a series of intermediates, depletion of thiols, DNA damage, and death of susceptible isolates of Gram positive bacteria, Gram negative bacteria and T. vaginalis." ([DailyMed: Solosec (secnidazole) prescribing information, Evofem Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=056485b6-8bba-4a21-ae00-cdb4e7ae4bfa), version du 2026-10-30 ; consulté le 2026-11-19). D'après les connaissances générales sur la classe, le sécnidazole est un 5-nitroimidazole. Son groupement nitro est activé par réduction chez les micro-organismes anaérobies et les protozoaires, ce qui endommage leur ADN. Son efficacité est établie dans les infections vaginales d'origine microbienne ou parasitaire.

Le score élevé du modèle reflète vraisemblablement la proximité, dans le réseau de connaissances, avec les indications vaginales déjà reconnues (vaginite, vulvovaginite). Cette proximité anatomique ne constitue pas un argument pharmacologique. La vaginite atrophique est causée par la carence en œstrogènes après la ménopause, et non par une infection. L'activité antimicrobienne du sécnidazole n'a donc pas de lien mécanistique plausible avec la physiopathologie de cette maladie.

Cette prédiction doit être considérée comme un artefact probable du modèle et non comme une piste thérapeutique crédible en l'état.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63820798 | SECNOL 2 g, granulés en sachet-dose | Granulés | SUBSTIPHARM | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

La disponibilité du produit en France devrait donc être vérifiée avant toute réflexion sur un usage ultérieur.

<!-- review:begin fr-lic-20261106-secnidazole-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La seule AMM connue est annulée. La disponibilité du produit en France devrait donc être vérifiée avant toute réflexion sur un usage ultérieur. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-secnidazole-1 -->

<!-- review:begin fr-lsmpc-20261225-secnidazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SECNOL 2 g, granulés en sachet-dose (code CIS 63820798), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> SECNOL 2 g, granulés en sachet-dose est indiqué dans le traitement des infections suivantes (voir rubriques 4.4 et 5.1) :
> · Urétrites et vaginites à Trichomonas vaginalis,
> · Vaginoses bactériennes (voir rubrique 4.4 « Vaginoses bactériennes »),
> · Amibiase intestinale,
> · Amibiase hépatique,
> · Giardiase.

Source : [SECNOL 2 g, granulés en sachet-dose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63820798/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63820798 ; date d'AMM : 1991-03-13 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-secnidazole-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 92 interactions ont été recensées, toutes les 20 premières étant de niveau modéré. Les principales concernent :
  - les autres nitroimidazoles (métronidazole, tinidazole), avec un risque de duplication thérapeutique ;
  - les statines (rosuvastatine, simvastatine, atorvastatine) ;
  - l'amiodarone ;
  - la lévodopa ;
  - des anticancéreux (paclitaxel, carboplatine, bortézomib, cabazitaxel, brentuximab védotin, trastuzumab emtansine, carfilzomib) ;
  - l'adalimumab, le certolizumab pégol et l'auranofine ;
  - le picosulfate et les iodures radioactifs (I-123, I-131).

Pour les mises en garde et les contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le score de prédiction est très élevé (0,9970), mais il n'existe aucun essai clinique ni publication, et le lien mécanistique avec une maladie hormonale non infectieuse est inexistant (niveau de preuve L5).
- Les données de sécurité issues de la notice ne sont pas disponibles.

<!-- review:begin fr-lic-20261106-secnidazole-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée et les données de sécurité issues de la notice ne sont pas disponibles. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-secnidazole-2 -->

À titre d'information, parmi les autres prédictions du modèle, le « pertes vaginales » est la mieux documentée (plusieurs essais de phase 3 et méta-analyses). Ces preuves reflètent surtout les indications déjà connues (vaginose bactérienne, trichomonase) et non une véritable nouvelle maladie. Elles ne soutiennent donc pas la prédiction retenue ici.

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir et analyser la notice officielle (mises en garde, contre-indications) auprès de l'ANSM ;
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank) ;
- Rechercher d'éventuelles preuves précliniques ou cliniques spécifiques à la vaginite atrophique, en l'absence desquelles l'hypothèse ne devrait pas être poursuivie ;

<!-- review:begin fr-lic-20261106-secnidazole-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Rechercher d'éventuelles preuves précliniques ou cliniques spécifiques à la vaginite atrophique, en l'absence desquelles l'hypothèse ne devrait pas être poursuivie ; / Vérifier la disponibilité réelle du produit en France, compte tenu de l'annulation de l'AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-secnidazole-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « La seule AMM connue est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « 'AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Vérifier la disponibilité réelle du produit en France, compte tenu de l'annulation de l'AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Solosec (secnidazole) prescribing information, Evofem Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=056485b6-8bba-4a21-ae00-cdb4e7ae4bfa) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SECNOL 2 g, granulés en sachet-dose est citée | Section sourcée ajoutée | [SECNOL 2 g, granulés en sachet-dose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63820798/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

