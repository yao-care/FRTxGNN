---
layout: default
title: Letermovir
parent: Prédiction du modèle uniquement (L5)
nav_order: 445
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "letermovir"
predicted_indications: ["vulvovaginal candidiasis"]
description: "Letermovir : nouvelle indication prédite, Candidose vulvovaginale (vulvovaginal candidiasis) (niveau de preuve L5). En France, AMM dans la BDPM : 6 (valides : 6)"
---

# Letermovir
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

## Letermovir: Candidose vulvovaginale (vulvovaginal candidiasis)
{: .text-alpha }

## Résumé en Une Phrase

Le létermovir est un antiviral spécifique du cytomégalovirus (CMV), initialement utilisé pour traiter l'infection à cytomégalovirus.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **candidose vulvovaginale**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Candidose vulvovaginale (vulvovaginal candidiasis) |
| Score de Prédiction TxGNN | 0.9988 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 6 sur 6) |
| Nombre d'AMM | 6 (valides : 6) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Letermovir (traduction non officielle) : « PREVYMIS est un médicament antiviral dirigé contre le CMV. […] Le letermovir inhibe le complexe terminase de l'ADN du CMV (pUL51, pUL56 et pUL89), nécessaire à la maturation et à l'encapsidation de l'ADN viral. La caractérisation biochimique et la microscopie électronique ont démontré que le letermovir affecte la production de génomes de longueur unitaire correcte et interfère avec la maturation des virions. » Texte original en anglais : "PREVYMIS is an antiviral drug against CMV. […] Letermovir inhibits the CMV DNA terminase complex (pUL51, pUL56, and pUL89) which is required for viral DNA processing and packaging. Biochemical characterization and electron microscopy demonstrated that letermovir affects the production of proper unit length genomes and interferes with virion maturation." ([DailyMed: Prevymis (letermovir) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1b49df80-be4f-47e0-a0b7-123f3e69395b), version du 2026-01-14 ; consulté le 2026-11-19). D'après les connaissances générales, le létermovir inhibe le complexe terminase du CMV (sous-unité pUL56), ce qui bloque le clivage et l'encapsidation de l'ADN viral.

Or, les *Candida* sont des champignons dépourvus de cible homologue à cette terminase. Aucune activité antifongique n'est donc attendue, et **aucun lien mécanistique crédible** n'a pu être établi entre l'indication originale et la candidose vulvovaginale.

Le score très élevé (0,9988) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Il n'est pas étayé par des données mécanistiques, précliniques ou cliniques. La compatibilité des voies d'administration n'a pas non plus été évaluée.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67601314 | PREVYMIS 480 mg, comprimé pelliculé | Comprimé pelliculé | MERCK SHARP & DOHME (PAYS-BAS) | Active |
| 67334530 | PREVYMIS 240 mg, comprimé pelliculé | Comprimé pelliculé | MERCK SHARP & DOHME (PAYS-BAS) | Active |
| 62944394 | PREVYMIS 480 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | MERCK SHARP & DOHME (PAYS-BAS) | Active |
| 64591854 | PREVYMIS 240 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | MERCK SHARP & DOHME (PAYS-BAS) | Active |
| 66597304 | PREVYMIS 20 mg, granulés en sachet | Granulés | MERCK SHARP & DOHME (PAYS-BAS) | Active |
| 67216514 | PREVYMIS 120 mg, granulés en sachet | Granulés | MERCK SHARP & DOHME (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-letermovir-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PREVYMIS 480 mg, solution à diluer pour perfusion (code CIS 62944394), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> PREVYMIS est indiqué dans la prophylaxie de la réactivation du cytomégalovirus (CMV) et de la maladie à CMV chez les patients adultes et pédiatriques pesant au moins 15 kg qui sont séropositifs au CMV receveurs \[R+\] d’une greffe allogénique de cellules souches hématopoïétiques (GCSH).
> PREVYMIS est indiqué dans la prophylaxie de la maladie à CMV chez les patients adultes et pédiatriques pesant au moins 40 kg qui sont séronégatifs au CMV et ayant reçu une greffe rénale d’un donneur séropositif au CMV \[D+/R-\].

Source : [PREVYMIS 480 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/prevymis-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62944394 ; date d'AMM : 2018-01-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-letermovir-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 153 interactions recensées. Parmi les principales :
  - **Majeures** : éliglustat, naloxégol, cisapride.
  - **Modérées** : hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone, pioglitazone, aprépitant, oméprazole, lansoprazole, clarithromycine, saxagliptine, glimépiride, chlorpropamide, acétohexamide, naldémédine, nitisinone.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et le mécanisme d'action du létermovir (inhibition de la terminase virale) n'a pas de cible plausible chez les champignons.
- Les données de sécurité issues de la notice sont manquantes, ce qui empêche l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-letermovir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées, et les données de sécurité issues de la notice sont manquantes, ce qui empêche l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-letermovir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice ANSM (mises en garde et contre-indications) pour le criblage de sécurité
- Données détaillées sur le mécanisme d'action
- Données précliniques *in vitro* démontrant une éventuelle activité antifongique sur *Candida*
- Évaluation de la compatibilité des voies d'administration pour une indication vulvovaginale
- Clarification du statut réglementaire en France

<!-- review:begin fr-lic-20261106-letermovir-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-letermovir-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es AMM françaises sont toutes annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Prevymis (letermovir) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1b49df80-be4f-47e0-a0b7-123f3e69395b) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PREVYMIS 480 mg, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [PREVYMIS 480 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/prevymis-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

