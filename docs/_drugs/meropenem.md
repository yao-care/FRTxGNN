---
layout: default
title: Meropenem
parent: Prédiction du modèle uniquement (L5)
nav_order: 481
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "meropenem"
predicted_indications: ["bacterial arthritis", "epiglottitis", "laryngitis", "paratyphoid fever", "Lyme disease", "Ureaplasma urethritis", "gonococcal urethritis"]
description: "Meropenem : nouvelle indication prédite, Arthrite bactérienne (bacterial arthritis) (niveau de preuve L5). En France, AMM dans la BDPM : 18 (valides : 18)"
---

# Meropenem
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Meropenem: Arthrite bactérienne (bacterial arthritis)
{: .text-alpha }

## Résumé en Une Phrase

Le méropénem est un antibiotique de la famille des carbapénèmes, administré par voie injectable.
Le modèle TxGNN prédit qu'il pourrait être utile dans l'**arthrite bactérienne (bacterial arthritis)**, mais **aucun essai clinique** n'est enregistré et la littérature réunie ne contient **aucune étude testant directement le méropénem dans cette maladie**.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Arthrite bactérienne (bacterial arthritis) |
| Score de Prédiction TxGNN | 0.9992 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 18 sur 18) |
| Nombre d'AMM | 18 (valides : 18) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Meropenem (traduction non officielle) : « Le méropénem est un médicament antibactérien. […] L'activité bactéricide du méropénem résulte de l'inhibition de la synthèse de la paroi cellulaire. Le méropénem pénètre la paroi cellulaire de la plupart des bactéries à Gram positif et à Gram négatif pour se lier aux protéines de liaison aux pénicillines (PLP) cibles. » Texte original en anglais : "Meropenem is an antibacterial drug. […] The bactericidal activity of meropenem results from the inhibition of cell wall synthesis. Meropenem penetrates the cell wall of most gram-positive and gram-negative bacteria to bind penicillin-binding-protein (PBP) targets." ([DailyMed: meropenem prescribing information, Civica, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b0075b72-c3cc-f844-e053-2a95a90a417f), version du 2026-11-02 ; consulté le 2026-11-19). Sur la base des connaissances générales, le méropénem est un carbapénème qui inhibe la synthèse de la paroi bactérienne en se fixant sur les protéines de liaison à la pénicilline (PLP).

Son spectre couvre de nombreuses bactéries responsables d'arthrites septiques (streptocoques, staphylocoques sensibles à la méticilline, bacilles à Gram négatif, *Pseudomonas*). Ce lien mécanistique rend la prédiction plausible sur le plan théorique.

Cependant, les publications retrouvées portent surtout sur le sepsis en général, la pharmacocinétique, et des cas ou séries de mélioïdose ostéo-articulaire. Aucune ne teste le méropénem dans l'arthrite bactérienne. La prédiction reste donc, à ce stade, un signal du modèle plutôt qu'une preuve clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Les références les plus proches de l'indication sont listées ci-dessous ; aucune n'évalue directement le méropénem dans l'arthrite bactérienne.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [35146367](https://pubmed.ncbi.nlm.nih.gov/35146367/) | 2021 | Cohorte | Le infezioni in medicina | Étude rétrospective de la mélioïdose ostéo-articulaire, maladie rare et négligée |
| [17433752](https://pubmed.ncbi.nlm.nih.gov/17433752/) | 2007 | Rapport de cas | Joint Bone Spine | Deux arthrites septiques à *Klebsiella pneumoniae* BLSE traitées avec succès par méropénème et amikacine, avec lavage arthroscopique précoce |
| [39489417](https://pubmed.ncbi.nlm.nih.gov/39489417/) | 2024 | Série rétrospective | Indian J Med Microbiol | 22 cas de mélioïdose musculo-squelettique ; tous les isolats étaient sensibles au méropénème |
| [39380073](https://pubmed.ncbi.nlm.nih.gov/39380073/) | 2024 | Rapport de cas | J Med Case Rep | Mélioïdose disséminée avec arthrite septique, d'abord mal diagnostiquée |
| [36804370](https://pubmed.ncbi.nlm.nih.gov/36804370/) | 2023 | Revue | Int J Antimicrob Agents | Utilisation hors AMM des antibiotiques dans les infections à bactéries multirésistantes |
| [39681779](https://pubmed.ncbi.nlm.nih.gov/39681779/) | 2025 | Étude pharmacocinétique | Clin Pharmacokinet | Pharmacocinétique de population du méropénème chez l'adulte selon l'âge |
| [33857030](https://pubmed.ncbi.nlm.nih.gov/33857030/) | 2021 | Étude in vitro | J Bone Joint Surg Am | Stabilité thermique et élution de plusieurs antibiotiques, dont le méropénème, dans le ciment osseux PMMA |

## Informations de Marché en France

Le méropénème est commercialisé en France. Les données compilées recensent des autorisations de méropénème (statut des AMM en France : voir l'Aperçu rapide). Les textes d'indication ne sont pas renseignés dans les données locales.

<!-- review:begin fr-lic-20261201s-meropenem-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les données compilées recensent 18 autorisations, toutes valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-meropenem-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67039099 | MEROPENEM TAMRISA 1 g, poudre pour solution injectable / pour perfusion | Poudre pour solution injectable ou pour perfusion | TAMRISA ACCESS (FRANCE) | Active |
| 66589688 | MEROPENEM ARROW 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 60489738 | PONAXEM 1 g, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | LABORATOIRES GERDA | Active |
| 68840751 | MEROPENEM ACS DOBFAR 1 g, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | ACS DOBFAR (ITALIE) | Active |
| 64201464 | MEROPENEM HIKMA 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 65117396 | MEROPENEM BRADEX 1 g, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | BRADEX COMMERCIAL AND INDUSTRIAL PHARMACEUTICAL PRODUCTS (G… | Active |
| 63857992 | MEROPENEM ARROW 1 g, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 65241522 | MEROPENEM ARROW LAB 1 g, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 61151376 | MEROPENEM HIKMA 1 g, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 61226028 | MEROPENEM KABI 1 g, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | FRESENIUS KABI FRANCE | Active |
| 61251960 | MEROPENEM ARROW LAB 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 60768175 | MEROPENEM QILU 1 g, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | QILU PHARMA SPAIN (ESPAGNE) | Active |
| 69700834 | MEROPENEM KALCEKS 1 g, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | AS KALCEKS (LETTONIE) | Active |
| 67710121 | MEROPENEM PANPHARMA 1 g, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | PANMEDICA | Active |
| 60902083 | MEROPENEM VENUS PHARMA 1 g, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | VENUS PHARMA (ALLEMAGNE) | Active |
| 61137907 | MEROPENEM TAMRISA 500 mg, poudre pour solution injectable / pour perfusion | Poudre pour solution injectable ou pour perfusion | TAMRISA ACCESS (FRANCE) | Active |
| 67353986 | MERONEM 1 g, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | PFIZER HOLDING FRANCE | Active |
| 60694593 | VABOREM 1 g/1 g, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | MENARINI INTERNATIONAL OPERATIONS LUXEMBOURG | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-meropenem-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PONAXEM 1 g, poudre pour solution injectable ou pour perfusion (code CIS 60489738), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> PONAXEM 1 g, poudre pour solution injectable ou pour perfusion est indiqué chez l'adulte et l'enfant de plus de 3 mois dans le traitement des infections suivantes (voir rubriques 4.4 et 5.1) :
> · Pneumonies sévères, y compris les pneumonies acquises à l’hôpital et sous ventilation mécanique,
> · Infections broncho-pulmonaires en cas de mucoviscidose,
> · Infections des voies urinaires compliquées,
> · Infections intra-abdominales compliquées,
> · Infections intra- et post-partum,
> · Infections compliquées de la peau et des tissus mous,
> · Méningites bactériennes aiguës.

Source : [PONAXEM 1 g, poudre pour solution injectable ou pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60489738/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60489738 ; date d'AMM : 2014-05-13 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-meropenem-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 14 interactions sont recensées. Les interactions de niveau majeur concernent le bupropion, l'iohexol et l'iopamidol. Les autres, de niveau modéré, concernent notamment l'acide picosulfurique, le polyéthylène glycol avec électrolytes, la nitisinone, le sulfate de sodium, le lindane, l'éthinylestradiol, l'alpélisib, l'encorafénib, l'acide mycophénolique, le pémétrexed et le tériflunomide.

Veuillez consulter la notice pour les mises en garde et les contre-indications.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Le score du modèle est très élevé (0,9992), mais aucun essai clinique n'est enregistré et aucune publication ne teste directement le méropénem dans l'arthrite bactérienne. Le niveau de preuve est donc L5.

**Pour avancer, les éléments suivants sont nécessaires :**
- Études cliniques ou séries comparatives évaluant le méropénem dans l'arthrite septique, en particulier pour les bactéries multirésistantes
- Données de pénétration articulaire et schémas posologiques adaptés
- Mises en garde et contre-indications issues de la notice française
- Données détaillées sur le mécanisme d'action
- Positionnement par rapport aux alternatives de première intention et aux principes de bon usage des carbapénèmes

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: meropenem prescribing information, Civica, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b0075b72-c3cc-f844-e053-2a95a90a417f) |
| 2026-12-01 | « toutes valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PONAXEM 1 g, poudre pour solution injectable ou pour perfusion est citée | Section sourcée ajoutée | [PONAXEM 1 g, poudre pour solution injectable ou pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60489738/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

