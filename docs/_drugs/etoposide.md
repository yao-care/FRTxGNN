---
layout: default
title: Etoposide
parent: Prédiction du modèle uniquement (L5)
nav_order: 308
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "etoposide"
predicted_indications: ["well-differentiated fetal adenocarcinoma of the lung", "primary pulmonary lymphoma", "pulmonary blastoma", "Ewing sarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "parameningeal embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma"]
description: "Etoposide : nouvelle indication prédite, Well-differentiated fetal adenocarcinoma of the lung (niveau de preuve L5). En France, AMM dans la BDPM : 8 (valides : 8)"
---

# Etoposide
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

## Etoposide: Well-differentiated fetal adenocarcinoma of the lung
{: .text-alpha }

## Résumé en Une Phrase

L'étoposide est un agent de chimiothérapie cytotoxique, initialement utilisé pour le traitement du cancer bronchique à petites cellules et des tumeurs germinales du testicule (séminome, tumeur du sac vitellin, tératome).
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **sarcome d'Ewing**, l'indication la mieux étayée parmi les dix nouvelles indications prédites,
avec **33 essais cliniques** et **19 publications** soutenant actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Well-differentiated fetal adenocarcinoma of the lung |
| Score de Prédiction TxGNN | 0.9994 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 8 sur 8) |
| Nombre d'AMM | 8 (valides : 8) |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Etoposide (traduction non officielle) : « L'étoposide induit des cassures des brins d'ADN par une interaction avec l'ADN-topoisomérase II ou par la formation de radicaux libres, entraînant un arrêt du cycle cellulaire, principalement au stade G2 du cycle cellulaire, et la mort cellulaire. » Texte original en anglais : "Etoposide causes the induction of DNA strand breaks by an interaction with DNA-topoisomerase II or the formation of free radicals, leading to cell cycle arrest, primarily at the G2 stage of the cell cycle, and cell death." ([DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059), version du 2026-10-07 ; consulté le 2026-11-19). Sur la base des informations connues, l'étoposide est un inhibiteur de la topoisomérase II : il provoque des cassures de l'ADN et bloque la division des cellules tumorales. Son efficacité est établie dans le cancer bronchique à petites cellules et dans les tumeurs germinales.

Le sarcome d'Ewing est une tumeur maligne de l'os et des tissus mous, très sensible aux agents génotoxiques. Les données compilées citent notamment une étude publiée dans *Nature* (2018) décrivant cette sensibilité à l'étoposide. L'association ifosfamide + étoposide fait partie des protocoles établis (alternance VDC/IE), ce qui rend la prédiction cohérente sur le plan pharmacologique.

Il faut cependant noter que, dans la plupart des essais, l'étoposide est utilisé au sein de polychimiothérapies : sa contribution propre est difficile à isoler.

## Preuves d'Essais Cliniques

Sélection parmi les 33 essais associés au sarcome d'Ewing (principaux essais de phase 3 et de phase 2 pertinents) :

<!-- review:begin fr-lic-20261106-etoposide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Trois autres AMM annulées existent (ETOPOSIDE ACCORD 20 mg/mL, ETOPOPHOS 100 mg, ETOPOSIDE VIATRIS 20 mg/ml). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-etoposide-1 -->

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00002516](https://clinicaltrials.gov/study/NCT00002516) | Phase 3 | Inconnu | Non renseigné | Étude coopérative européenne EICESS 92 : comparaison de polychimiothérapies contenant de l'étoposide, avec chirurgie et radiothérapie |
| [NCT00006734](https://clinicaltrials.gov/study/NCT00006734) | Phase 3 | Terminé | 587 | Intensification de la chimiothérapie par compression des intervalles dans le sarcome d'Ewing |
| [NCT00020566](https://clinicaltrials.gov/study/NCT00020566) | Phase 3 | Inconnu | 1200 | EURO-E.W.I.N.G.99 : chimiothérapie avec ou sans radiothérapie et/ou chirurgie |
| [NCT01231906](https://clinicaltrials.gov/study/NCT01231906) | Phase 3 | Terminé | 642 | Ajout de vincristine-topotécan-cyclophosphamide au traitement standard à 5 médicaments (dont étoposide) dans la forme non métastatique |
| [NCT02063022](https://clinicaltrials.gov/study/NCT02063022) | Phase 3 | Terminé | 278 | Intensification des doses dans le sarcome d'Ewing non métastatique |
| [NCT02306161](https://clinicaltrials.gov/study/NCT02306161) | Phase 3 | Actif, non en recrutement | 312 | Ganitumab ajouté à la polychimiothérapie (dont étoposide) dans la forme métastatique |
| [NCT02727387](https://clinicaltrials.gov/study/NCT02727387) | Phase 2 | Terminé | 155 | Chimiothérapie à haute dose, radiothérapie et traitement d'entretien dans le sarcome d'Ewing métastatique |
| [NCT01864109](https://clinicaltrials.gov/study/NCT01864109) | Phase 2 | Actif, non en recrutement | 83 | Irinotécan et témozolomide ajoutés à une chimiothérapie à base d'alkylants dans le sarcome d'Ewing nouvellement diagnostiqué |
| [NCT00002466](https://clinicaltrials.gov/study/NCT00002466) | Phase 2 | Terminé | Non renseigné | Cyclophosphamide, doxorubicine, vincristine, étoposide et ifosfamide suivis de résection et de radiothérapie |
| [NCT00002643](https://clinicaltrials.gov/study/NCT00002643) | Phase 2 | Terminé | 130 | Traitement intensif avec facteurs de croissance dans le sarcome d'Ewing métastatique d'emblée |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [12594313](https://pubmed.ncbi.nlm.nih.gov/12594313/) | 2003 | ECR | N Engl J Med | Ajout de l'ifosfamide et de l'étoposide au traitement standard du sarcome d'Ewing et de la tumeur neuroectodermique primitive de l'os |
| [36522207](https://pubmed.ncbi.nlm.nih.gov/36522207/) | 2022 | ECR de phase 3 | Lancet | EE2012 : comparaison de deux schémas de chimiothérapie dans le sarcome d'Ewing nouvellement diagnostiqué |
| [36669140](https://pubmed.ncbi.nlm.nih.gov/36669140/) | 2023 | ECR de phase 3 | J Clin Oncol | Ganitumab avec chimiothérapie à intervalles compressés dans le sarcome d'Ewing métastatique |
| [23091096](https://pubmed.ncbi.nlm.nih.gov/23091096/) | 2012 | ECR | J Clin Oncol | Chimiothérapie à intervalles compressés dans le sarcome d'Ewing localisé (alternance VDC/IE) |
| [31952545](https://pubmed.ncbi.nlm.nih.gov/31952545/) | 2020 | Protocole d'ECR | Trials | Protocole Euro Ewing 2012 |
| [37403815](https://pubmed.ncbi.nlm.nih.gov/37403815/) | 2023 | Recommandations de consensus | Cancer | Recommandations de prise en charge du sarcome d'Ewing (National Ewing Sarcoma Tumor Board) |
| [26304893](https://pubmed.ncbi.nlm.nih.gov/26304893/) | 2015 | Revue | J Clin Oncol | Prise en charge actuelle du sarcome d'Ewing et approches collaboratives |
| [20152770](https://pubmed.ncbi.nlm.nih.gov/20152770/) | 2010 | Revue | Lancet Oncol | Revue générale sur le sarcome d'Ewing |
| [39713774](https://pubmed.ncbi.nlm.nih.gov/39713774/) | 2024 | Étude rétrospective | Sarcoma | Étoposide oral dans le sarcome d'Ewing en rechute ou réfractaire chez l'adolescent et l'adulte (33 patients) |
| [29513652](https://pubmed.ncbi.nlm.nih.gov/29513652/) | 2018 | Étude de mécanisme | Nature | EWS-FLI1 provoque des R-loops et bloque la réparation par BRCA1, expliquant la sensibilité à l'étoposide |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66338465 | ETOPOSIDE HIKMA 20 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 61683518 | ETOPOSIDE TEVA 100 mg/5 ml, solution injectable pour perfusion | Solution pour perfusion | TEVA SANTE | Active |
| 61425560 | ETOPOSIDE TEVA 20 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | TEVA SANTE | Active |
| 60155667 | ETOPOSIDE TEVA 200 mg/10 ml, solution injectable pour perfusion | Solution injectable pour perfusion | TEVA SANTE | Active |
| 67802057 | CELLTOP 50 mg, capsule molle | Capsule molle | BAXTER | Active |
| 60815657 | ETOPOSIDE ACCORD 20 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 65619363 | ETOPOPHOS 100 mg, lyophilisat pour usage parentéral | Poudre pour solution injectable pour perfusion | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 69599043 | ETOPOSIDE VIATRIS 20 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | VIATRIS SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-etoposide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ETOPOSIDE TEVA 200 mg/10 ml, solution injectable pour perfusion (code CIS 60155667), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Cancer testiculaire
> ETOPOSIDE TEVA est indiqué en association à d’autres agents de chimiothérapie autorisés dans le traitement du cancer testiculaire primaire, récidivant ou réfractaire, chez l’adulte.

Source : [ETOPOSIDE TEVA 200 mg/10 ml, solution injectable pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60155667/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60155667 ; date d'AMM : 1996-05-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-etoposide-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (inhibiteur de la topoisomérase II, épipodophyllotoxine) |
| Classification d'Émétogénicité | Faible à moyenne (selon la classe du médicament) |
| Éléments de Surveillance | NFS avec formule, fonction hépatique et rénale ; surveillance du risque de leucémie secondaire |
| Protection de Manipulation | Manipulation selon les règles applicables aux médicaments cytotoxiques |

Veuillez consulter les mises en garde et précautions de la notice pour les détails.

## Considérations de Sécurité

- **Contre-indications ou affections à risque (graphe de connaissances, hors texte de la notice)** : thrombopénie, neutropénie, agranulocytose, anémie (dont macrocytaire), leucopénie, pneumopathie interstitielle, fibrose pulmonaire (dont postinflammatoire), insuffisance rénale, acidose (dont métabolique), atteinte hépatique d'origine médicamenteuse.
- **Interactions médicamenteuses** : 495 interactions recensées. Exemples d'interactions de niveau modéré : aprépitant, métronidazole, éliglustat, rolapitant, rosuvastatine, simvastatine, tinidazole. Niveau mineur : lévofloxacine. De nombreuses autres sont de niveau non précisé (par exemple calcitriol, doxycycline, cimétidine, morphine).

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais randomisés de phase 3 (EICESS 92, EURO-E.W.I.N.G.99, essais COG) et un ECR publié dans le *New England Journal of Medicine* soutiennent l'usage de l'étoposide avec l'ifosfamide dans le sarcome d'Ewing, ce qui correspond au niveau de preuve L1. Cet usage fait déjà partie des protocoles établis ; il s'agit donc davantage d'une confirmation que d'un repositionnement inédit.
- Les garde-fous s'imposent : utilisation au sein de protocoles multi-agents dans des centres spécialisés, surveillance de la myélosuppression et du risque de leucémie secondaire, gestion du grand nombre d'interactions médicamenteuses.

**Autres prédictions du classement :**
- Rhabdomyosarcome : niveau L1, Proceed with Guardrails (un ECR de l'IRSG compare ifosfamide/étoposide à vincristine/melphalan). La contribution propre de l'étoposide reste difficile à isoler et certains résultats sont mitigés.
- Blastome pulmonaire et sous-types rares de rhabdomyosarcome : L4 à L5, uniquement des cas cliniques ou aucune donnée. Hold ou question de recherche.
- Lymphome pulmonaire primitif : L4, preuves indirectes (autres sous-types de lymphomes). Hold.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice officielle (mises en garde et contre-indications) auprès de l'ANSM : ces données manquent actuellement et bloquent l'évaluation de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action depuis DrugBank.
- Préciser la contribution propre de l'étoposide au sein des polychimiothérapies.
- Établir un plan de surveillance de la sécurité (hématologique, hépatique, rénale, pulmonaire, interactions médicamenteuses) pour les populations pédiatriques et adultes concernées.

<!-- review:begin fr-lic-20261106-etoposide-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Obtenir les données détaillées sur le mécanisme d'action depuis DrugBank. / Clarifier le statut réglementaire : les 8 AMM sont annulées, il faut vérifier la disponibilité réelle du produit en France (autres circuits, autorisations en vigueur). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-etoposide-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Trois autres AMM annulées existent (ETOPOSIDE ACCORD 20 mg/mL, ETOPOPHOS 100 mg, ETOPOSIDE VIATRIS 20 mg/ml) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarifier le statut réglementaire : les 8 AMM sont annulées, il faut vérifier la disponibilité réelle du produit en France (autres circuits, » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Avopef (etoposide) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=acc1e443-ef7b-486f-a638-710a20e81059) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ETOPOSIDE TEVA 200 mg/10 ml, solution injectable pour perfusion est citée | Section sourcée ajoutée | [ETOPOSIDE TEVA 200 mg/10 ml, solution injectable pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60155667/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

