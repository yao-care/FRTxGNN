---
layout: default
title: Guselkumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 374
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Guselkumab : nouvelle indication prédite, Ostéoporose médicamenteuse (première prédiction) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées (textes d'indication…"
monitor_inn: "GUSELKUMAB"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "renal osteodystrophy", "congenital hypotrichosis with juvenile macular dystrophy", "primary release disorder of platelets", "Glanzmann thrombasthenia", "non-renal secondary hyperparathyroidism"]
---

# Guselkumab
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

## Guselkumab : De l'indication d'origine non renseignée à l'ostéoporose médicamenteuse
{: .text-alpha }

## Résumé en Une Phrase

Guselkumab est un anticorps monoclonal inhibiteur de la sous-unité p19 de l'IL-23, commercialisé sous le nom de Tremfya. Les données réglementaires compilées pour ce rapport ne précisent pas son indication d'origine.
Le modèle TxGNN place en tête de ses prédictions l'**ostéoporose médicamenteuse**, mais **aucun essai clinique ni aucune publication** ne soutient cette direction.

---

## Apercu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées (textes d'indication vides) |
| Nouvelle Indication Predite | Ostéoporose médicamenteuse (première prédiction) |
| Score de Prediction TxGNN | 0,9984 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

**Prédictions secondaires disposant de preuves (à vérifier avant d'y voir un repositionnement) :**

| Indication prédite | Score TxGNN | Niveau de preuve | Décision |
|------|------|------|------|

Les sept autres prédictions du classement (rétinopathie diabétique sévère non proliférante, rétinopathie diabétique, ostéodystrophie rénale, hypotrichose congénitale avec dystrophie maculaire juvénile, trouble de libération plaquettaire primaire, thrombasthénie de Glanzmann, hyperparathyroïdie secondaire non rénale) sont au niveau L5 avec la décision Hold.

---

## Pourquoi Cette Prediction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Guselkumab (traduction non officielle) : « Le guselkumab est un anticorps monoclonal humain IgG1λ qui se lie de façon sélective à la sous-unité p19 de l'interleukine 23 (IL-23) et inhibe son interaction avec le récepteur de l'IL-23. L'IL-23 est une cytokine naturelle impliquée dans les réponses inflammatoires et immunitaires normales. » Texte original en anglais : "Guselkumab is a human monoclonal IgG1λ antibody that selectively binds to the p19 subunit of interleukin 23 (IL-23) and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in normal inflammatory and immune responses." ([DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56), version du 2026-10-20 ; consulté le 2026-11-19). D'après les connaissances générales, guselkumab se lie à la sous-unité p19 de l'IL-23 et bloque l'axe IL-23/Th17, central dans plusieurs maladies inflammatoires à médiation immunitaire.

**Ostéoporose médicamenteuse (première prédiction).** La voie IL-23/IL-17 a été évoquée dans la résorption osseuse. Toutefois, aucune donnée fournie ne soutient un lien entre guselkumab et l'ostéoporose médicamenteuse. Le score élevé du modèle est une prédiction purement computationnelle et ne suffit pas à justifier une décision.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement pour l'ostéoporose médicamenteuse.

Les essais ci-dessous concernent les deux prédictions disposant de preuves. Ils sont présentés à titre de contexte.

**Psoriasis (essais les plus pertinents)**

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT03090100](https://clinicaltrials.gov/study/NCT03090100) | Phase 3 | Terminé | 1048 | Guselkumab versus sécukinumab dans le psoriasis en plaques modéré à sévère |
| [NCT03573323](https://clinicaltrials.gov/study/NCT03573323) | Phase 4 | Terminé | 1027 | Ixékizumab versus guselkumab sur 24 semaines dans le psoriasis en plaques |
| [NCT06039189](https://clinicaltrials.gov/study/NCT06039189) | Phase 3b | Terminé | 338 | Guselkumab versus placebo dans le psoriasis modéré à faible surface corporelle avec atteinte de sites spéciaux |
| [NCT02951533](https://clinicaltrials.gov/study/NCT02951533) | Phase 3b | Terminé | 119 | Guselkumab versus fumarates (Fumaderm) chez des patients naïfs de traitement systémique |
| [NCT02207244](https://clinicaltrials.gov/study/NCT02207244) | Phase 3 | Terminé | 992 | Efficacité et sécurité avec retrait randomisé et retraitement (VOYAGE 2) |
| [NCT02203032](https://clinicaltrials.gov/study/NCT02203032) | Phase 3 | Terminé | 872 | Guselkumab chez des patients en réponse inadéquate à l'ustékinumab |
| [NCT02207231](https://clinicaltrials.gov/study/NCT02207231) | Phase 3 | Terminé | 837 | Efficacité et sécurité versus placebo et comparateur actif |
| [NCT04914429](https://clinicaltrials.gov/study/NCT04914429) | Phase 4 | Terminé | 327 | Guselkumab versus placebo chez des participants chinois |

**Rectocolite hémorragique (essais les plus pertinents)**

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT04033445](https://clinicaltrials.gov/study/NCT04033445) | Phase 2b/3 | Actif, hors recrutement | 1064 | Étude QUASAR : efficacité et sécurité versus placebo dans la RCH modérée à sévère |
| [NCT05528510](https://clinicaltrials.gov/study/NCT05528510) | Phase 3 | Actif, hors recrutement | 418 | Induction sous-cutanée versus placebo |
| [NCT05242484](https://clinicaltrials.gov/study/NCT05242484) | Phase 2b | Actif, hors recrutement | 577 | Association guselkumab + golimumab versus monothérapies |
| [NCT03662542](https://clinicaltrials.gov/study/NCT03662542) | Phase 2a | Terminé | 214 | Preuve de concept de l'association guselkumab + golimumab |
| [NCT06260163](https://clinicaltrials.gov/study/NCT06260163) | Phase 3 | Actif, hors recrutement | 112 | Efficacité chez des participants pédiatriques |
| [NCT06663332](https://clinicaltrials.gov/study/NCT06663332) | Phase 3 | En recrutement | 196 | Extension à long terme (sécurité) chez l'enfant |

---

## Preuves de la Litterature

Aucune littérature associée n'est disponible actuellement pour l'ostéoporose médicamenteuse.

**Psoriasis**

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [28057360](https://pubmed.ncbi.nlm.nih.gov/28057360/) | 2017 | ECR | J Am Acad Dermatol | VOYAGE 1 : guselkumab versus adalimumab dans le psoriasis modéré à sévère |
| [28057361](https://pubmed.ncbi.nlm.nih.gov/28057361/) | 2017 | ECR | J Am Acad Dermatol | VOYAGE 2 : retrait randomisé et retraitement |
| [28635018](https://pubmed.ncbi.nlm.nih.gov/28635018/) | 2018 | ECR | Br J Dermatol | NAVIGATE : guselkumab après réponse inadéquate à l'ustékinumab |
| [31583255](https://pubmed.ncbi.nlm.nih.gov/31583255/) | 2019 | Méta-analyse en réseau | J Immunol Res | Efficacité et sécurité à court terme des inhibiteurs d'IL-17, IL-12/23 et IL-23 |
| [37436070](https://pubmed.ncbi.nlm.nih.gov/37436070/) | 2023 | Méta-analyse en réseau | Cochrane Database Syst Rev | Traitements systémiques du psoriasis en plaques chronique |
| [32880909](https://pubmed.ncbi.nlm.nih.gov/32880909/) | 2021 | ECR | Br J Dermatol | Ixékizumab versus guselkumab, résultats à 24 semaines |

**Rectocolite hémorragique**

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39706209](https://pubmed.ncbi.nlm.nih.gov/39706209/) | 2025 | ECR | Lancet | QUASAR : induction et maintenance de phase 3 contre placebo |
| [41544637](https://pubmed.ncbi.nlm.nih.gov/41544637/) | 2026 | ECR | Lancet Gastroenterol Hepatol | ASTRO : induction sous-cutanée de guselkumab |
| [37659673](https://pubmed.ncbi.nlm.nih.gov/37659673/) | 2023 | ECR | Gastroenterology | QUASAR, étude d'induction de phase 2b |
| [39425738](https://pubmed.ncbi.nlm.nih.gov/39425738/) | 2024 | Méta-analyse en réseau | Gastroenterology | Synthèse AGA 2024 sur l'efficacité comparée des thérapies avancées |
| [40407729](https://pubmed.ncbi.nlm.nih.gov/40407729/) | 2025 | Méta-analyse en réseau | Aliment Pharmacol Ther | Traitements d'entretien dans la RCH |
| [39572132](https://pubmed.ncbi.nlm.nih.gov/39572132/) | 2024 | Recommandations | Gastroenterology | Recommandations AGA sur la prise en charge pharmacologique de la RCH |

---

## Informations de Marche en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68372441 | TREMFYA 100 mg, solution injectable en seringue préremplie | Solution injectable | JANSSEN CILAG INTERNATIONAL NV | Active |
| 67296108 | TREMFYA 100 mg ONEPRESS, solution injectable en stylo prérempli | Solution injectable | JANSSEN CILAG INTERNATIONAL NV | Active |
| 61942337 | TREMFYA 200 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | JANSSEN CILAG INTERNATIONAL NV | Active |
| 63347637 | TREMFYA 200 mg, solution injectable en stylo prérempli | Solution injectable | JANSSEN CILAG INTERNATIONAL NV | Active |
| 63571286 | TREMFYA 100 mg PUSHPEN, solution injectable en stylo prérempli | Solution injectable | JANSSEN CILAG INTERNATIONAL NV | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM (TREMFYA) sont détenues par JANSSEN CILAG INTERNATIONAL NV (statut des AMM : voir l'Aperçu rapide). Le produit est commercialisé en France. Les essais enregistrés mentionnent une autorisation de mise sur le marché en France en 2018 pour le psoriasis en plaques.

<!-- review:begin fr-lic-20261124-guselkumab-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les deux AMM sont détenues par JANSSEN CILAG INTERNATIONAL NV et sont valides (2 AMM valides sur 2). » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-guselkumab-1 -->

---

<!-- review:begin fr-lsmpc-20261225-guselkumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TREMFYA 200 mg, solution à diluer pour perfusion (code CIS 61942337), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Psoriasis en plaques pédiatrique
> Tremfya est indiqué dans le traitement du psoriasis en plaques modéré à sévère chez l’enfant et l’adolescent à partir de 6 ans qui nécessite un traitement systémique.

Source : [TREMFYA 200 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tremfya-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61942337 ; date d'AMM : 2025-04-23 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-guselkumab-1 -->

## Considerations de Securite

**Interactions médicamenteuses** (100 interactions recensées ; principales ci-dessous)

- **Majeure :** adalimumab (association de deux biothérapies immunomodulatrices).
- **Modérée :** simvastatine, apixaban, warfarine, rivaroxaban, dicoumarol, lidocaïne, hydrocodone, théophylline, aminophylline, oxtriphylline, roflumilast, tacrolimus, fentanyl, nifédipine, anatoxine tétanique.
- **Mineure :** sels de zinc (sulfate, acétate, gluconate, chlorure).

Veuillez consulter la notice pour les mises en garde et contre-indications, qui ne sont pas disponibles dans les données compilées.

---

## Conclusion et Prochaines Etapes

**Décision : Hold** (pour l'ostéoporose médicamenteuse, première prédiction)

**Justification :**
- La prédiction repose uniquement sur le score du modèle (0,9984), sans essai ni publication, et aucun lien mécanistique n'est étayé par les données fournies. Le niveau de preuve est L5.
- Le psoriasis et la rectocolite hémorragique (niveau L1, Proceed with Guardrails) correspondent probablement à des indications déjà connues du produit. Il s'agit sans doute d'une lacune de données et non d'un repositionnement réel.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les notices ANSM (indications, mises en garde, contre-indications), car cette lacune bloque le criblage de sécurité.
- Vérifier le statut réglementaire réel de Tremfya en France.
- Obtenir les données sur le mécanisme d'action depuis DrugBank.
- Pour l'ostéoporose médicamenteuse : mener une revue de littérature préclinique sur l'axe IL-23/IL-17 et le remodelage osseux avant toute étude clinique.
- Pour la rectocolite hémorragique et le psoriasis : confirmer s'il s'agit d'indications déjà approuvées afin de les écarter du périmètre du repositionnement.
- Pour une population à risque (grossesse, allaitement, infections chroniques), prévoir un plan de surveillance de sécurité.

<!-- review:begin fr-lic-20261106-guselkumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier le statut réglementaire réel de Tremfya en France, les AMM disponibles étant toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-guselkumab-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « les AMM disponibles étant toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TREMFYA 200 mg, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [TREMFYA 200 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tremfya-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

