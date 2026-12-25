---
layout: default
title: Tinidazole
parent: Prédiction du modèle uniquement (L5)
nav_order: 763
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Tinidazole : nouvelle indication prédite, Vaginite atrophique post-ménopausique (niveau de preuve L5). Indication d'origine : Giardiase, vaginose bactérienne, vaginite, vulvite, vulvovaginite…"
monitor_inn: "TINIDAZOLE"
predicted_indications: ["postmenopausal atrophic vaginitis", "ulceration of vulva", "vulvar neoplasm", "breast fibrocystic disease", "AIDS", "blunt duct adenosis of breast", "apocrine adenosis of breast", "congenital human immunodeficiency virus", "AIDS related complex", "benign mammary dysplasia"]
---

# Tinidazole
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

## Tinidazole : Des infections protozoaires et vaginales à la vaginite atrophique post-ménopausique
{: .text-alpha }

## Résumé en Une Phrase

Tinidazole est un antimicrobien de la famille des 5-nitroimidazolés, initialement utilisé pour traiter la giardiase, la vaginose bactérienne, l'amibiase et la trichomonase.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **vaginite atrophique post-ménopausique**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Giardiase, vaginose bactérienne, vaginite, vulvite, vulvovaginite, amibiase à *Entamoeba histolytica*, trichomonase (texte d'indication de l'AMM non renseigné) |
| Nouvelle Indication Prédite | Vaginite atrophique post-ménopausique |
| Score de Prédiction TxGNN | 0,9993 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Tinidazole (traduction non officielle) : « Le tinidazole est un agent antiprotozoaire et antibactérien.. […] Le tinidazole est un agent antiprotozoaire et antibactérien. Le groupement nitro du tinidazole est réduit par des extraits cellulaires de Trichomonas. Le radical nitro libre généré à la suite de cette réduction pourrait être responsable de l'activité antiprotozoaire. » Texte original en anglais : "Tinidazole is an antiprotozoal, antibacterial agent.. […] Tinidazole is an antiprotozoal, antibacterial agent. The nitro- group of tinidazole is reduced by cell extracts of Trichomonas. The free nitro radical generated as a result of this reduction may be responsible for the antiprotozoal activity." ([DailyMed: Tindazole (tinidazole) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45fa3ebd-52da-4987-82a1-4a64f99785a7), version du 2026-08-18 ; consulté le 2026-11-19). Sur la base des informations connues, le tinidazole fait partie de la classe des 5-nitroimidazolés, dont l'efficacité contre les protozoaires et les bactéries anaérobies est établie, notamment dans les infections vaginales (vaginose bactérienne, trichomonase).

Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Or la vaginite atrophique résulte d'une carence en œstrogènes et non d'une infection microbienne : le mécanisme antimicrobien n'offre donc aucune justification thérapeutique claire.

Cette prédiction doit donc être considérée avec prudence. Elle relève d'une association anatomique plutôt que d'un lien mécanistique démontré.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement pour la vaginite atrophique post-ménopausique.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la vaginite atrophique post-ménopausique.

*Remarque : pour d'autres indications prédites (par exemple le SIDA), quelques publications existent, mais elles portent sur le traitement de co-infections (amibiase, trichomonase) et non sur une efficacité contre la maladie elle-même. Elles ne soutiennent pas la prédiction principale.*

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66090799 | FASIGYNE 500 mg, comprimé enrobé | Comprimé enrobé | TEOFARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-tinidazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FASIGYNE 500 mg, comprimé enrobé (code CIS 66090799), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Elles procèdent de l'activité antiparasitaire et antibactérienne du tinidazole et de ses caractéristiques pharmacocinétiques. Elles tiennent compte à la fois des études cliniques auxquelles a donné lieu ce médicament et de sa place dans l'éventail des produits anti-infectieux actuellement disponibles.

Source : [FASIGYNE 500 mg, comprimé enrobé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66090799/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66090799 ; date d'AMM : 1986-05-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tinidazole-1 -->

## Considérations de Sécurité

- **Maladies associées à une contre-indication ou à une précaution (graphe de connaissances, et non texte de la notice)** : épilepsie, neutropénie, agranulocytose, maladie du système nerveux périphérique, neuropathie périphérique.
- **Interactions Médicamenteuses** : 100 interactions recensées, toutes de niveau modéré pour celles listées. Principales : éthanol, paclitaxel, cabazitaxel, capécitabine, bortézomib, brentuximab védotine, trastuzumab emtansine, amiodarone, atorvastatine, éthinylestradiol, estradiol, lévodopa, amobarbital, butalbital, apalutamide, bexarotène, brigatinib, adalimumab, auranofine, abamétapir (topique).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication. Par ailleurs, la vaginite atrophique est d'origine hormonale, et le mécanisme antimicrobien du tinidazole n'y apporte pas de justification plausible.

<!-- review:begin fr-lic-20261106-tinidazole-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Par ailleurs, la vaginite atrophique est d'origine hormonale, et le mécanisme antimicrobien du tinidazole n'y apporte pas de justification plausible. La seule AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tinidazole-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (MOA)
- Mises en garde et contre-indications issues de la notice ANSM (étape bloquante pour le criblage de sécurité)
- Rationnel biologique démontrant un rôle infectieux ou microbiote-dépendant dans la vaginite atrophique
- Études précliniques ou cliniques pilotes, si un rationnel est établi
- Vérification de la situation réglementaire

<!-- review:begin fr-lic-20261106-tinidazole-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérification de la situation réglementaire, l'AMM étant annulée » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tinidazole-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « La seule AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « l'AMM étant annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 66090799 (FASIGYNE 500 mg) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tindazole (tinidazole) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45fa3ebd-52da-4987-82a1-4a64f99785a7) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FASIGYNE 500 mg, comprimé enrobé est citée | Section sourcée ajoutée | [FASIGYNE 500 mg, comprimé enrobé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66090799/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

