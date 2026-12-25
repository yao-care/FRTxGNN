---
layout: default
title: Pramipexole
parent: Preuves modérées (L3-L4)
nav_order: 620
evidence_level: L4
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "PRAMIPEXOLE"
predicted_indications: ["attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "attention deficit hyperactivity disorder, inattentive type", "specific developmental disorder", "chondromyxoid fibroma", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies", "schizophrenia", "atypical glycine encephalopathy"]
description: "Pramipexole : nouvelle indication prédite, Attention deficit-hyperactivity disorder (niveau de preuve L4). En France, AMM dans la BDPM : au moins 20"
---

# Pramipexole
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **10** 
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

## Pramipexole: Attention deficit-hyperactivity disorder
{: .text-alpha }

## Résumé en Une Phrase

Pramipexole est un agoniste dopaminergique D2/D3, initialement utilisé dans le traitement de la maladie de Parkinson et du syndrome des jambes sans repos.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **trouble déficit de l'attention avec hyperactivité (TDAH)**, mais aucun essai clinique n'est enregistré et les **7 publications** retrouvées sont presque toutes indirectes (une seule étude de cas évoque le TDAH en comorbidité).

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Attention deficit-hyperactivity disorder |
| Score de Prédiction TxGNN | 1.0000 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Pramipexole (traduction non officielle) : « Le pramipexole est un agoniste dopaminergique non ergoté présentant une spécificité relative in vitro élevée et une activité intrinsèque complète au niveau de la sous-famille D 2 des récepteurs dopaminergiques, se liant avec une affinité plus élevée aux sous-types de récepteurs D 3 qu'aux sous-types D 2 ou D 4. Maladie de Parkinson Le mécanisme d'action précis du pramipexole dans le traitement de la maladie de Parkinson est inconnu, bien que l'on pense qu'il soit lié à sa capacité à stimuler les récepteurs dopaminergiques dans le striatum. » Texte original en anglais : "Pramipexole is a non-ergot dopamine agonist with high relative in vitro specificity and full intrinsic activity at the D 2 subfamily of dopamine receptors, binding with higher affinity to D 3 than to D 2 or D 4 receptor subtypes. Parkinson’s Disease The precise mechanism of action of pramipexole as a treatment for Parkinson's disease is unknown, although it is believed to be related to its ability to stimulate dopamine receptors in the striatum." ([DailyMed: pramipexole dihydrochloride prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29b639e3-25a5-4c2f-b4ea-a119db79fe0c), version du 2026-09-09 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, le pramipexole est un agoniste dopaminergique non ergoté, à affinité préférentielle pour les récepteurs D3. Son efficacité dans la maladie de Parkinson et le syndrome des jambes sans repos repose sur la stimulation dopaminergique.

Une dérégulation dopaminergique est impliquée dans le TDAH, ce qui fournit un lien mécanistique plausible. Toutefois, ce lien reste théorique : aucun essai n'est enregistré, et la littérature retrouvée est surtout indirecte (revues sur le syndrome des jambes sans repos, essai randomisé dans le syndrome de Gilles de la Tourette, travaux sur l'hétéromérisation des récepteurs D4). Le score TxGNN très élevé est une prédiction du modèle et ne remplace pas une preuve clinique.

Les autres prédictions du modèle (rang 2 à 10) sont, pour la plupart, sans lien mécanistique identifiable ni preuve. La seule exception est la **schizophrénie** (rang 9, niveau L1, essai de phase 3 NCT01320982 et plusieurs études randomisées), qui mériterait une évaluation séparée.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [22407510](https://pubmed.ncbi.nlm.nih.gov/22407510/) | 2012 | ECR (syndrome de Gilles de la Tourette, indirect pour le TDAH) | Movement Disorders | Essai multicentrique contrôlé contre placebo du pramipexole dans le syndrome de Gilles de la Tourette, trouble neurodéveloppemental apparenté ; hypothèse d'une hypersensibilité dopaminergique centrale |
| [37342213](https://pubmed.ncbi.nlm.nih.gov/37342213/) | 2023 | Cas clinique | Frontiers in Pain Research | Rémission de lombalgie chronique et de dysesthésie orale chez un patient avec TDAH comorbide, traité par atomoxétine et pramipexole |
| [19412489](https://pubmed.ncbi.nlm.nih.gov/19412489/) | 2006 | Revue | Neuropsychiatric Disease and Treatment | Utilisation du pramipexole dans le syndrome des jambes sans repos (pas de données sur le TDAH) |
| [18656214](https://pubmed.ncbi.nlm.nih.gov/18656214/) | 2008 | Revue | Revue Neurologique | Revue sur le syndrome des jambes sans repos (pas de données directes sur le TDAH) |
| [24992083](https://pubmed.ncbi.nlm.nih.gov/24992083/) | 2014 | Étude clinique (autre médicament, pipéribédil, dans la maladie de Parkinson) | Clinical Neuropharmacology | Comparaison de la vigilance sous pipéribédil versus pramipexole et ropinirole, chez des patients parkinsoniens somnolents |
| [34182128](https://pubmed.ncbi.nlm.nih.gov/34182128/) | 2021 | Préclinique / in vitro | Pharmacological Research | Hétéromérisation entre récepteurs α2A-adrénergiques et variants du récepteur dopaminergique D4, avec implications pour les troubles du contrôle des impulsions et le TDAH |
| [38649244](https://pubmed.ncbi.nlm.nih.gov/38649244/) | 2024 | Cas clinique | BMJ Case Reports | Hypokaliémie liée à une consommation excessive de colas ; le TDAH et le pramipexole ne figurent que dans les antécédents du patient (sans lien avec l'efficacité) |

---

## Informations de Marché en France

Les textes d'indication approuvée ne sont pas renseignés dans les données compilées.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67527910 | SIFROL 0,26 mg, comprimé à libération prolongée | Comprimé à libération prolongée | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 60267171 | SIFROL 1,05 mg, comprimé à libération prolongée | Comprimé à libération prolongée | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 67696401 | PRAMIPEXOLE ZENTIVA 0,18 mg, comprimé sécable | Comprimé sécable | ZENTIVA FRANCE | Active |
| 63005092 | PRAMIPEXOLE TEVA 0,18 mg, comprimé | Comprimé | TEVA (PAYS-BAS) | Active |
| 66881233 | SIFROL 0,7 mg, comprimé | Comprimé | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 69716450 | PRAMIPEXOLE TEVA 0,7 mg comprimé | Comprimé | TEVA (PAYS-BAS) | Active |
| 67432729 | SIFROL 0,52 mg, comprimé à libération prolongée | Comprimé à libération prolongée | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 69016117 | SIFROL 0,18 mg, comprimé | Comprimé | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 69922895 | SIFROL 2,1 mg, comprimé à libération prolongée | Comprimé à libération prolongée | BOEHRINGER INGELHEIM INTERNATIONAL | Active |
| 60949122 | PRAMIPEXOLE SANDOZ LP 0,52 mg, comprimé à libération prolongée | Comprimé à libération prolongée | SANDOZ | Active |
| 61129497 | PRAMIPEXOLE ARROW LAB 0,18 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 61623204 | PRAMIPEXOLE SANDOZ LP 1,05 mg, comprimé à libération prolongée | Comprimé à libération prolongée | SANDOZ | Active |
| 61675795 | PRAMIPEXOLE EG 0,18 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61996139 | OPRYMEA 0,18 mg, comprimé | Comprimé | KRKA (SLOVENIE) | Active |
| 62286576 | OPRYMEA 0,52 mg, comprimé à libération prolongée | Comprimé à libération prolongée | KRKA (SLOVENIE) | Active |
| 63489405 | PRAMIPEXOLE EG 0,7 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 64027031 | OPRYMEA 0,7 mg, comprimé | Comprimé | KRKA (SLOVENIE) | Active |
| 64264685 | PRAMIPEXOLE VIATRIS 0,7 mg, comprimé | Comprimé | VIATRIS SANTE | Active |
| 64487282 | PRAMIPEXOLE ZENTIVA LP 0,26 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ZENTIVA FRANCE | Active |
| 64689437 | PRAMIPEXOLE BIOGARAN 0,70 mg, comprimé | Comprimé | BIOGARAN | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-pramipexole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SIFROL 1,05 mg, comprimé à libération prolongée (code CIS 60267171), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> SIFROL est indiqué chez les adultes pour le traitement des symptômes et signes de la maladie de Parkinson idiopathique, en monothérapie (sans lévodopa) ou en association à la lévodopa, quand lorsqu’au cours de l’évolution de la maladie, au stade avancé, l’effet de la lévodopa s’épuise ou devient inconstant et que des fluctuations de l’effet thérapeutique apparaissent (fluctuations de type fin de dose ou effets « on-off »).
> SIFROL est indiqué chez les adultes pour le traitement symptomatique du syndrome idiopathique des jambes sans repos modéré à sévère à des doses allant jusqu’à 0,54 mg de la forme base (0,75 mg de la forme sel) (voir rubrique 4.2.).

Source : [SIFROL 1,05 mg, comprimé à libération prolongée — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/sifrol-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60267171 ; date d'AMM : 2009-10-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pramipexole-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : atrophie multisystématisée, syndrome de tachycardie orthostatique posturale, hypotension orthostatique, dyskinésie d'origine médicamenteuse, maladie rénale, troubles psychotiques, schizophrénie et troubles apparentés (trouble schizophréniforme, trouble schizo-affectif), troubles mentaux, mélanome, syndrome d'apnée du sommeil (obstructive ou non), syndrome d'hypoventilation centrale congénitale, narcolepsie (avec ou sans cataplexie), maladies du système nerveux central, sclérose concentrique de Balo, adrénoleucodystrophie liée à l'X.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Modérées : morphine (y compris liposomale), cimétidine, dronabinol, nabilone, métoclopramide, opium
  - Mineures : ranitidine (y compris citrate de bismuth)
  - Niveau non précisé : notamment calcitriol, pantoprazole, glimépiride, métformine, oméprazole, vancomycine

Les mises en garde et contre-indications de la notice officielle n'ont pas pu être consultées : veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Pour le TDAH, aucun essai n'est enregistré et aucune donnée d'efficacité directe n'existe ; le niveau de preuve est L4 malgré un score TxGNN très élevé (1.0000). Par ailleurs, de nombreuses AMM françaises sont valides (statut des AMM : voir l'Aperçu rapide) et le médicament est commercialisé.

<!-- review:begin fr-lic-20261124-pramipexole-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « les 9 AMM françaises sont toutes valides » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-pramipexole-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action
- Notice officielle (mises en garde et contre-indications) auprès de l'ANSM
- Études précliniques ou essais pilotes directement dans le TDAH
- Évaluation séparée de la schizophrénie (niveau L1) : résultats publiés de NCT01320982 et de l'ECR PMID 35921506, avec vigilance sur le risque d'aggravation psychotique
- Clarification du statut réglementaire en France

<!-- review:begin fr-lic-20261106-pramipexole-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pramipexole-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: pramipexole dihydrochloride prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29b639e3-25a5-4c2f-b4ea-a119db79fe0c) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SIFROL 1,05 mg, comprimé à libération prolongée est citée | Section sourcée ajoutée | [SIFROL 1,05 mg, comprimé à libération prolongée — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/sifrol-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

