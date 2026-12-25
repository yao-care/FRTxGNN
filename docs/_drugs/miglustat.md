---
layout: default
title: Miglustat
parent: Prédiction du modèle uniquement (L5)
nav_order: 500
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "MIGLUSTAT"
predicted_indications: ["autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease", "Krabbe disease", "metachromatic leukodystrophy", "Wolman disease with hypolipoproteinemia and acanthocytosis", "encephalopathy due to prosaposin deficiency", "Tay-Sachs disease", "benign neoplasm of adrenal gland", "recessive X-linked ichthyosis", "fatty acid hydroxylase-associated neurodegeneration"]
description: "Miglustat : nouvelle indication prédite, Autosomal ichthyosis syndrome with fatal disease course (niveau de preuve L5). En France, AMM dans la BDPM : 7 (valides : 7)"
---

# Miglustat
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **10** 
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

## Miglustat: Autosomal ichthyosis syndrome with fatal disease course
{: .text-alpha }

## Résumé en Une Phrase

Miglustat est un inhibiteur de la glucosylcéramide synthase, initialement utilisé pour le traitement de la maladie de Gaucher et de la maladie de Niemann-Pick.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **maladie de Tay-Sachs** (la prédiction la mieux étayée parmi les dix candidates), avec **4 essais cliniques** et **11 publications** soutenant actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Autosomal ichthyosis syndrome with fatal disease course |
| Score de Prédiction TxGNN | 0.9983 |
| Niveau de Preuve | L5 (selon la grille du dossier ; à nuancer, voir ci-dessous) |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 7) |
| Nombre d'AMM | 7 (valides : 7) |
| Décision Recommandée | Hold |

> **Note sur le choix de l'indication :** la première indication prédite par le modèle (ichtyose autosomique, score 0,9983) ne dispose d'aucune preuve clinique ni bibliographique. La maladie de Tay-Sachs, 7ᵉ du classement, est la seule candidate pour laquelle des données réelles existent ; elle est donc retenue pour ce rapport. Les autres prédictions sont résumées plus bas.

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Miglustat (traduction non officielle) : « La maladie de Gaucher de type 1 est causée par un déficit fonctionnel en glucocérébrosidase, l'enzyme qui assure la dégradation du glycosphingolipide glucosylcéramide. Le miglustat agit comme un inhibiteur compétitif et réversible de l'enzyme glucosylcéramide synthase, l'enzyme initiale d'une série de réactions aboutissant à la synthèse de la plupart des glycosphingolipides. » Texte original en anglais : "Type 1 Gaucher disease is caused by a functional deficiency of glucocerebrosidase, the enzyme that mediates the degradation of the glycosphingolipid glucosylceramide. Miglustat functions as a competitive and reversible inhibitor of the enzyme glucosylceramide synthase, the initial enzyme in a series of reactions which results in the synthesis of most glycosphingolipids." ([DailyMed: Yargesa (miglustat) prescribing information, Edenbridge Pharmaceuticals LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b371dfe-e2b0-47fe-b677-a7bde7149f87), version du 2025-12-17 ; consulté le 2026-11-19). Sur la base des informations connues, miglustat inhibe la glucosylcéramide synthase (gène UGCG), enzyme clé de la synthèse des glycosphingolipides. Son efficacité dans la maladie de Gaucher de type 1 est établie. C'est le principe de la thérapie par réduction de substrat.

Dans la maladie de Tay-Sachs, un déficit en hexosaminidase A provoque l'accumulation du ganglioside GM2 dans les neurones. En réduisant la synthèse en amont des glycosphingolipides, miglustat pourrait diminuer la quantité de substrat à dégrader. Il traverse aussi la barrière hémato-encéphalique, ce qui est pertinent pour une maladie neuronopathique. La logique mécanistique est donc cohérente avec l'indication d'origine.

Les données disponibles tempèrent toutefois cet espoir. Une étude de cas de deux patients atteints de la forme infantile n'a pas montré d'arrêt de la détérioration neurologique, malgré une concentration significative du médicament dans le liquide céphalorachidien. Une revue de 2026 évoque d'ailleurs les « limites du repositionnement ».

<!-- review:begin fr-lic-20261106-miglustat-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Deux autres AMM annulées existent (OPFOLDA 65 mg, YARGESA 100 mg). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-miglustat-1 -->

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00672022](https://clinicaltrials.gov/study/NCT00672022) | Phase 3 | Terminé | 10 | Pharmacocinétique, sécurité et tolérance dans la gangliosidose à GM2 infantile ; étude centrée sur la faisabilité, non sur l'efficacité |
| [NCT03822013](https://clinicaltrials.gov/study/NCT03822013) | Phase 3 | Arrêté | 30 | Effets de miglustat sur les symptômes neurologiques et systémiques des formes infantiles de Sandhoff et Tay-Sachs ; arrêt précoce |
| [NCT02030015](https://clinicaltrials.gov/study/NCT02030015) | Phase 4 | Arrêté | 16 | Schéma entéral synergique (miglustat + régime cétogène) dans les gangliosidoses ; l'apport de miglustat seul ne peut être isolé |
| [NCT00418847](https://clinicaltrials.gov/study/NCT00418847) | Phase 2 | Terminé | 5 | Pharmacocinétique et tolérance dans la gangliosidose à GM2 juvénile ; effectif très faible |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [19346952](https://pubmed.ncbi.nlm.nih.gov/19346952/) | 2009 | ECR | Genetics in Medicine | Étude randomisée de 12 mois (suivi prolongé de 24 mois) sur la sécurité et l'efficacité de miglustat dans la maladie de Tay-Sachs à début tardif |
| [37209042](https://pubmed.ncbi.nlm.nih.gov/37209042/) | 2023 | Revue systématique | European Journal of Neurology | Évaluation de l'efficacité et de la sécurité de miglustat dans la gangliosidose à GM2, les études antérieures étant jugées incohérentes |
| [16434676](https://pubmed.ncbi.nlm.nih.gov/16434676/) | 2006 | Série de cas | Neurology | Deux patients infantiles : pas d'arrêt de la détérioration neurologique, mais concentration notable dans le LCR et prévention de la macrocéphalie |
| [42794762](https://pubmed.ncbi.nlm.nih.gov/42794762/) | 2026 | Revue | Int J Mol Sci | Justification biologique, preuves cliniques et limites du repositionnement de miglustat dans les maladies lysosomales neuronopathiques |
| [30743792](https://pubmed.ncbi.nlm.nih.gov/30743792/) | 2009 | Revue | Expert Rev Endocrinol Metab | Thérapie par réduction de substrat dans les maladies à stockage de glycosphingolipides cérébraux |
| [16763917](https://pubmed.ncbi.nlm.nih.gov/16763917/) | 2006 | Revue | J Inherit Metab Dis | Thérapie par réduction de substrat des maladies à stockage de glycosphingolipides, à partir de l'expérience dans la maladie de Gaucher |
| [30524313](https://pubmed.ncbi.nlm.nih.gov/30524313/) | 2018 | Revue | Frontiers in Physiology | Nouvelles approches thérapeutiques dans la maladie de Tay-Sachs |
| [18618288](https://pubmed.ncbi.nlm.nih.gov/18618288/) | 2008 | Étude pilote (cohorte) | J Inherit Metab Dis | Tests neurocognitifs dans la forme tardive, pour évaluer un critère de jugement utilisable en essai thérapeutique |
| [28476546](https://pubmed.ncbi.nlm.nih.gov/28476546/) | 2017 | Revue d'histoire naturelle | Mol Genet Metab | Chronologie clinique des gangliosidoses infantiles ; la réduction de substrat par miglustat est limitée par les effets digestifs |
| [12808890](https://pubmed.ncbi.nlm.nih.gov/12808890/) | 2003 | Profil de médicament | Curr Opin Investig Drugs | Développement de miglustat, notamment dans Tay-Sachs, Fabry et Niemann-Pick de type C |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61255179 | MIGLUSTAT GEN.ORPH 100 mg, gélule | Gélule | GEN.ORPH | Active |
| 64394668 | MIGLUSTAT BLUEFISH 100 mg, gélule | Gélule | BLUEFISH PHARMACEUTICALS (SUEDE) | Active |
| 62931799 | MIGLUSTAT DIPHARMA 100 mg, gélule | Gélule | DIPHARMA ARZNEIMITTEL (ALLEMAGNE) | Active |
| 66036869 | MIGLUSTAT ACCORD 100 mg, gélule | Gélule | ACCORD HEALTHCARE FRANCE | Active |
| 65793983 | ZAVESCA 100 mg, gélule | Gélule | JANSSEN CILAG INTERNATIONAL NV | Active |
| 61479921 | OPFOLDA 65 mg, gélule | Gélule | AMICUS THERAPEUTICS EUROPE (IRLANDE) | Active |
| 68836272 | YARGESA 100 mg, gélule | Gélule | PIRAMAL CRITICAL CARE (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-miglustat-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MIGLUSTAT GEN.ORPH 100 mg, gélule (code CIS 61255179), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Veanibek est indiqué pour le traitement par voie orale des patients adultes atteints de la maladie de Gaucher de type 1 légère à modérée. Veanibek ne doit être utilisé que pour le traitement des patients chez lesquels la thérapie de remplacement enzymatique ne convient pas (voir rubriques 4.4 et 5.1).

Source : [MIGLUSTAT GEN.ORPH 100 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/miglustat-genorph-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61255179 ; date d'AMM : 2017-11-10 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-miglustat-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie du système nerveux périphérique, neuropathie périphérique, insuffisance rénale.
- **Interactions médicamenteuses** : 2 interactions recensées. L'imiglucérase présente une interaction de niveau modéré. L'autre entrée correspond à la cible pharmacologique de miglustat (glucosylcéramide synthase, UGCG), et non à une interaction médicamenteuse cliniquement documentée.
- **Tolérance digestive** : la littérature signale des effets indésirables gastro-intestinaux limitant l'usage chez les nourrissons.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité complètes.

## Autres Prédictions du Modèle (sans preuve clinique)

Les neuf autres candidates n'ont ni essai clinique ni publication associés (niveau L5, recommandation Hold).

| Maladie prédite | Score TxGNN | Plausibilité mécanistique |
|------|------|------|
| Ichtyose autosomique syndromique à évolution fatale | 0,9983 | Hypothétique (métabolisme des céramides épidermiques) |
| Maladie de stockage des esters de cholestérol | 0,9982 | Faible (substrats non glycosphingolipidiques) |
| Maladie de Krabbe | 0,9978 | Plausible (réduction de substrat) |
| Leucodystrophie métachromatique | 0,9977 | Plausible (voie des glycosphingolipides) |
| Maladie de Wolman | 0,9976 | Faible |
| Encéphalopathie par déficit en prosaposine | 0,9975 | Plausible |
| Tumeur bénigne de la surrénale | 0,9974 | Aucune justification claire |
| Ichtyose récessive liée à l'X | 0,9973 | Indirecte et spéculative |
| Neurodégénérescence associée à la FA2H | 0,9972 | Voie liée, sens du bénéfice incertain |

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Pour la maladie de Tay-Sachs, la justification mécanistique est solide et un programme clinique existe. Toutefois, les essais sont petits (5 à 30 patients), centrés sur la pharmacocinétique et la tolérance, ou arrêtés précocement. Les données de cas disponibles ne montrent pas d'arrêt de la progression neurologique. Le niveau L1 attribué par la grille repose sur la présence d'un essai de phase 3 terminé, mais cet essai n'est pas confirmatoire ; le niveau de preuve réel est inférieur.
- La sécurité n'a pas pu être évaluée à partir de la notice (lacune bloquante).

<!-- review:begin fr-lic-20261106-miglustat-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 7 AMM françaises sont toutes annulées, et la sécurité n'a pas pu être évaluée à partir de la notice (lacune bloquante). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-miglustat-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération des mises en garde et contre-indications officielles (notice ANSM)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Analyse des résultats de l'ECR de 2009 et de la revue systématique de 2023 sur l'efficacité réelle dans les gangliosidoses à GM2
- Clarification du statut réglementaire en France (raisons des annulations d'AMM, accès éventuel par autorisation d'accès compassionnel)
- Évaluation du profil de tolérance (effets digestifs, neuropathie périphérique, fonction rénale) dans les populations pédiatriques ciblées

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Deux autres AMM annulées existent (OPFOLDA 65 mg, YARGESA 100 mg) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « es 7 AMM françaises sont toutes annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Yargesa (miglustat) prescribing information, Edenbridge Pharmaceuticals LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b371dfe-e2b0-47fe-b677-a7bde7149f87) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MIGLUSTAT GEN.ORPH 100 mg, gélule est citée | Section sourcée ajoutée | [MIGLUSTAT GEN.ORPH 100 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/miglustat-genorph-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

