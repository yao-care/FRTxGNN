---
layout: default
title: Etonogestrel
parent: Prédiction du modèle uniquement (L5)
nav_order: 307
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "etonogestrel"
predicted_indications: ["amenorrhea (disease)", "breast fibrocystic disease", "apocrine adenosis of breast", "blunt duct adenosis of breast", "benign mammary dysplasia"]
description: "Etonogestrel : nouvelle indication prédite, Aménorrhée (amenorrhea (disease)) (niveau de preuve L5). En France, AMM dans la BDPM : 6 (valides : 5)"
---

# Etonogestrel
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

## Etonogestrel: Aménorrhée (amenorrhea (disease))
{: .text-alpha }

## Résumé en Une Phrase

L'étonogestrel est un progestatif de synthèse, présent dans un implant sous-cutané contraceptif (Nexplanon) et dans un système de diffusion vaginal (anneau contraceptif associé à l'éthinylestradiol).
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**aménorrhée**, mais **aucun essai clinique** n'est enregistré et la seule publication retrouvée n'a aucun lien avec cette indication (protocole d'étude sur la COVID-19).
Cette prédiction repose donc uniquement sur le modèle, sans preuve réelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Aménorrhée (amenorrhea (disease)) |
| Score de Prédiction TxGNN | 0.9984 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 6) |
| Nombre d'AMM | 6 (valides : 5) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Etonogestrel (traduction non officielle) : « L'effet contraceptif de NEXPLANON est obtenu par la suppression de l'ovulation, l'augmentation de la viscosité de la glaire cervicale et des modifications de l'endomètre. » Texte original en anglais : "The contraceptive effect of NEXPLANON is achieved by suppression of ovulation, increased viscosity of the cervical mucus, and alterations in the endometrium." ([DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594), version du 2026-05-28 ; consulté le 2026-11-19). Sur la base des informations connues, l'étonogestrel est un progestatif puissant qui freine l'ovulation et provoque une atrophie de l'endomètre. Ces effets expliquent que l'aménorrhée soit un phénomène bien connu chez les utilisatrices de l'implant.

Cependant, l'aménorrhée est ici un **effet attendu, ou une modification du profil de saignements, liée à la contraception**, et non une maladie à traiter. Le lien avec une véritable indication thérapeutique est donc faible. Dans les aménorrhées d'origine hypothalamique ou fonctionnelle, une suppression purement progestative ne constituerait pas un traitement de fond adapté.

La prédiction est biologiquement plausible, mais elle reflète probablement un effet pharmacologique connu plutôt qu'une opportunité de repositionnement.

Les autres indications prédites (maladie fibrokystique du sein : 0.9961, adénose apocrine : 0.9929, adénose à canaux dilatés : 0.9929, dysplasie mammaire bénigne : 0.9921) sont issues du modèle TxGNN (apprentissage profond). Ces scores peuvent refléter des similarités apprises par le modèle entre maladies apparentées, et non des preuves biologiques. Elles reposent sur l'hypothèse théorique d'un antagonisme progestatif de la prolifération épithéliale induite par les œstrogènes. Aucun essai ni publication n'a été retrouvé pour elles, et elles restent non validées.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

<!-- review:begin fr-lic-20261106-etonogestrel-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le médicament est commercialisé : 6 AMM valides sur 6. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-etonogestrel-1 -->

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [33430924](https://pubmed.ncbi.nlm.nih.gov/33430924/) | 2021 | Protocole d'ECR (sans rapport) | Trials | Protocole d'étude sur BIO101 pour prévenir la détérioration respiratoire dans la pneumonie COVID-19. Sans lien avec l'étonogestrel ni l'aménorrhée ; non retenue comme preuve. |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66845924 | NEXPLANON 68 mg, implant pour usage sous-cutané | Implant | ORGANON FRANCE | Active |
| 63713522 | ETHINYLESTRADIOL/ETONOGESTREL BIOGARAN 15 microgrammes/120 microgrammes/24 heures, systèm… | Système de diffusion | BIOGARAN | Active |
| 62148867 | NUVARING 15 microgrammes/120 microgrammes/24 heures, système de diffusion vaginal | Système de diffusion | ORGANON FRANCE | Active |
| 69356486 | ETORING 15 microgrammes/120 microgrammes/24 heures, système de diffusion vaginal | Système de diffusion | LABORATOIRES MAJORELLE | Active |
| 64231450 | ETONOGESTREL/ETHINYLESTRADIOL VIATRIS 120 microgrammes/15 microgrammes/24 heures, système… | Système de diffusion | VIATRIS SANTE | Active |
| 67294185 | ETHINYLESTRADIOL/ETONOGESTREL ZENTIVA 15 microgrammes/120 microgrammes/ 24 heures, systèm… | Système de diffusion | ZENTIVA FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-etonogestrel-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NEXPLANON 68 mg, implant pour usage sous-cutané (code CIS 66845924), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Contraception.
> La sécurité et l’efficacité ont été établies chez les femmes entre 18 et 40 ans.

Source : [NEXPLANON 68 mg, implant pour usage sous-cutané — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66845924/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66845924 ; date d'AMM : 1999-05-25 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-etonogestrel-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : hypertension, épilepsie, troubles anxieux, porphyries, maladies rénales, maladies hépatiques et de la vésicule biliaire, lupus érythémateux systémique, asthme, diabète (dont acidocétose), hypertriglycéridémie et hyperlipidémies, carcinome mammaire féminin, thrombophlébite, migraine, maladie coronarienne, obésité. Ces éléments sont indicatifs et doivent être confirmés par la notice officielle.
- **Interactions Médicamenteuses** : 117 interactions recensées. Parmi les principales, toutes de niveau modéré : antidiabétiques (acarbose, metformine, glimépiride, chlorpropamide, inhibiteurs de SGLT2 comme canagliflozine, dapagliflozine et empagliflozine, inhibiteurs de la DPP-4 comme alogliptine et saxagliptine, agonistes du GLP-1 comme sémaglutide, dulaglutide et albiglutide, insulines), ainsi qu'aprépitant, clarithromycine et linaclotide.

Les mises en garde et contre-indications de la notice n'ont pas pu être obtenues. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai clinique ni publication pertinente. L'aménorrhée est un effet attendu de la contraception progestative plutôt qu'une maladie à traiter.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications), ce qui bloque actuellement l'évaluation de sécurité
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Préciser si l'aménorrhée visée est une indication thérapeutique réelle (par exemple une aménorrhée pathologique) ou un simple effet de la contraception
- Vérifier les indications d'origine et le statut réglementaire actuel des produits
- Rechercher des études spécifiques à l'étonogestrel dans l'aménorrhée et les pathologies bénignes du sein

<!-- review:begin fr-lic-20261106-etonogestrel-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier les indications d'origine et le statut réglementaire actuel des produits (6 AMM valides sur 6) » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-etonogestrel-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Le médicament est commercialisé : 6 AMM valides sur 6 » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (6 AMM valides sur 6) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NEXPLANON 68 mg, implant pour usage sous-cutané est citée | Section sourcée ajoutée | [NEXPLANON 68 mg, implant pour usage sous-cutané — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66845924/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

