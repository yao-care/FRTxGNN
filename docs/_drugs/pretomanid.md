---
layout: default
title: Pretomanid
parent: Prédiction du modèle uniquement (L5)
nav_order: 628
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Pretomanid : nouvelle indication prédite, Candidose (niveau de preuve L5). Indication d'origine : Non renseignée dans l'AMM française (tuberculose pharmacorésistante d…"
monitor_inn: "pretomanid"
predicted_indications: ["candidiasis", "leprosy", "coronary artery disease", "myocardial ischemia", "anomalous left coronary artery from the pulmonary artery"]
---

# Pretomanid
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **5** 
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

## Prétomanide : De l'indication d'origine non précisée à la candidose
{: .text-alpha }

## Résumé en Une Phrase

La prétomanide est un antibactérien de la famille des nitroimidazooxazines. Les publications compilées la décrivent comme utilisée dans le schéma BPaL/BPaLM (avec bédaquiline et linézolide) contre la tuberculose pharmacorésistante. L'indication d'origine n'est pas renseignée dans l'AMM française.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **candidose**, mais **aucun essai clinique** et **aucune publication** ne soutiennent cette direction : il s'agit d'une prédiction purement informatique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans l'AMM française (tuberculose pharmacorésistante d'après la littérature) |
| Nouvelle Indication Prédite | Candidose |
| Score de Prédiction TxGNN | 0,9969 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Pretomanid (traduction non officielle) : « Le prétomanid est un médicament antimycobactérien de la classe des nitroimidazooxazines. […] Pretomanid Tablet est un médicament antimycobactérien de la classe des nitroimidazooxazines. Le prétomanid tue les M. tuberculosis en réplication active en inhibant la biosynthèse des acides mycoliques, bloquant ainsi la production de la paroi cellulaire. En conditions anaérobies, contre les bactéries non réplicatives, le prétomanid agit comme un poison respiratoire après libération d'oxyde nitrique. » Texte original en anglais : "Pretomanid is a nitroimidazooxazine antimycobacterial drug. […] Pretomanid Tablet is a nitroimidazooxazine antimycobacterial drug. Pretomanid kills actively replicating M. tuberculosis by inhibiting mycolic acid biosynthesis, thereby blocking cell wall production. Under anaerobic conditions, against non-replicating bacteria, pretomanid acts as a respiratory poison following nitric oxide release." ([DailyMed: pretomanid prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1906fc9-cb3c-4e13-8a4a-da76100c1bf3), version du 2024-11-15 ; consulté le 2026-11-19). D'après les connaissances générales, la prétomanide est une prodrogue activée chez les mycobactéries par la nitroréductase dépendante de la déazaflavine (Ddn), qui requiert le cofacteur F420.

**Cette prédiction est en réalité peu plausible sur le plan biologique.** Les champignons comme *Candida* ne possèdent pas cette voie d'activation. Aucun lien mécanistique n'est étayé par les données disponibles, et le score élevé du modèle TxGNN (apprentissage profond) (0,9969) peut refléter des similitudes apprises par le modèle entre maladies apparentées, pas une preuve biologique.

À titre de comparaison, d'autres prédictions du modèle sont examinées ci-dessous :

- **Lèpre** (score 0,9927) : *Mycobacterium leprae* est proche de *M. tuberculosis*, donc un rationnel existe en principe. Toutefois, son génome très réduit pourrait ne plus contenir la voie F420/Ddn, ce qui reste à vérifier. Les huit publications récupérées concernent toutes la tuberculose pharmacorésistante et aucune ne traite de la lèpre.
- **Maladie coronarienne, ischémie myocardique, naissance anormale de l'artère coronaire gauche depuis l'artère pulmonaire** (scores 0,9925, 0,9917 et 0,9908) : aucun lien pharmacologique, probablement des associations artéfactuelles du modèle.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la candidose.

Pour information, les publications récupérées pour la lèpre (deuxième prédiction) portent uniquement sur la tuberculose pharmacorésistante et ne constituent pas une preuve pour la lèpre ni pour la candidose.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63915869 | DOVPRELA 200 mg, comprimé | Comprimé | MYLAN IRE HEALTHCARE (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Titulaire : Mylan Ireland Healthcare (Irlande).

<!-- review:begin fr-lic-20261106-pretomanid-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Titulaire : Mylan Ireland Healthcare (Irlande). L'unique AMM est annulée : le médicament n'est actuellement pas commercialisé en France sous cette AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pretomanid-1 -->

<!-- review:begin fr-lsmpc-20261225-pretomanid-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DOVPRELA 200 mg, comprimé (code CIS 63915869), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Dovprela est indiqué en association avec la bédaquiline, le linézolide et la moxifloxacine dans le traitement
> – des adultes atteints de tuberculose (TB) pulmonaire due au Mycobacterium tuberculosis résistante à la rifampicine, avec ou sans résistance à l’isoniazide.

Source : [DOVPRELA 200 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/dovprela-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 63915869 ; date d'AMM : 2020-07-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pretomanid-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

**Interactions médicamenteuses** (14 interactions recensées) :

- **Majeures** : dexaméthasone, lumacaftor, apalutamide, dabrafénib, mitotane, lorlatinib, enzalutamide
- **Modérées** : empagliflozine, sitagliptine, somatropine, somatrem, baricitinib, clofarabine, méthotrexate

Plusieurs interactions majeures concernent des inducteurs enzymatiques ou des médicaments à métabolisme complexe. Toute utilisation exploratoire nécessiterait une revue pharmacologique approfondie.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication. Le mécanisme d'action de la prétomanide, spécifique des mycobactéries, rend une activité antifongique biologiquement improbable.
- Les données de sécurité de la notice manquent (lacune bloquante).

<!-- review:begin fr-lic-20261106-pretomanid-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les données de sécurité de la notice manquent (lacune bloquante) et l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pretomanid-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde et contre-indications) auprès de l'ANSM
- Obtenir les données sur le mécanisme d'action (par exemple via DrugBank)
- Réaliser des tests précliniques *in vitro* d'activité antifongique contre *Candida* avant tout autre investissement
- Si l'on souhaite explorer une piste plus plausible, vérifier la présence de la voie F420/Ddn chez *M. leprae* avant d'envisager la lèpre
- Clarifier la situation réglementaire et l'indication d'origine

<!-- review:begin fr-lic-20261106-pretomanid-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire (AMM annulée) et l'indication d'origine » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pretomanid-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « L'unique AMM est annulée : le médicament n'est actuellement pas commercialisé en France sous cette AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: pretomanid prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1906fc9-cb3c-4e13-8a4a-da76100c1bf3) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DOVPRELA 200 mg, comprimé est citée | Section sourcée ajoutée | [DOVPRELA 200 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/dovprela-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

