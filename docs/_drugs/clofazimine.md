---
layout: default
title: Clofazimine
parent: Prédiction du modèle uniquement (L5)
nav_order: 184
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "CLOFAZIMINE"
predicted_indications: ["pneumocystosis", "malaria", "gastrin secretion abnormality"]
description: "Clofazimine : nouvelle indication prédite, Pneumocystose (pneumocystosis) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Clofazimine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Clofazimine: Pneumocystose (pneumocystosis)
{: .text-alpha }

## Résumé en Une Phrase

La clofazimine est un antibactérien de la famille des riminophénazines, initialement utilisé dans le traitement de la lèpre (dont la lèpre multibacillaire) et pour le pyoderma gangrenosum.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **pneumocystose**, mais **aucun essai clinique** n'est enregistré et la littérature retrouvée (**3 publications**) ne porte pas réellement sur cette indication.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pneumocystose (pneumocystosis) |
| Score de Prédiction TxGNN | 0.9990 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Clofazimine (traduction non officielle) : « LAMPRENE est un médicament antimycobactérien. […] La clofazimine exerce un effet bactéricide lent sur Mycobacterium leprae (bacille de Hansen). La clofazimine inhibe la croissance mycobactérienne et se lie préférentiellement à l'ADN mycobactérien. La clofazimine exerce également des propriétés anti-inflammatoires dans le traitement des réactions d'érythème noueux lépreux. » Texte original en anglais : "LAMPRENE is an anti-mycobacterial drug. […] Clofazimine exerts a slow bactericidal effect on Mycobacterium leprae (Hansen’s bacillus). Clofazimine inhibits mycobacterial growth and binds preferentially to mycobacterial DNA. Clofazimine also exerts anti-inflammatory properties in treating erythema nodosum leprosum reactions." ([DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250), version du 2026-08-17 ; consulté le 2026-11-19). D'après les connaissances générales, la clofazimine est une riminophénazine dotée d'une activité antimycobactérienne et anti-inflammatoire. Son efficacité est reconnue dans la lèpre, et elle est également utilisée dans les schémas contre la tuberculose résistante à la rifampicine.

Le lien avec la pneumocystose est en revanche **faible**. *Pneumocystis* est un organisme fongique : l'activité antimycobactérienne ne se transpose pas à ce type d'agent. Le score élevé de TxGNN (0,9990) reste une prédiction informatique, sans soutien clinique dans les données compilées pour ce rapport.

Les publications retrouvées concernent la prophylaxie de l'infection à *Mycobacterium avium complex* (MAC) chez des patients atteints du sida, ou des co-infections opportunistes. Ces patients avaient souvent un antécédent de pneumocystose, ce qui explique probablement l'association statistique, mais ces travaux n'évaluent pas la clofazimine comme traitement de la pneumocystose.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [8501340](https://pubmed.ncbi.nlm.nih.gov/8501340/) | 1993 | Essai randomisé ouvert (prophylaxie MAC, non *Pneumocystis*) | J Infect Dis | Évaluation de la clofazimine en prophylaxie de l'infection disséminée à MAC chez 110 patients VIH, dont certains avec antécédent de pneumonie à *P. carinii* ; ne concerne pas le traitement de la pneumocystose |
| [2714863](https://pubmed.ncbi.nlm.nih.gov/2714863/) | 1989 | Rapport de cas | Infection | Patient sidéen avec infection à *M. kansasii* compliquée d'une pneumonie à *P. carinii* ; guérison sous association incluant la clofazimine, puis le triméthoprime-sulfaméthoxazole après l'apparition de la pneumocystose |
| [11363899](https://pubmed.ncbi.nlm.nih.gov/11363899/) | 1996 | Revue | PI Perspective | Mise à jour générale sur les infections opportunistes |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62768220 | LAMPRENE 50 mg, capsule molle | Capsule molle | NOVARTIS PHARMA | Active |
| 67132888 | LAMPRENE 100 mg, capsule molle | Capsule molle | NOVARTIS PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-clofazimine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LAMPRENE 50 mg, capsule molle (code CIS 62768220), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> LAMPRENE 50 mg, capsule molle est indiqué chez les adultes, adolescents (âgés de 15 ans et plus), enfants (âgés de 10 à 14 ans et âgés de moins de 10 ans).
> Traitement des formes multibacillaires de la lèpre (maladie de Hansen) en association avec la dapsone et la rifampicine : index bacillaire ≥ 1+, soit 1 à 10 bacilles ou plus dans 100 champs à l’examen microscopique d’un prélèvement cutané ou, présence de plus de 5 lésions cutanées spécifiques.

Source : [LAMPRENE 50 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62768220/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62768220 ; date d'AMM : 1997-03-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-clofazimine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : maladie hépatique, maladie de la vésicule biliaire, maladie diarrhéique, ulcère gastroduodénal actif, maladie du système digestif, maladie intestinale, infarctus splénique, maladie splénique, hypersplénisme.
- **Interactions médicamenteuses** (100 interactions recensées ; principales ci-dessous) :
  - **Majeures** : cisapride, dolasétron.
  - **Modérées** : famotidine, lopéramide, clarithromycine, lévofloxacine, ondansétron, granisétron, palonosétron, ainsi que de nombreux laxatifs (bisacodyl, picosulfate, macrogol, huile de ricin, lactulose, lactitol, citrate et hydroxyde de magnésium, glycérine, huile minérale).
  - **Mineure** : métronidazole.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles : veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le niveau de preuve est L5 : aucun essai clinique, et la littérature retrouvée ne porte pas sur le traitement de la pneumocystose. Le mécanisme n'offre pas de lien plausible.

<!-- review:begin fr-lic-20261106-clofazimine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le mécanisme n'offre pas de lien plausible, et les AMM françaises sont toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-clofazimine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données sur le mécanisme d'action (DrugBank).
- Les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour l'évaluation de sécurité).
- Des données précliniques *in vitro* ou *in vivo* de la clofazimine contre *Pneumocystis*.

**Autres pistes prédites par TxGNN (à titre informatif) :**
- **Paludisme** (score 0,9960, niveau L4, « question de recherche ») : une étude *in vitro* sur des analogues de la clofazimine suggère une activité antiplasmodiale. Les autres références retrouvées concernent surtout la tuberculose résistante ou d'autres composés, et ne constituent pas une preuve directe. Aucun essai clinique n'est enregistré.
- **Anomalie de la sécrétion de gastrine** (score 0,9957, niveau L5, Hold) : aucune preuve ni justification mécanistique.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et les AMM françaises sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LAMPRENE 50 mg, capsule molle est citée | Section sourcée ajoutée | [LAMPRENE 50 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62768220/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

