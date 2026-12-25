---
layout: default
title: Erdafitinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 292
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Erdafitinib : nouvelle indication prédite, Hypertension pulmonaire (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées"
monitor_inn: "ERDAFITINIB"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "amenorrhea (disease)", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "brachydactyly-syndactyly syndrome"]
---

# Erdafitinib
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

## Erdafitinib : De l'indication d'origine non documentée à l'Hypertension Pulmonaire
{: .text-alpha }

## Resume en Une Phrase

Erdafitinib est un inhibiteur de tyrosine kinase des récepteurs FGFR (FGFR1 à 4). Les données compilées pour ce rapport ne précisent pas son indication d'origine en France, les textes d'indication des AMM étant vides.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypertension pulmonaire**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées |
| Nouvelle Indication Predite | Hypertension pulmonaire |
| Score de Prediction TxGNN | 0,9938 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Decision Recommandee | Hold |

## Pourquoi Cette Prediction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Erdafitinib (traduction non officielle) : « L'erdafitinib est un inhibiteur de kinases qui se lie à FGFR1, FGFR2, FGFR3 et FGFR4 et en inhibe l'activité enzymatique, d'après les données in vitro. L'erdafitinib a inhibé la phosphorylation et la signalisation des FGFR et a diminué la viabilité cellulaire dans des lignées cellulaires exprimant des altérations génétiques des FGFR, notamment des mutations ponctuelles, des amplifications et des fusions. » Texte original en anglais : "Erdafitinib is a kinase inhibitor that binds to and inhibits enzymatic activity of FGFR1, FGFR2, FGFR3 and FGFR4 based on in vitro data. Erdafitinib inhibited FGFR phosphorylation and signaling and decreased cell viability in cell lines expressing FGFR genetic alterations, including point mutations, amplifications, and fusions." ([DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee), version du 2025-10-24 ; consulté le 2026-11-19). D'après les connaissances générales, l'erdafitinib est un inhibiteur pan-FGFR (FGFR1-4). Son indication d'origine n'a pas pu être extraite des AMM françaises.

La voie de signalisation FGF/FGFR a été impliquée dans le remodelage vasculaire pulmonaire ainsi que dans la prolifération des cellules musculaires lisses et endothéliales. Un lien hypothétique existe donc avec l'hypertension pulmonaire. Des inhibiteurs de kinases à spectre plus large (par exemple l'imatinib) ont été explorés dans l'hypertension artérielle pulmonaire, mais cela ne constitue pas une preuve pour l'erdafitinib.

Ce lien repose uniquement sur le score de prédiction TxGNN. De plus, l'inhibition de FGFR s'accompagne de préoccupations de sécurité (hyperphosphatémie, toxicité oculaire, entre autres) qui devraient être évaluées dans cette population.

## Informations de Marche en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66039107 | BALVERSA 3 mg, comprimés pelliculés | Comprimé pelliculé | JANSSEN CILAG INTERNATIONAL NV | Active |
| 65760218 | BALVERSA 4 mg, comprimés pelliculés | Comprimé pelliculé | JANSSEN CILAG INTERNATIONAL NV | Active |
| 60039171 | BALVERSA 5 mg, comprimé pelliculé | Comprimé pelliculé | JANSSEN CILAG INTERNATIONAL NV | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-erdafitinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de BALVERSA 5 mg, comprimé pelliculé (code CIS 60039171), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Balversa est indiqué en monothérapie pour le traitement des patients adultes atteints de carcinome urothélial (CU) non résécable ou métastatique, présentant des altérations génétiques du FGFR3 sensibles au traitement et qui ont précédemment reçu au moins une ligne de traitement contenant un inhibiteur de PD-1 ou de PD-L1 dans le cadre d'un traitement non résécable ou métastatique (voir rubrique 5.1).

Source : [BALVERSA 5 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/balversa-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60039171 ; date d'AMM : 2024-08-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-erdafitinib-1 -->

## Cytotoxicite

| Element | Contenu |
|------|------|
| Classification de Cytotoxicite | Thérapie ciblée (inhibiteur de tyrosine kinase pan-FGFR) |
| Risque de Myelosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Emetogenicite | Veuillez consulter les mises en garde et précautions de la notice |
| Elements de Surveillance | Phosphatémie, examen ophtalmologique ; autres paramètres à consulter dans la notice |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considerations de Securite

- **Interactions Médicamenteuses** : 100 interactions ont été recensées (échantillon de 20 affiché dans les données compilées).
  - **Majeures** : cholécalciférol, dexaméthasone, phosphate de calcium, calcifédiol, calcitriol, acétate de calcium, clarithromycine, oxyde de magnésium, sulfate de magnésium, chlorure de magnésium.
  - **Modérées** : metformine, lopéramide, saxagliptine, éliglustat, empagliflozine, linagliptine, naldémédine, naloxégol, prucalopride, rifaximine.
- **Point d'attention** : plusieurs interactions majeures concernent des suppléments de calcium, de vitamine D et de magnésium, ce qui est cohérent avec le risque d'hyperphosphatémie lié à la classe des inhibiteurs de FGFR.
- Les mises en garde principales et les contre-indications de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations de sécurité.

## Conclusion et Prochaines Etapes

**Decision : Hold**

**Justification :**
La prédiction repose uniquement sur le score TxGNN (niveau de preuve L5), sans essai clinique ni publication spécifique. Les données de sécurité de la notice sont absentes, ce qui bloque l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-erdafitinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées et les données de sécurité de la notice sont absentes, ce qui bloque l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-erdafitinib-1 -->

**Pour avancer, les elements suivants sont necessaires :**
- Récupérer et analyser la notice officielle (mises en garde et contre-indications) depuis le site de l'ANSM
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Mener une revue de la littérature préclinique sur FGFR et l'hypertension pulmonaire
- Évaluer le profil de sécurité (hyperphosphatémie, toxicité oculaire) dans cette population
- Clarifier l'indication d'origine et le statut réglementaire actuel du produit

---

### Autres prédictions du modèle (à titre informatif)

Toutes ces prédictions sont de niveau L5 avec une décision **Hold**.

| Rang | Indication prédite | Score TxGNN | Remarque |
|------|------|------|------|
| 2 | Cardiopathie cyphoscoliotique | 0,9927 | Aucun lien mécanistique identifiable ; association probablement liée au réseau (via l'hypertension pulmonaire) |
| 3 | Aménorrhée | 0,9926 | Aucun lien mécanistique crédible ; l'hyperphosphatémie est un effet indésirable, non un rationnel thérapeutique |
| 4 | Polyarthrite rhumatoïde | 0,9925 | Hypothèse plausible mais non validée (activation des fibroblastes synoviaux, angiogenèse) ; la seule publication (PMID [31862477](https://pubmed.ncbi.nlm.nih.gov/31862477/), revue générale de 2020 sur les inhibiteurs de kinases approuvés par la FDA) est un contexte indirect |
| 5 | Sclérose latérale amyotrophique | 0,9906 | Sens de l'effet incertain, l'inhibition de FGFR pouvant être neutre ou délétère ; pénétration du SNC non caractérisée |
| 6 | Syndrome brachydactylie-syndactylie | 0,9903 | Lien conceptuel avec le développement des membres ; questions de sécurité importantes (effets squelettiques, développementaux, grossesse) |

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es AMM françaises sont toutes annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de BALVERSA 5 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [BALVERSA 5 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/balversa-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

