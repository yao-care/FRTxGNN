---
layout: default
title: Bosentan
parent: Prédiction du modèle uniquement (L5)
nav_order: 112
evidence_level: L5
indication_count: 8
monitor_inn: "bosentan"
predicted_indications: ["rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "pseudoxanthoma elasticum, forme fruste", "kyphoscoliotic heart disease", "elastoma", "gout", "hypertrichosis (disease)"]
last_modified_at: 2026-12-25
description: "Bosentan : nouvelle indication prédite, Polyarthrite rhumatoïde (rheumatoid arthritis) (niveau de preuve L5). En France, AMM dans la BDPM : 13 (valides : 13)"
---

# Bosentan
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Bosentan : antagoniste dual des récepteurs de l'endothéline → polyarthrite rhumatoïde (rheumatoid arthritis)
{: .text-alpha }

## Résumé en Une Phrase

Le bosentan est un antagoniste dual des récepteurs de l'endothéline (ETA/ETB), utilisé dans le domaine de l'hypertension artérielle pulmonaire.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **polyarthrite rhumatoïde (rheumatoid arthritis)**.
Les données compilées pour ce rapport ne contiennent **aucun essai clinique** et **aucune publication** qui étudie directement cette maladie chez l'humain ; seules des études précliniques chez la souris (dont une avec le bosentan) et des revues sur l'hypertension pulmonaire associée aux connectivites sont disponibles.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Polyarthrite rhumatoïde (rheumatoid arthritis) |
| Score de Prédiction TxGNN | 0,9980 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 13 sur 13) |
| Nombre d'AMM | 13 (valides : 13) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Bosentan (traduction non officielle) : « Le bosentan est un antagoniste spécifique et compétitif des récepteurs de l'endothéline de types ET A et ET B. Le bosentan présente une affinité légèrement plus élevée pour les récepteurs ET A que pour les récepteurs ET B. L'impact clinique du double blocage de l'endothéline est inconnu. » Texte original en anglais : "Bosentan is a specific and competitive antagonist at endothelin receptor types ET A and ET B. Bosentan has a slightly higher affinity for ET A receptors than for ET B receptors. The clinical impact of dual endothelin blockage is unknown." ([DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c), version du 2025-11-17 ; consulté le 2026-11-19). D'après les connaissances générales, le bosentan bloque les récepteurs ETA et ETB de l'endothéline-1, un peptide vasoconstricteur également impliqué dans l'inflammation.

L'endothéline-1 contribue à l'inflammation synoviale, à l'angiogenèse et à la libération de cytokines (TNF-alpha, IL-17, LTB4). Chez la souris, le bosentan a atténué l'arthrite induite par le collagène, via une voie liée au TNF-α (PMID 22249931). Une autre étude chez la souris montre aussi l'implication des endothélines dans l'arthrite induite par le zymosan (PMID 18515326).

Ces données restent toutefois limitées à des modèles animaux et à des revues sur l'hypertension pulmonaire associée aux connectivites. Aucune étude ne démontre un bénéfice du bosentan dans la polyarthrite rhumatoïde chez l'humain. Le lien mécanistique est plausible, mais hypothétique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [22249931](https://pubmed.ncbi.nlm.nih.gov/22249931/) | 2012 | Préclinique (modèle animal) | Inflammation Research | Le bosentan atténue l'arthrite induite par le collagène chez la souris ; rôle du TNF-α dans l'induction des gènes du système endothéline |
| [18515326](https://pubmed.ncbi.nlm.nih.gov/18515326/) | 2008 | Préclinique (modèle animal) | Journal of Leukocyte Biology | Les endothélines modulent la réaction inflammatoire dans l'arthrite induite par le zymosan (LTB4, TNF-α, CXCL-1) |
| [16766656](https://pubmed.ncbi.nlm.nih.gov/16766656/) | 2006 | Préclinique (modèle animal) | PNAS | L'hypernociception induite par l'IL-15 passe par l'IFN-γ, l'endothéline et les prostaglandines |
| [19969421](https://pubmed.ncbi.nlm.nih.gov/19969421/) | 2010 | Préclinique (modèle animal, sans bosentan) | Pain | Rôle de l'IL-17 dans l'hypernociception articulaire dans l'arthrite induite par antigène |
| [24268012](https://pubmed.ncbi.nlm.nih.gov/24268012/) | 2014 | Revue | Rheum Dis Clin North Am | Revue de l'hypertension artérielle pulmonaire associée aux connectivites |
| [16218473](https://pubmed.ncbi.nlm.nih.gov/16218473/) | 2005 | Revue | Lupus | HTAP associée aux connectivites, dont, plus rarement, la polyarthrite rhumatoïde |
| [20054770](https://pubmed.ncbi.nlm.nih.gov/20054770/) | 2009 | Cas clinique | Kardiologia Polska | Fillette sous bosentan pour un syndrome d'Eisenmenger, chez qui une arthrite juvénile a été diagnostiquée ensuite ; pas d'effet démontré sur l'arthrite |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65100183 | TRACLEER 62,5 mg, comprimé pelliculé | Comprimé pelliculé | ACTELION REGISTRATION | Active |
| 64664996 | BOSENTAN SUN 125 mg, comprimé pelliculé | Comprimé pelliculé | SUN PHARMACEUTICAL INDUSTRIES EUROPE (PAYS BAS) | Active |
| 68353583 | BOSENTAN STRAGEN 125 mg, comprimé pelliculé | Comprimé pelliculé | STRAGEN-FRANCE | Active |
| 64043587 | BOSENTAN ACCORD 125 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 67407786 | BOSENTAN ARROW 125 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ARROW GENERIQUES | Active |
| 62497388 | BOSENTAN ARROW 62,5 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 66311429 | BOSENTAN STRAGEN 62,5 mg, comprimé pelliculé | Comprimé pelliculé | STRAGEN-FRANCE | Active |
| 61868584 | BOSENTAN ACCORD 62,5 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 69176399 | BOSENTAN VIATRIS 125 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 64186770 | TRACLEER 32 mg, comprimé dispersible | Comprimé dispersible | JANSSEN CILAG INTERNATIONAL NV | Active |
| 65599067 | BOSENTAN SUN 62,5 mg, comprimé pelliculé | Comprimé pelliculé | SUN PHARMACEUTICAL INDUSTRIES EUROPE (PAYS BAS) | Active |
| 61855918 | TRACLEER 125 mg, comprimé pelliculé | Comprimé pelliculé | JANSSEN CILAG INTERNATIONAL NV | Active |
| 69545056 | BOSENTAN VIATRIS 62,5 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les données compilées indiquent 13 AMM pour des spécialités à base de bosentan (Tracleer, Bosentan Sun, Stragen, Accord, Arrow, Viatris), sous forme de comprimés pelliculés, pelliculés sécables et dispersibles. Les textes d'indication ne sont pas renseignés dans les données locales. Les données de statut disponibles sont incohérentes entre les champs; le statut de chaque AMM doit donc être vérifié auprès de l'ANSM.

<!-- review:begin fr-lic-20261106-bosentan-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les données de statut disponibles sont incohérentes entre les champs (le statut de marché indique « commercialisé » alors que les licences sont décrites comme annulées) ; le statut de chaque AMM doit donc être vérifié auprès de l'ANSM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-bosentan-1 -->

<!-- review:begin fr-lsmpc-20261225-bosentan-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TRACLEER 125 mg, comprimé pelliculé (code CIS 61855918), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de l’hypertension artérielle pulmonaire (HTAP) dans le but d’améliorer la tolérance à l’effort et les symptômes chez les patients en classe fonctionnelle OMS III.
> L’efficacité a été démontrée dans :
> l’hypertension artérielle pulmonaire primitive (idiopathique et héritable) l’hypertension artérielle pulmonaire associée à une sclérodermie sans pathologie interstitielle significative l’hypertension artérielle pulmonaire associée à une cardiopathie congénitale de type shunt gauche-droite avec syndrome d’Eisenmenger.

Source : [TRACLEER 125 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tracleer-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61855918 ; date d'AMM : 2002-05-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-bosentan-1 -->

## Considérations de Sécurité

- **Contre-indications possibles (relations de bases de données, hors texte de la notice)** : insuffisance hépatique, maladie hépatique, lésion hépatique d'origine médicamenteuse, maladie de la vésicule biliaire, thrombopénie, anémie, insuffisance cardiaque congestive, hyperbilirubinémie (dont syndrome de Gilbert), œdème pulmonaire, maladie veino-occlusive pulmonaire.
- **Interactions Médicamenteuses** : 244 interactions recensées. Parmi celles de niveau modéré : hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, pioglitazone, aprépitant, métronidazole, cimétidine, clarithromycine, cisapride, clotrimazole, ainsi que plusieurs antidiabétiques (canagliflozine, dapagliflozine, empagliflozine, ertugliflozine, chlorpropamide, acétohexamide).

Les mises en garde de la notice ne sont pas disponibles : veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Aucune étude ne porte directement sur l'effet du bosentan dans la polyarthrite rhumatoïde chez l'humain : les seules données sont précliniques ou concernent d'autres conditions. Le niveau de preuve est donc L5, malgré un score de prédiction élevé (0,9980).

**Pour avancer, les éléments suivants sont nécessaires :**
- Des études cliniques (au minimum de phase 2) dans la polyarthrite rhumatoïde
- Des données détaillées sur le mécanisme d'action
- Les mises en garde et contre-indications issues de la notice de l'ANSM
- Une évaluation du profil de sécurité (notamment hépatique et hématologique) dans cette population

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (le statut de marché indique « commercialisé » alors que les licences sont décrites comme annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tracleer (bosentan) prescribing information, Actelion Pharmaceuticals US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=749e42fb-2fe0-45dd-9268-b43bb3f4081c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TRACLEER 125 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [TRACLEER 125 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tracleer-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

