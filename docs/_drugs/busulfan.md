---
layout: default
title: Busulfan
parent: Preuves élevées (L1-L2)
nav_order: 125
evidence_level: L1
indication_count: 10
last_modified_at: 2026-12-25
description: "Busulfan : nouvelle indication prédite, Syndrome myélodysplasique (niveau de preuve L1). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "BUSULFAN"
predicted_indications: ["myelodysplastic syndrome", "refractory cytopenia of childhood", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "seborrheic keratosis", "simian immunodeficiency virus infection"]
---

# Busulfan
{: .fs-9 }

Niveau de preuve: **L1** | Indications prédites: **10** 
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

## Busulfan : De l'indication d'origine non renseignée au Syndrome Myélodysplasique
{: .text-alpha }

## Résumé en Une Phrase

Busulfan est un agent alkylant bifonctionnel, utilisé en France sous forme de solution à diluer pour perfusion et de comprimés pelliculés (Myleran). Les données compilées pour ce rapport ne précisent pas son indication d'origine.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **Syndrome Myélodysplasique**, avec **41 essais cliniques** et **18 publications** soutenant actuellement cette direction. Il s'agit d'un usage établi comme agent de conditionnement avant greffe allogénique de cellules souches, et non d'un traitement en monothérapie.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Syndrome myélodysplasique |
| Score de Prédiction TxGNN | 0,9962 |
| Niveau de Preuve | L1 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 5) |
| Nombre d'AMM | 5 (valides : 4) |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Busulfan (traduction non officielle) : « Le busulfan est un agent alkylant bifonctionnel dans lequel deux groupements méthanesulfonate labiles sont fixés aux extrémités opposées d'une chaîne alkyle à quatre atomes de carbone. En milieu aqueux, le busulfan s'hydrolyse en libérant les groupements méthanesulfonate. » Texte original en anglais : "Busulfan is a bifunctional alkylating agent in which two labile methanesulfonate groups are attached to opposite ends of a four-carbon alkyl chain. In aqueous media, busulfan hydrolyzes to release the methanesulfonate groups." ([DailyMed: busulfan prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=086a715e-4958-4bb5-9ebd-86171e6b6203), version du 2026-07-29 ; consulté le 2026-11-19). Sur la base des informations connues, le busulfan est un agent alkylant bifonctionnel qui forme des ponts entre les brins d'ADN et provoque une myéloablation.

Dans le syndrome myélodysplasique (SMD), il constitue l'ossature de nombreux schémas de conditionnement avant greffe allogénique de cellules souches hématopoïétiques. Il élimine les clones malins et libère de la place dans la moelle osseuse pour la prise de greffe du donneur. La greffe allogénique reste le seul traitement potentiellement curatif du SMD, notamment dans les formes à plus haut risque.

Il faut donc distinguer clairement cet usage : le busulfan agit ici comme agent de conditionnement, et non comme traitement modificateur de la maladie en monothérapie. Les données compilées n'indiquent pas d'indication d'origine, ce qui empêche de comparer précisément la similarité avec la nouvelle indication.

---

## Preuves d'Essais Cliniques

Parmi les 41 essais associés au SMD, voici les plus pertinents (priorité aux essais de pertinence élevée, de phases avancées et à effectif important) :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00005866](https://clinicaltrials.gov/study/NCT00005866) | Phase 3 | Terminé | 240 | Essai randomisé comparant busulfan-irradiation corporelle totale (ICT) et cyclophosphamide-ICT avant greffe de cellules souches périphériques de donneur apparenté HLA-identique dans le SMD avancé ou la LAM liée au SMD |
| [NCT00822393](https://clinicaltrials.gov/study/NCT00822393) | Phase 3 | Terminé | 570 | Conditionnement à base de tréosulfan versus conditionnement d'intensité réduite à base de busulfan dans la LAM ou le SMD chez des patients inéligibles aux schémas standards |
| [NCT04708054](https://clinicaltrials.gov/study/NCT04708054) | Phase 2/3 | En recrutement | 324 | Vénétoclax ajouté à un schéma de busulfan fractionné dans la LAM et le SMD à haut risque ; résultats d'efficacité non encore disponibles |
| [NCT05453552](https://clinicaltrials.gov/study/NCT05453552) | Phase 2/3 | Inconnu | 242 | G-CSF+décitabine+BUCY versus G-CSF+décitabine+BF dans le SMD à haut risque avant greffe allogénique |
| [NCT04713956](https://clinicaltrials.gov/study/NCT04713956) | Phase 2/3 | Inconnu | 242 | Même comparaison dans les AREB-1, AREB-2 et LAM secondaire à un SMD |
| [NCT00502905](https://clinicaltrials.gov/study/NCT00502905) | Phase 2 | Terminé | 200 | Busulfan IV avec fludarabine avant greffe allogénique dans la LAM et le SMD ; large jeu de données de conditionnement |
| [NCT02250937](https://clinicaltrials.gov/study/NCT02250937) | Phase 2 | Actif, hors recrutement | 116 | Vénétoclax avec busulfan séquentiel chronométré, cladribine et fludarabine avant greffe dans la LAM et le SMD |
| [NCT07183878](https://clinicaltrials.gov/study/NCT07183878) | Non applicable | En recrutement | 138 | Essai randomisé comparant BUCY avec vénétoclax et BUCY standard dans la LAM et le SMD à haut risque |
| [NCT01168219](https://clinicaltrials.gov/study/NCT01168219) | Phase 2 | Terminé | 68 | Azacitidine ajoutée à un conditionnement d'intensité réduite (busulfan, fludarabine, globuline antithymocyte) dans le SMD |
| [NCT01643668](https://clinicaltrials.gov/study/NCT01643668) | Phase 2 | Terminé | 34 | Conditionnement d'intensité réduite busulfan/clofarabine avant greffe allogénique ; effectif limité |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31606445](https://pubmed.ncbi.nlm.nih.gov/31606445/) | 2020 | ECR (phase 3) | The Lancet Haematology | Tréosulfan + fludarabine versus busulfan d'intensité réduite + fludarabine chez les patients âgés atteints de LAM ou de SMD ; essai de non-infériorité |
| [35617104](https://pubmed.ncbi.nlm.nih.gov/35617104/) | 2022 | Analyse finale d'essai randomisé | American Journal of Hematology | Le tréosulfan améliore les résultats par rapport au busulfan d'intensité réduite chez les patients âgés atteints de LAM ou de SMD |
| [36702138](https://pubmed.ncbi.nlm.nih.gov/36702138/) | 2023 | Essai randomisé de phase 3 | The Lancet Haematology | G-CSF + décitabine + busulfan-cyclophosphamide versus busulfan-cyclophosphamide sur la rechute dans le SMD ou la LAM secondaire |
| [42285355](https://pubmed.ncbi.nlm.nih.gov/42285355/) | 2026 | Essai randomisé de phase 2 | Transplantation and Cellular Therapy | Deux schémas de fractionnement du busulfan myéloablatif avec fludarabine et cladribine dans la LAM ou le SMD |
| [33425740](https://pubmed.ncbi.nlm.nih.gov/33425740/) | 2020 | Revue systématique et méta-analyse | Frontiers in Oncology | Résultats à long terme des conditionnements à base de tréosulfan versus busulfan dans le SMD et la LAM |
| [34692485](https://pubmed.ncbi.nlm.nih.gov/34692485/) | 2021 | Méta-analyse d'ECR | Frontiers in Oncology | Le conditionnement d'intensité réduite suivi d'une greffe allogénique est un choix pertinent dans la LAM et le SMD |
| [34489555](https://pubmed.ncbi.nlm.nih.gov/34489555/) | 2021 | Analyse rétrospective appariée | Bone Marrow Transplantation | Fludarabine/busulfan versus busulfan/cyclophosphamide comme conditionnement myéloablatif dans le SMD |
| [35296446](https://pubmed.ncbi.nlm.nih.gov/35296446/) | 2022 | Analyse rétrospective appariée | Transplantation and Cellular Therapy | Fludarabine/busulfan myéloablatif versus d'intensité réduite dans le SMD |
| [38197938](https://pubmed.ncbi.nlm.nih.gov/38197938/) | 2024 | Cohorte (phase 1) | Blood Advances | Maintenance prophylactique vénétoclax/azacitidine après greffe à conditionnement d'intensité réduite dans le SMD/LAM à haut risque |
| [40079242](https://pubmed.ncbi.nlm.nih.gov/40079242/) | 2025 | Revue | American Journal of Hematology | Greffe allogénique dans la myélofibrose et les syndromes myélodysplasiques |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61787869 | BUSULFAN TILLOMED 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | TILLOMED PHARMA (ALLEMAGNE) | Active |
| 61737211 | BUSULFAN FRESENIUS KABI 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | FRESENIUS KABI DEUTSCHLAND (ALLEMAGNE) | Active |
| 62722123 | BUSULFAN ACCORD 6 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 64700734 | MYLERAN 2 mg, comprimé pelliculé | Comprimé pelliculé | ASPEN PHARMA TRADING (IRLANDE) | Active |
| 65643325 | BUSILVEX 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | PIERRE FABRE MEDICAMENT | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-busulfan-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de BUSULFAN FRESENIUS KABI 6 mg/ml, solution à diluer pour perfusion (code CIS 61737211), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> BUSULFAN FRESENIUS KABI suivi par du cyclophosphamide (BuCy2) est indiqué comme traitement de conditionnement préalable à une greffe conventionnelle de cellules souches hématopoïétiques (CSH) chez l’adulte, lorsque cette association est considérée comme la meilleure option possible.
> BUSULFAN FRESENIUS KABI administré à la suite de fludarabine (FB) est indiqué comme traitement de conditionnement préalable à une greffe de cellules souches hématopoïétiques (CSH) chez l’adulte éligible à un conditionnement à intensité réduite (RIC).

Source : [BUSULFAN FRESENIUS KABI 6 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/busulfan-fresenius-kabi-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61737211 ; date d'AMM : 2014-09-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-busulfan-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (agent alkylant bifonctionnel) |
| Risque de Myélosuppression | Élevé (effet myéloablatif ; les données de graphe de connaissances signalent aussi thrombopénie, neutropénie, agranulocytose et anémie comme contre-indications associées) |
| Classification d'Émétogénicité | Données non disponibles ; veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | NFS avec formule, fonction hépatique (risque de maladie veino-occlusive), fonction rénale, surveillance pharmacocinétique pour un dosage ciblé |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques |

---

## Considérations de Sécurité

- **Contre-indications associées (graphe de connaissances, et non texte de notice)** : épilepsie, thrombopénie, neutropénie, agranulocytose, anémie (dont anémie macrocytaire et anémie de Fanconi), fibrose pulmonaire (dont post-inflammatoire), hyperglycémie, maladies infectieuses (dont fongiques et dermatophytoses), carence en potassium, hyperuricémie.
- **Interactions Médicamenteuses** : 100 interactions recensées. Parmi les principales :
  - **Majeure** : métronidazole
  - **Modérée** : aprépitant, miconazole
  - **Mineure** : lévofloxacine
  - Plusieurs autres de niveau non classé (amphotéricine B, vancomycine, corticoïdes, inhibiteurs de la pompe à protons, antiémétiques, etc.)
- **Points de vigilance liés à l'usage** : maladie veino-occlusive hépatique, prophylaxie des crises convulsives, dosage ciblé guidé par la pharmacocinétique.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Deux essais de phase 3 terminés (NCT00005866, NCT00822393) et plusieurs essais de phase 2/3 soutiennent l'usage du busulfan dans le conditionnement du SMD, ce qui correspond au niveau L1. Il s'agit toutefois d'un rôle de conditionnement et non d'un traitement en monothérapie, avec un profil de toxicité important.
- L'indication d'origine n'est pas documentée : la situation réglementaire reste à clarifier.

<!-- review:begin fr-lic-20261106-busulfan-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les quatre AMM françaises sont toutes annulées et l'indication d'origine n'est pas documentée : la situation réglementaire reste à clarifier. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-busulfan-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications de la notice de l'ANSM (données bloquantes pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Clarification du statut réglementaire en France et de l'indication d'origine
- Protocole de surveillance pharmacocinétique et de prévention de la maladie veino-occlusive et des crises convulsives
- Évaluation de la compatibilité des voies d'administration (non renseignée)

<!-- review:begin fr-lic-20261106-busulfan-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées) et de l'indication d'origine » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-busulfan-2 -->

**Autres indications prédites (à titre indicatif) :**
- Cytopénie réfractaire de l'enfant (L2, Proceed with Guardrails) : preuves limitées à de petites études de phase 2 et à des données monocentriques, dosage pédiatrique guidé par la pharmacocinétique.
- Anémie arégénérative (L1, Proceed with Guardrails) : l'essai de phase 3 porte sur des hémopathies malignes et non spécifiquement sur l'aplasie médullaire ; les schémas à base de cyclophosphamide restent la référence dans l'aplasie sévère.
- SMD non classé et infection par le VIH (L3, question de recherche) : preuves faibles ou limitées à un rôle de soutien.
- Délétion partielle du bras long du chromosome 5, anémie sidéroblastique congénitale, trouble neurodéveloppemental, kératose séborrhéique et infection par le virus de l'immunodéficience simienne (L5, Hold) : aucune preuve clinique, prédictions du modèle uniquement.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es quatre AMM françaises sont toutes annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: busulfan prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=086a715e-4958-4bb5-9ebd-86171e6b6203) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de BUSULFAN FRESENIUS KABI 6 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [BUSULFAN FRESENIUS KABI 6 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/busulfan-fresenius-kabi-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

