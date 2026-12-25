---
layout: default
title: Zanubrutinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 827
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "ZANUBRUTINIB"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
description: "Zanubrutinib : nouvelle indication prédite, Leucémie myéloïde (myeloid leukemia) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Zanubrutinib
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Zanubrutinib: Leucémie myéloïde (myeloid leukemia)
{: .text-alpha }

## Résumé en Une Phrase

Zanubrutinib est un inhibiteur de la tyrosine kinase de Bruton (BTK), initialement utilisé pour le traitement du lymphome à cellules du manteau et d'autres hémopathies lymphoïdes à cellules B.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **leucémie myéloïde**, mais cette prédiction repose uniquement sur le calcul : **1 essai clinique** (phase 1, indirect) et **des publications portant surtout sur des maladies lymphoïdes** sont actuellement associés, sans preuve directe dans cette indication.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Leucémie myéloïde (myeloid leukemia) |
| Score de Prédiction TxGNN | 0.9965 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Zanubrutinib (traduction non officielle) : « Le zanubrutinib est un inhibiteur de petite molécule de la tyrosine kinase de Bruton (BTK). Le zanubrutinib forme une liaison covalente avec un résidu cystéine du site actif de la BTK, ce qui entraîne une inhibition de l'activité de la BTK. La BTK est une molécule de signalisation des voies du récepteur de l'antigène des lymphocytes B (BCR) et des récepteurs des cytokines. » Texte original en anglais : "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), version du 2026-09-04 ; consulté le 2026-11-19). Sur la base des informations connues, zanubrutinib fait partie de la classe des inhibiteurs de BTK de nouvelle génération. Son efficacité dans les hémopathies malignes à cellules B est établie, et la voie de signalisation BTK est active dans ces maladies.

Le rôle de cette voie dans la leucémie myéloïde est plausible mais non démontré : BTK est exprimée dans certains blastes myéloïdes et dans le microenvironnement myéloïde. Aucune donnée clinique directe ne soutient toutefois l'activité du zanubrutinib lui-même dans cette maladie.

Le score élevé du modèle TxGNN (apprentissage profond), 0.9965, peut refléter des similitudes que le modèle a apprises entre maladies apparentées, et non une preuve biologique ni une validation clinique. Les publications retrouvées concernent la LLC/lymphome lymphocytique, la macroglobulinémie de Waldenström et la sécurité des inhibiteurs de BTK, soit des maladies lymphoïdes et non myéloïdes : elles ne constituent qu'une preuve indirecte.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Phase 1 | Terminé | 86 | Étude d'escalade de dose du PRT2527 (inhibiteur de CDK9) en monothérapie ou associé au zanubrutinib ou au vénétoclax dans des hémopathies malignes en rechute/réfractaires. Le zanubrutinib n'est qu'un partenaire d'association possible pour les cohortes à cellules B : aucune preuve directe dans la leucémie myéloïde. |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | ECR (phase 3) | J Clin Oncol | SEQUOIA : zanubrutinib vs bendamustine-rituximab dans la LLC/LLS non traitée, suivi médian de 5 ans (maladie lymphoïde) |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Essai de phase 2 à bras unique | Lancet Haematol | Zanubrutinib chez des patients atteints d'hémopathies B intolérants à d'autres inhibiteurs de BTK |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Analyse groupée d'essais | Blood Adv | Bonne tolérance et efficacité dans la LLC/LLS intolérante à l'ibrutinib/acalabrutinib |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Analyse groupée d'essais | Blood Adv | Efficacité et sécurité dans la LLC/LLS avec del(17p) et/ou mutation TP53 (N = 301) |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Revue | Pharmaceutics | Inhibiteurs de tyrosine kinase dans les leucémies chroniques (LMC et LLC) |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Revue | Leukemia | Prise en charge de la macroglobulinémie de Waldenström par les inhibiteurs de BTK |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Revue / analyse de sécurité | Clin Lymphoma Myeloma Leuk | Réactivation du virus de l'hépatite B sous inhibiteurs de BTK |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Revue | Cancers | Hypogammaglobulinémie et risque infectieux sous inhibiteurs de BTK dans la LLC |
| [36325357](https://pubmed.ncbi.nlm.nih.gov/36325357/) | 2022 | Rapport de cas | Front Immunol | Cas rare de macroglobulinémie de Waldenström associée à une LAL-B |
| [42259539](https://pubmed.ncbi.nlm.nih.gov/42259539/) | 2026 | Rapport de cas | Ann Clin Lab Sci | Lymphome composite LLC/LLS et lymphome lymphoplasmocytaire avec neuropathie anti-MAG |

Aucune de ces publications ne démontre l'efficacité du zanubrutinib dans la leucémie myéloïde.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65919841 | BRUKINSA 80 mg, gélule | Gélule | BEONE MEDICINES IRELAND (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-zanubrutinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de BRUKINSA 80 mg, gélule (code CIS 65919841), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> BRUKINSA en monothérapie est indiqué pour le traitement de patients adultes atteints de macroglobulinémie de Waldenström (MW) qui ont reçu au moins un traitement antérieur, ou pour un traitement en première intention de patients inéligibles à une chimio-immunothérapie.
> BRUKINSA en monothérapie est indiqué pour le traitement de patients adultes atteints de lymphome de la zone marginale (LZM) ayant reçu au moins un traitement antérieur à base d’anticorps anti-CD20.

Source : [BRUKINSA 80 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/brukinsa-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65919841 ; date d'AMM : 2021-11-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-zanubrutinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de BTK), non cytotoxique conventionnel |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Numération formule sanguine, fonction hépatique et rénale ; surveillance de la réactivation du VHB et du risque infectieux (hypogammaglobulinémie), d'après la littérature |
| Protection de Manipulation | Veuillez consulter la notice |

---

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 100 interactions ont été recensées. Parmi celles listées, les interactions de niveau **majeur** concernent notamment : aprépitant, acide acétylsalicylique, dexaméthasone, clarithromycine, cobicistat, déférasirox, défériprone, lexidronam de samarium (153Sm), ibritumomab tiuxétan et tositumomab (I-131). Des interactions de niveau **modéré** sont rapportées avec la cimétidine, le miconazole, le clotrimazole, la métreleptine, la fenfluramine, la dexfenfluramine, le phénylbutyrate de glycérol, la sibutramine, le troglitazone et le chlorure de strontium Sr-89.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la leucémie myéloïde repose uniquement sur le modèle (niveau L4) : le seul essai associé est indirect et la littérature concerne des maladies lymphoïdes.

<!-- review:begin fr-lic-20261106-zanubrutinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour la leucémie myéloïde repose uniquement sur le modèle (niveau L4) : le seul essai associé est indirect et la littérature concerne des maladies lymphoïdes. De plus, l'AMM française est annulée et les données de sécurité de la notice sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-zanubrutinib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (MOA) et analyse du lien mécanistique avec la leucémie myéloïde
- Données précliniques ou cliniques directes du zanubrutinib dans la leucémie myéloïde
- Mises en garde et contre-indications issues de la notice ANSM
- Évaluation des interactions majeures pour un éventuel usage en association

<!-- review:begin fr-lic-20261106-zanubrutinib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Mises en garde et contre-indications issues de la notice ANSM / Évaluation de l'impact du statut annulé de l'AMM en France » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-zanubrutinib-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et les données de sécurité de la notice sont absentes » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Évaluation de l'impact du statut annulé de l'AMM en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de BRUKINSA 80 mg, gélule est citée | Section sourcée ajoutée | [BRUKINSA 80 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/brukinsa-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

