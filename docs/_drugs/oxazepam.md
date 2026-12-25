---
layout: default
title: Oxazepam
parent: Preuves modérées (L3-L4)
nav_order: 565
evidence_level: L3
indication_count: 1
last_modified_at: 2026-12-25
description: "Oxazepam : nouvelle indication prédite, Insomnie (niveau de preuve L3). Indication d'origine : Anxiété"
monitor_inn: "oxazepam"
predicted_indications: ["insomnia (disease)"]
---

# Oxazepam
{: .fs-9 }

Niveau de preuve: **L3** | Indications prédites: **1** 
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

## Oxazépam : De l'anxiété et du delirium de sevrage alcoolique à l'insomnie
{: .text-alpha }

## Résumé en Une Phrase

L'oxazépam est une benzodiazépine initialement utilisée pour traiter l'anxiété et le delirium de sevrage alcoolique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**insomnie**, mais aucun essai clinique n'est enregistré et seules quelques publications touchent réellement ce sujet (dont **2 essais comparatifs** directement pertinents).

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Anxiété ; delirium de sevrage alcoolique (le texte d'indication des AMM françaises n'est pas renseigné) |
| Nouvelle Indication Prédite | Insomnie |
| Score de Prédiction TxGNN | 0,9986 |
| Niveau de Preuve | L3 |
| Statut de Marché en France | Commercialisé (autorisations valides : 12 sur 12) |
| Nombre d'AMM | 12 (valides : 12) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Oxazepam est (traduction non officielle) : « Récepteur GABA-A ; modulateur allostérique positif de canal anionique ». Texte original en anglais : "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL568 (oxazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL568), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des connaissances générales sur la classe, l'oxazépam est une benzodiazépine qui renforce la neurotransmission inhibitrice médiée par le récepteur GABA-A, ce qui produit des effets sédatifs, hypnotiques et anxiolytiques. Ce lien est déduit de la classe pharmacologique et non d'un enregistrement fourni.

L'anxiété et l'insomnie sont fréquemment associées, et les troubles du sommeil font partie du tableau du sevrage alcoolique. Un médicament qui apaise l'hyperexcitabilité nerveuse peut donc plausiblement faciliter l'endormissement et le maintien du sommeil. L'oxazépam est un agent d'action courte à intermédiaire, sans métabolite actif, ce qui pourrait convenir au maintien du sommeil, mais les données fournies ne le démontrent pas.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

---

## Preuves de la Littérature

Seules les publications pertinentes sont listées ; plusieurs références sont sans rapport avec l'oxazépam dans l'insomnie (agomélatine, paroxétine) et ont été écartées.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [6691478](https://pubmed.ncbi.nlm.nih.gov/6691478/) | 1984 | Essai comparatif | Am J Psychiatry | Oxazépam et flurazépam améliorent certaines mesures polysomnographiques du sommeil chez 14 patients atteints d'insomnie chronique ; le flurazépam entraîne une somnolence diurne importante, pas l'oxazépam ; un certain effet rebond est noté |
| [29749262](https://pubmed.ncbi.nlm.nih.gov/29749262/) | 2018 | Essai randomisé | Ann Pharmacother | Comparaison mélatonine vs oxazépam sur l'anxiété et la qualité du sommeil après infarctus avec sus-décalage du segment ST |
| [17317444](https://pubmed.ncbi.nlm.nih.gov/17317444/) | 2007 | Étude clinique / synthèse | Arch Gerontol Geriatr | Efficacité et sécurité des hypnotiques dans l'insomnie chez les plus de 70 ans (60 patients âgés) |
| [29844949](https://pubmed.ncbi.nlm.nih.gov/29844949/) | 2018 | Cohorte | PeerJ | Utilisation potentiellement inappropriée des benzodiazépines et des médicaments Z chez les personnes âgées |
| [6139491](https://pubmed.ncbi.nlm.nih.gov/6139491/) | 1983 | Étude clinique | JAMA | Syndrome de sevrage après substitution d'une benzodiazépine à action longue par une à action courte (dont oxazépam à la place du diazépam) |
| [23330992](https://pubmed.ncbi.nlm.nih.gov/23330992/) | 2013 | Revue | Expert Opin Drug Metab Toxicol | Pharmacocinétique des anxiolytiques |
| [36340306](https://pubmed.ncbi.nlm.nih.gov/36340306/) | 2022 | Revue | J Clin Exp Hepatol | Prise en charge du sevrage alcoolique en cas d'hépatopathie alcoolique (pertinence indirecte) |

---

## Informations de Marché en France

Le statut des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous ; le médicament est commercialisé en France. Le texte des indications approuvées n'est pas renseigné.

<!-- review:begin fr-lic-20261124-oxazepam-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 10 AMM sur 10 sont valides ; » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-oxazepam-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69891695 | OXAZEPAM BIOGARAN 10 mg, comprimé | Comprimé | NEURAXPHARM FRANCE | Active |
| 64895095 | OXAZEPAM SUBSTIPHARM 10 mg, comprimé | Comprimé | SUBSTIPHARM | Active |
| 68431270 | OXAZEPAM ARROW 25 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 60351986 | SERESTA 50 mg, comprimé sécable | Comprimé sécable | NEURAXPHARM FRANCE | Active |
| 60809355 | OXAZEPAM ARROW 10 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 69296733 | OXAZEPAM ARROW 50 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 64266138 | OXAZEPAM BIOGARAN 50 mg, comprimé sécable | Comprimé sécable | NEURAXPHARM FRANCE | Active |
| 68269975 | SERESTA 10 mg, comprimé | Comprimé | NEURAXPHARM FRANCE | Active |
| 62668647 | OXAZEPAM SUBSTIPHARM 50 mg, comprimé sécable | Comprimé sécable | SUBSTIPHARM | Active |
| 64958243 | OXAZEPAM ARROW 5 mg, comprimé | Comprimé | ARROW GENERIQUES | Active |
| 60735990 | OXAZEPAM VIATRIS 10 mg, comprimé | Comprimé | VIATRIS SANTE | Active |
| 63851270 | OXAZEPAM VIATRIS 50 mg, comprimé sécable | Comprimé sécable | VIATRIS SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-oxazepam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SERESTA 50 mg, comprimé sécable (code CIS 60351986), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement symptomatique des manifestations anxieuses sévères et/ou invalidantes.
> · Prévention et traitement du delirium tremens et des autres manifestations du sevrage alcoolique.

Source : [SERESTA 50 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60351986/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60351986 ; date d'AMM : 1986-10-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-oxazepam-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances (et non du texte de la notice)** : trouble anxieux, troubles névrotiques, dysthymie, porphyries, maladie rénale, maladie hépatique, maladie de la vésicule biliaire, troubles psychotiques et schizo-affectifs, hypotension, syndrome d'apnée du sommeil, insuffisance respiratoire, maladie pulmonaire, troubles liés à l'usage de substances et dépendance, trouble de la personnalité, trouble explosif intermittent.
- **Interactions Médicamenteuses** : 163 interactions recensées. Les plus importantes sont de niveau **majeur** avec la morphine (y compris sa forme liposomale), en lien avec la dépression additive du système nerveux central et respiratoire. Plusieurs interactions modérées concernent notamment le bupropion, le métoclopramide, le dronabinol, la nabilone, l'opium, la sibutramine et le tédaglutide. Les interactions avec les antiacides (hydroxyde d'aluminium, de magnésium, carbonate de calcium, etc.) sont mineures.
- **Remarque sur la littérature** : les publications signalent un risque de syndrome de sevrage et d'usage inapproprié des benzodiazépines chez les personnes âgées.

Les mises en garde et contre-indications de la notice officielle n'ont pas pu être obtenues ; veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le score de prédiction est très élevé, et deux études comparatives anciennes ou de petite taille vont dans le sens d'un effet sur le sommeil, mais aucun essai clinique n'est enregistré. Le médicament est commercialisé en France (statut des AMM : voir l'Aperçu rapide), et les données de sécurité issues de la notice sont absentes (lacune bloquante pour le criblage de sécurité).
- La classe des benzodiazépines est déjà largement utilisée dans l'insomnie ; l'intérêt d'un repositionnement de l'oxazépam reste donc à démontrer par rapport aux options existantes, compte tenu des risques de dépendance, de sevrage et de dépression respiratoire.

<!-- review:begin fr-lic-20261124-oxazepam-2 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « (10 AMM valides sur 10) » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-oxazepam-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde, contre-indications) auprès de l'ANSM
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Réaliser une revue systématique ciblée de l'oxazépam dans l'insomnie, ou un essai contrôlé récent, avec comparaison aux hypnotiques actuels
- Évaluer la compatibilité de la voie d'administration et la sécurité chez les populations à risque (personnes âgées, insuffisance respiratoire, hépatique ou rénale)

<!-- review:begin fr-lic-20261106-oxazepam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Obtenir les données détaillées sur le mécanisme d'action (DrugBank) / Clarifier la raison de l'annulation des AMM et le statut réglementaire actuel » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-oxazepam-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Clarifier la raison de l'annulation des AMM et le statut réglementaire actuel » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL568 (oxazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL568) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SERESTA 50 mg, comprimé sécable est citée | Section sourcée ajoutée | [SERESTA 50 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60351986/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

