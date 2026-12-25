---
layout: default
title: Propylthiouracil
parent: Preuves modérées (L3-L4)
nav_order: 638
evidence_level: L4
indication_count: 2
last_modified_at: 2026-12-25
description: "Propylthiouracil : nouvelle indication prédite, Résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta des hormones thyroïdiennes (niveau de preuve L4). Indication d'origine : Hyperthyroïdie, maladie de Basedow…"
monitor_inn: "propylthiouracil"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
---

# Propylthiouracil
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **2** 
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

## Propylthiouracile : De l'hyperthyroïdie à la Résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta des hormones thyroïdiennes
{: .text-alpha }

## Résumé en Une Phrase

Le propylthiouracile (PTU) est un antithyroïdien de synthèse, initialement utilisé dans l'hyperthyroïdie, la maladie de Basedow, la thyrotoxicose et la crise thyrotoxique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta**, mais **aucun essai clinique** n'est enregistré et la littérature disponible (**4 publications**) se limite à des modèles murins et à des cas cliniques, sans évaluation du PTU comme traitement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Hyperthyroïdie, maladie de Basedow, thyrotoxicose, crise thyrotoxique (le texte d'indication de l'AMM n'est pas renseigné) |
| Nouvelle Indication Prédite | Résistance aux hormones thyroïdiennes due à une mutation du récepteur bêta des hormones thyroïdiennes |
| Score de Prédiction TxGNN | 0,9966 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Propylthiouracil (traduction non officielle) : « Le propylthiouracile inhibe la synthèse des hormones thyroïdiennes et est donc efficace dans le traitement de l'hyperthyroïdie. Le médicament n'inactive pas la thyroxine et la triiodothyronine existantes stockées dans la thyroïde ou circulant dans le sang, et n'interfère pas non plus avec l'efficacité des hormones thyroïdiennes administrées par voie orale ou injectable. » Texte original en anglais : "Propylthiouracil inhibits the synthesis of thyroid hormones and thus is effective in the treatment of hyperthyroidism. The drug does not inactivate existing thyroxine and triiodothyronine that are stored in the thyroid or circulating in the blood, nor does it interfere with the effectiveness of thyroid hormones given by mouth or by injection." ([DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa), version du 2026-08-27 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, le PTU inhibe la thyroperoxydase, ce qui réduit la synthèse des hormones thyroïdiennes, et freine aussi la conversion périphérique de la T4 en T3.

Dans la résistance aux hormones thyroïdiennes de type bêta, des mutations du gène THRB rendent les tissus peu sensibles aux hormones, avec une élévation compensatoire de la TSH, de la T4 et de la T3. Le lien mécanistique est donc **faible, voire potentiellement délétère** : abaisser les hormones peut augmenter encore la TSH, favoriser un goitre et induire une hypothyroïdie tissulaire.

Le score très élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées (gènes et phénotypes thyroïdiens communs), et non une preuve biologique ni un bénéfice thérapeutique réel. Cette prédiction doit être interprétée avec prudence.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [22919057](https://pubmed.ncbi.nlm.nih.gov/22919057/) | 2012 | Préclinique (modèle murin) | Endocrinology | Rôle de la TSH dans le développement spontané de carcinome thyroïdien asymétrique chez des souris porteuses d'une mutation du récepteur bêta |
| [21909131](https://pubmed.ncbi.nlm.nih.gov/21909131/) | 2012 | Préclinique (modèle murin) | Oncogene | Activation de la prolifération tumorale par l'hormone thyroïdienne dans un modèle murin de carcinome folliculaire |
| [12201835](https://pubmed.ncbi.nlm.nih.gov/12201835/) | 2002 | Rapport de cas / étude familiale | Clinical Endocrinology | Thyrotoxicose néonatale et infertilité maternelle dans une résistance aux hormones thyroïdiennes (mutation M313T) |
| [10724359](https://pubmed.ncbi.nlm.nih.gov/10724359/) | 1999 | Rapport de cas (génétique) | Endocrine Journal | Mutation de novo L330S chez une patiente thaïlandaise, préalablement traitée par PTU sur un diagnostic de thyrotoxicose ; le goitre s'est aggravé |

Aucune de ces publications n'évalue le PTU comme traitement de cette affection ; le cas de 1999 suggère même une aggravation du goitre sous PTU.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61397883 | PROPYLEX 50 mg, comprimé | Comprimé | ASSISTANCE PUBLIQUE - HOPITAUX DE PARIS - AP-HP | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-propylthiouracil-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PROPYLEX 50 mg, comprimé (code CIS 61397883), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Hyperthyroïdies.

Source : [PROPYLEX 50 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61397883/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61397883 ; date d'AMM : 2001-04-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-propylthiouracil-1 -->

## Cytotoxicité

Le PTU n'est pas un médicament antinéoplasique ; cette section n'est pas applicable.

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : thrombopénie, hypothyroïdie, myxœdème, hypothyroïdie congénitale, hyperbilirubinémie (dont formes héréditaires et syndrome de Gilbert), pneumopathie interstitielle, atteinte hépatique d'origine médicamenteuse, leucopénie, pancytopénie, agranulocytose et diverses formes de neutropénie (dont neutropénies congénitales sévères et idiopathique de l'adulte).
- **Interactions médicamenteuses** : 83 interactions recensées. Parmi les principales :
  - Majeure : défériprone
  - Modérées : naltrexone, iodure I-131, iodure I-123, macimoréline, warfarine, dicoumarol, théophylline, aminophylline, oxtriphylline
- Le profil du PTU comporte un risque connu d'atteinte hépatique grave, qui doit être pris en compte pour toute extension d'usage.

La notice officielle n'a pas pu être exploitée : veuillez la consulter pour les mises en garde et contre-indications réglementaires.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le niveau de preuve est L4 (modèles précliniques et cas isolés), sans essai clinique, et le mécanisme suggère un risque d'aggravation plutôt qu'un bénéfice dans cette affection.
- Le profil de sécurité (hépatotoxicité, atteintes hématologiques) est défavorable.

<!-- review:begin fr-lic-20261106-propylthiouracil-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le produit n'est plus commercialisé en France (AMM annulée) et le profil de sécurité (hépatotoxicité, atteintes hématologiques) est défavorable. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-propylthiouracil-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice officielle (mises en garde et contre-indications) auprès de l'ANSM
- Données détaillées sur le mécanisme d'action (DrugBank)
- Données cliniques montrant un bénéfice réel du PTU dans la résistance aux hormones thyroïdiennes (aucune actuellement)

---

### Note sur les autres prédictions

- **Thyrotoxicose néonatale** : le mécanisme est cohérent avec l'indication d'origine, mais la littérature (revues et cohortes) porte sur l'usage maternel d'antithyroïdiens pendant la grossesse, soit une preuve indirecte. Aucun essai enregistré. Le PTU présente un avertissement d'hépatotoxicité sévère et, chez l'enfant, d'autres agents sont généralement préférés. Cela ne soutient pas un usage néonatal direct.
- **Hyperthyroxinémie** (score 0,9908, niveau L5, Hold) : prédiction purement computationnelle, sans essai ni publication. Le libellé est non spécifique et recouvre des situations où réduire la T4 serait inapproprié ; l'indication devrait être redéfinie selon l'étiologie.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « e produit n'est plus commercialisé en France (AMM annulée) et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PROPYLEX 50 mg, comprimé est citée | Section sourcée ajoutée | [PROPYLEX 50 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61397883/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

