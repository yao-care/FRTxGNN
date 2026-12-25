---
layout: default
title: Alitretinoin
parent: Prédiction du modèle uniquement (L5)
nav_order: 40
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Alitretinoin : nouvelle indication prédite, Aménorrhée (niveau de preuve L5). Indication d'origine : Non précisée dans les données d'AMM"
monitor_inn: "alitretinoin"
predicted_indications: ["amenorrhea (disease)", "acne (disease)", "atypical coarctation of aorta", "pregnancy associated osteoporosis", "aortic malformation", "postmenopausal osteoporosis", "autosomal dominant neovascular inflammatory vitreoretinopathy", "breast fibrocystic disease", "benign mammary dysplasia", "Worth syndrome"]
---

# Alitretinoin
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

## Alitrétinoïne : De l'eczéma chronique sévère des mains à l'aménorrhée
{: .text-alpha }

## Résumé en Une Phrase

L'alitrétinoïne (acide 9-cis-rétinoïque) est un rétinoïde oral, connu pour le traitement de l'eczéma chronique sévère des mains résistant aux dermocorticoïdes puissants, et également utilisé dans le sarcome de Kaposi.
Le modèle TxGNN la prédit comme potentiellement efficace pour l'**aménorrhée**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non précisée dans les données d'AMM ; les données de pharmacologie mentionnent l'eczéma chronique sévère des mains et le sarcome de Kaposi |
| Nouvelle Indication Prédite | Aménorrhée |
| Score de Prédiction TxGNN | 0,9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Alitretinoin (traduction non officielle) : « L'alitrétinoïne (acide 9-cis-rétinoïque) est un rétinoïde endogène naturel qui se lie à tous les sous-types connus de récepteurs intracellulaires des rétinoïdes (RARα, RARβ, RARγ, RXRα, RXRβ et RXRγ) et les active. Une fois activés, ces récepteurs fonctionnent comme des facteurs de transcription qui régulent l'expression de gènes contrôlant le processus de différenciation et de prolifération cellulaires dans les cellules normales comme dans les cellules néoplasiques. » Texte original en anglais : "Alitretinoin (9-cis-retinoic acid) is a naturally occurring endogenous retinoid that binds to and activates all known intracellular retinoid receptor subtypes (RARα, RARβ, RARγ, RXRα, RXRβ and RXRγ). Once activated these receptors function as transcription factors that regulate the expression of genes that control the process of cellular differentiation and proliferation in both normal and neoplastic cells." ([DailyMed: Panretin (alitretinoin) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49c16717-7d86-4257-80c9-baa1417e5555), version du 2025-11-25 ; consulté le 2026-11-19). D'après les informations pharmacologiques connues, l'alitrétinoïne est un agoniste pan-récepteur qui active les récepteurs nucléaires RAR (α, β, γ) et RXR (α, β, γ). La signalisation des rétinoïdes influence la différenciation de nombreux tissus, y compris les tissus reproducteurs.

Cependant, aucun mécanisme précis reliant l'alitrétinoïne à l'aménorrhée n'est étayé par les données. Les rétinoïdes sont tératogènes et peuvent perturber le cycle menstruel : un rôle thérapeutique est donc peu plausible. Le score très élevé du modèle TxGNN (deep learning) (0,9999) peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ni un bénéfice clinique. La similarité avec l'indication originale n'a pas encore été évaluée.

Parmi les autres prédictions, seule l'**acné** (2ᵉ rang, score 0,9992) repose sur un mécanisme biologiquement plausible (régulation de la différenciation des kératinocytes et de l'activité des sébocytes par RAR/RXR). Elle ne s'appuie toutefois que sur deux revues générales, sans données spécifiques à l'alitrétinoïne, et des rétinoïdes établis (isotrétinoïne, trétinoïne, adapalène) occupent déjà ce domaine. Les autres prédictions (coarctation atypique de l'aorte, ostéoporose, malformation aortique, dysplasie mammaire bénigne, syndrome de Worth, etc.) sont sans preuve et, pour plusieurs d'entre elles, pharmacologiquement peu crédibles.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour l'aménorrhée.

À titre d'information, deux revues sont rattachées à la prédiction « acné » (rang 2) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [41692081](https://pubmed.ncbi.nlm.nih.gov/41692081/) | 2026 | Revue | Clinics in Dermatology | Vue d'ensemble de la vitamine A et des rétinoïdes en dermatologie (oraux : isotrétinoïne, acitrétine, alitrétinoïne, bexarotène ; topiques) |
| [11586072](https://pubmed.ncbi.nlm.nih.gov/11586072/) | 2001 | Revue | Skin Pharmacology and Applied Skin Physiology | Fonctions pléiotropes des rétinoïdes et indications dermatologiques futures potentielles |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63446165 | ALIZEM 10 mg, capsule molle | Capsule molle | PIERRE FABRE MEDICAMENT | Active |
| 65014058 | ALIZEM 30 mg, capsule molle | Capsule molle | PIERRE FABRE MEDICAMENT | Active |
| 64156738 | TOCTINO 10 mg, capsule molle | Capsule molle | STIEFEL LABORATORIES LEGACY (IRLELAND) LIMITED | Active |
| 69219167 | TOCTINO 30 mg, capsule molle | Capsule molle | STIEFEL LABORATORIES LEGACY (IRLELAND) LIMITED | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-alitretinoin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ALIZEM 10 mg, capsule molle (code CIS 63446165), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ALIZEM est indiqué chez l’adulte atteint d’eczéma chronique sévère des mains, ne répondant pas au traitement par des dermocorticoïdes puissants.
> Les patients ayant des signes prédominants d’hyperkératose seront plus susceptibles de répondre au traitement que ceux pour lesquels la dyshidrose est prédominante (voir rubrique 5.1).

Source : [ALIZEM 10 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63446165/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63446165 ; date d'AMM : 2019-01-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-alitretinoin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie, et non texte de notice) : mycosis fongoïde et variantes, lymphome cutané primitif à cellules T, mycosis fongoïde folliculotrope, réticulose pagétoïde localisée, cutis laxa granulomateuse (granulomatous slack skin).
- **Tératogénicité** : les rétinoïdes sont fortement tératogènes ; l'utilisation pendant la grossesse est inacceptable. Cela exclut de fait plusieurs indications prédites (ostéoporose associée à la grossesse, par exemple).
- **Interactions pharmacologiques** : 7 cibles identifiées : récepteurs RARα, RARβ, RARγ, RXRα, RXRβ, RXRγ et la sous-unité 1 du complexe vitamine K époxyde réductase (VKORC1). L'interaction avec VKORC1 mérite une attention particulière en cas d'association avec des antivitamines K ; aucun niveau de gravité n'est précisé.

Veuillez consulter la notice pour les mises en garde détaillées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour l'aménorrhée repose uniquement sur le score du modèle TxGNN (deep learning) (niveau L5), sans essai ni publication. Le mécanisme est biologiquement peu plausible et le profil tératogène de la molécule est défavorable. Le médicament est commercialisé en France : 4 AMM valides sur 4.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données de mécanisme d'action détaillées (DrugBank) et analyse du lien mécanistique avec l'indication prédite
- Mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Si une piste doit être explorée, privilégier l'acné (niveau L4, « question de recherche ») avec une recherche bibliographique ciblée sur l'alitrétinoïne, en démontrant une valeur ajoutée par rapport aux rétinoïdes établis
- Évaluation de la compatibilité de voie d'administration et de la similarité avec l'indication originale (actuellement en attente)

<!-- review:begin fr-lic-20261106-alitretinoin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité) / Texte des indications approuvées des AMM annulées et raisons de l'annulation » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-alitretinoin-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Texte des indications approuvées des AMM annulées et raisons de l'annulation » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Panretin (alitretinoin) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49c16717-7d86-4257-80c9-baa1417e5555) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ALIZEM 10 mg, capsule molle est citée | Section sourcée ajoutée | [ALIZEM 10 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63446165/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

