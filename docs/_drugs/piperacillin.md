---
layout: default
title: Piperacillin
parent: Prédiction du modèle uniquement (L5)
nav_order: 606
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Piperacillin : nouvelle indication prédite, Polyarthrite rhumatoïde (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "piperacillin"
predicted_indications: ["rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "sclerosing cholangitis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "WHIM syndrome"]
---

# Piperacillin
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

## Pipéracilline : D'un antibiotique bêta-lactamine à la polyarthrite rhumatoïde
{: .text-alpha }

## Résumé en Une Phrase

La pipéracilline est une pénicilline à large spectre (acyluréido-pénicilline) utilisée comme antibiotique injectable. Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **polyarthrite rhumatoïde**, avec un score élevé, mais **aucun essai clinique** et **aucune publication démontrant un bénéfice thérapeutique** ne soutiennent cette prédiction (les publications retrouvées sont des cas cliniques où la maladie coexiste avec des infections ou des toxicités médicamenteuses).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Polyarthrite rhumatoïde |
| Score de Prédiction TxGNN | 0,9994 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Piperacillin est (traduction non officielle) : « Inhibiteur des protéines bactériennes de liaison aux pénicillines ». Texte original en anglais : "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820), CC BY-SA 3.0 ; consulté le 2026-12-01). D'après les connaissances générales, la pipéracilline est une bêta-lactamine qui inhibe la synthèse de la paroi cellulaire bactérienne. Elle est utilisée seule ou associée au tazobactam (inhibiteur de bêta-lactamases) dans les infections bactériennes.

**Il n'existe pas de lien mécanistique crédible avec la polyarthrite rhumatoïde.** La pipéracilline n'a pas d'activité anti-inflammatoire ou immunomodulatrice connue pertinente pour cette maladie auto-immune. Le score élevé du modèle (0,9994) provient d'une prédiction du modèle TxGNN (apprentissage profond), sans donnée clinique à l'appui. Les publications retrouvées décrivent des patients atteints de polyarthrite rhumatoïde ayant développé des infections ou des toxicités (par ex. pancytopénie liée au méthotrexate, infection de prothèse articulaire) : cela reflète une co-occurrence, non un bénéfice thérapeutique.

Les autres indications prédites (syndromes génétiques rares, cholangite sclérosante, arthrose, néphropathie diabétique, syndrome WHIM, etc.) ne présentent pas non plus de lien mécanistique identifiable ni de preuve clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune publication ne démontre un effet thérapeutique. Les références les plus pertinentes retrouvées sont des cas cliniques et études de contexte, listées ci-dessous à titre d'information.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [34178513](https://pubmed.ncbi.nlm.nih.gov/34178513/) | 2021 | Cas clinique | Cureus | Pancytopénie liée au méthotrexate à faible dose dans la polyarthrite rhumatoïde |
| [38343452](https://pubmed.ncbi.nlm.nih.gov/38343452/) | 2024 | Cas clinique | Proc (Bayl Univ Med Cent) | Toxicité du méthotrexate à faible dose avec pancytopénie ; sauvetage par leucovorine |
| [37599303](https://pubmed.ncbi.nlm.nih.gov/37599303/) | 2023 | Cas clinique | Orthopädie | Infection de prothèse de genou à *Haemophilus influenzae* chez une patiente atteinte de polyarthrite rhumatoïde ; pipéracilline/tazobactam utilisée pour une pneumonie |
| [22605835](https://pubmed.ncbi.nlm.nih.gov/22605835/) | 2012 | Cas clinique | BMJ Case Rep | Péricardite purulente sous étanercept ; pipéracilline-tazobactam en traitement empirique |
| [41268563](https://pubmed.ncbi.nlm.nih.gov/41268563/) | 2025 | Cas clinique | Front Immunol | Érysipèle bulleux atypique à *E. coli* chez une patiente immunodéprimée atteinte de polyarthrite rhumatoïde |
| [33987340](https://pubmed.ncbi.nlm.nih.gov/33987340/) | 2021 | Cohorte | Ann Transl Med | Prévalence et caractéristiques des atteintes hépatiques induites par les antibiotiques |
| [41257433](https://pubmed.ncbi.nlm.nih.gov/41257433/) | 2026 | Modèle prédictif | Br J Clin Pharmacol | Modèle de prédiction de l'éosinophilie sous ampicilline/sulbactam ou pipéracilline/tazobactam |

## Informations de Marché en France

Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous. Le texte d'indication approuvée n'est pas renseigné.

<!-- review:begin fr-lic-20261201s-piperacillin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le médicament est commercialisé et **20 AMM valides** sont recensées. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-piperacillin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60284142 | PIPERACILLINE PANPHARMA 4 g, poudre pour solution injectable (I.M., I.V.) | Poudre pour solution injectable | PANPHARMA | Active |
| 60251352 | PIPERACILLINE PANPHARMA 1 g, poudre pour solution injectable (I.M., I.V.) | Poudre pour solution injectable | PANPHARMA | Active |
| 66252571 | PIPERACILLINE TAZOBACTAM VIATRIS 2 g/0,25 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | VIATRIS SANTE | Active |
| 67909536 | PIPERACILLINE/TAZOBACTAM SANDOZ 4 g/0,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | SANDOZ | Active |
| 63803382 | PIPERACILLINE/TAZOBACTAM PANPHARMA 2 g/250 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PANPHARMA | Active |
| 64554051 | PIPERACILLINE/TAZOBACTAM KABI 2 g/250 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 65844666 | PIPERACILLINE/TAZOBACTAM QILU 4 g/0,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | QILU PHARMA SPAIN (ESPAGNE) | Active |
| 69320440 | PIPERACILLINE/TAZOBACTAM REIG JOFRE 4 g/0,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | LABORATORIO REIG JOFRE (ESPAGNE) | Active |
| 61249272 | PIPERACILLINE/TAZOBACTAM TILLOMED 4 g/0,5 g poudre pour solution pour perfusion | Poudre pour solution pour perfusion | TILLOMED PHARMA (ALLEMAGNE) | Active |
| 62405443 | PIPERACILLINE/TAZOBACTAM KALCEKS 2 g/0,25 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | AS KALCEKS (LETTONIE) | Active |
| 63012514 | PIPERACILLINE/TAZOBACTAM PANPHARMA 4 g/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PANPHARMA | Active |
| 67726780 | PIPERACILLINE/TAZOBACTAM KALCEKS 4 g/0,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | AS KALCEKS (LETTONIE) | Active |
| 61008378 | PIPERACILLINE TAZOBACTAM VIATRIS 4 g/0,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | VIATRIS SANTE | Active |
| 60445784 | TAZOCILLINE 4 g/0,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PFIZER HOLDING FRANCE | Active |
| 67101191 | PIPERACILLINE/TAZOBACTAM SANDOZ 2 g/0,25 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | SANDOZ | Active |
| 60606515 | PIPERACILLINE/TAZOBACTAM REIG JOFRE 2 g/0,25 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | LABORATORIO REIG JOFRE (ESPAGNE) | Active |
| 62380285 | PIPERACILLINE/TAZOBACTAM ARROW 4 g/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 67873780 | TAZOCILLINE 2 g/0,25 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PFIZER HOLDING FRANCE | Active |
| 63455004 | PIPERACILLINE/TAZOBACTAM KABI 4 g/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 66739814 | PIPERACILLINE/TAZOBACTAM ARROW 2 g/250 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-piperacillin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PIPERACILLINE PANPHARMA 1 g, poudre pour solution injectable (I.M., I.V.) (code CIS 60251352), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Elles procèdent de l’activité antibactérienne et des caractéristiques pharmacocinétiques de la pipéracilline. Elles tiennent compte à la fois des études cliniques auxquelles a donné lieu le médicament et de sa place dans l’éventail des produits antibactériens actuellement disponibles.

Source : [PIPERACILLINE PANPHARMA 1 g, poudre pour solution injectable (I.M., I.V.) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60251352/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60251352 ; date d'AMM : 1997-12-05 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-piperacillin-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** (81 interactions recensées) : principales interactions notables :
  - **Majeure** : vancomycine
  - **Modérée** : doxycycline, tétracycline, minocycline, kanamycine, streptomycine, acide picosulfurique
  - **Mineure** : clarithromycine
  - Plusieurs autres interactions de niveau non déterminé (inhibiteurs de la pompe à protons, prednisone, prednisolone, morphine, simvastatine, etc.)
- **Point d'attention** : la pipéracilline nécessite un ajustement posologique en cas d'insuffisance rénale.

Veuillez consulter la notice pour les mises en garde et contre-indications détaillées, non disponibles dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique, aucune publication démontrant un bénéfice, et aucun lien mécanistique plausible entre un antibiotique bêta-lactamine et la polyarthrite rhumatoïde.

**Pour avancer, les éléments suivants seraient nécessaires :**
- Mécanisme d'action détaillé (DrugBank) et démonstration d'un effet immunomodulateur pertinent
- Données précliniques ou études de mécanisme étayant l'hypothèse
- Texte de la notice (mises en garde, contre-indications) auprès de l'ANSM
- Clarification du statut réglementaire (la plupart des AMM sont actives ; certaines sont abrogées ou archivées)

<!-- review:begin fr-lic-20261115-piperacillin-1 -->

> **Correction de vérification (2026-11-15)**: Texte initial : « Clarification du statut réglementaire (AMM annulées) » D’après la BDPM complète (CIS_bdpm et CIS_COMPO_bdpm, 2026-11-15), les spécialités contenant PIPÉRACILLINE, PIPÉRACILLINE SODIQUE, TAZOBACTAM SODIQUE comptent 23 AMM, dont 22 actives et 1 abrogées ou archivées. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt).

<!-- review:end fr-lic-20261115-piperacillin-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-15 | « Clarification du statut réglementaire (AMM annulée » → « Clarification du statut réglementaire (la plupart  » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt) |
| 2026-12-01 | « commercialisé, 20 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PIPERACILLINE PANPHARMA 1 g, poudre pour solution injectable (I.M., I.V.) est citée | Section sourcée ajoutée | [PIPERACILLINE PANPHARMA 1 g, poudre pour solution injectable (I.M., I.V.) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60251352/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

