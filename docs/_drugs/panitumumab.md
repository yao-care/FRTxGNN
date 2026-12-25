---
layout: default
title: Panitumumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 575
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "PANITUMUMAB"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy"]
description: "Panitumumab : nouvelle indication prédite, Ostéoporose médicamenteuse (drug-induced osteoporosis) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Panitumumab
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **2** 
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

## Panitumumab: Ostéoporose médicamenteuse (drug-induced osteoporosis)
{: .text-alpha }

## Résumé en Une Phrase

Panitumumab est un anticorps monoclonal initialement utilisé pour le traitement du cancer colorectal métastatique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**ostéoporose médicamenteuse**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Ostéoporose médicamenteuse (drug-induced osteoporosis) |
| Score de Prédiction TxGNN | 0.9913 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Panitumumab (traduction non officielle) : « L'EGFR est une glycoprotéine transmembranaire appartenant à une sous-famille de récepteurs à activité tyrosine kinase de type I, comprenant EGFR, HER2, HER3 et HER4. L'EGFR est exprimé de manière constitutive dans les tissus épithéliaux normaux, notamment la peau et les follicules pileux. […] Le panitumumab se lie spécifiquement à l'EGFR des cellules normales comme des cellules tumorales et inhibe de manière compétitive la liaison des ligands de l'EGFR. » Texte original en anglais : "The EGFR is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases, including EGFR, HER2, HER3, and HER4. EGFR is constitutively expressed in normal epithelial tissues, including the skin and hair follicle. […] Panitumumab binds specifically to EGFR on both normal and tumor cells, and competitively inhibits the binding of ligands for EGFR." ([DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2), version du 2026-06-23 ; consulté le 2026-11-19). Sur la base des informations générales connues, le panitumumab est un anticorps monoclonal dirigé contre le récepteur de l'EGFR, dont l'efficacité dans le cancer colorectal métastatique est établie. Les données compilées pour ce rapport ne permettent pas de construire un lien mécanistique avec l'ostéoporose médicamenteuse.

La signalisation de l'EGFR a été évoquée dans la régulation du remodelage osseux (ostéoblastes et ostéoclastes), mais il s'agit d'un contexte général, non d'une preuve issue des données fournies. Le score élevé du modèle TxGNN (apprentissage profond) pour l'ostéoporose médicamenteuse (0,9913) reste une prédiction computationnelle, qui peut refléter des similitudes apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Par ailleurs, l'inhibition de l'EGFR pourrait plutôt perturber l'homéostasie osseuse et minérale (l'hypomagnésémie et l'hypocalcémie sont des effets indésirables connus du panitumumab). Cela plaide pour la prudence en matière de sécurité plutôt que pour un bénéfice thérapeutique.

**Seconde prédiction (pour information) :** la rétinopathie diabétique non proliférante sévère (score 0,9905, niveau L5, décision Hold). Aucun lien mécanistique n'est étayé par les données. Un anticorps systémique à toxicité cutanée et électrolytique notable, sans AMM active en France, se heurterait à des obstacles pratiques pour une indication oculaire chronique, où des options établies existent déjà (anti-VEGF, laser, contrôle glycémique).

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66403621 | VECTIBIX 20 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | AMGEN EUROPE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-panitumumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VECTIBIX 20 mg/ml, solution à diluer pour perfusion (code CIS 66403621), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Vectibix est indiqué pour le traitement des patients adultes atteints d’un cancer colorectal métastatique (CCRm) avec un statut RAS non muté (type sauvage) :
> • en première ligne en association avec un protocole FOLFOX ou FOLFIRI.
> • en seconde ligne en association avec un protocole FOLFIRI pour les patients qui ont reçu en première ligne un protocole de chimiothérapie à base de fluoropyrimidine (excluant l’irinotécan).
> • en monothérapie après échec des protocoles de chimiothérapie à base de fluoropyrimidine, oxaliplatine et irinotécan.

Source : [VECTIBIX 20 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/vectibix-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 66403621 ; date d'AMM : 2007-12-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-panitumumab-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (anticorps monoclonal anti-EGFR) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Électrolytes (magnésium, calcium), selon les effets indésirables connus ; pour le reste, consulter la notice |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 27 interactions recensées. Parmi les principales :
  - **Majeures** : bevacizumab, irinotécan (y compris liposomal), amiodarone, trioxyde d'arsenic, dofétilide, dronédarone, dropéridol, acide aminolévulinique, lévacétylméthadol.
  - **Modérées** : inhibiteurs de la pompe à protons (oméprazole, ésoméprazole, lansoprazole, dexlansoprazole, pantoprazole, rabéprazole), méthoxsalène, acide aminolévulinique (topique), disopyramide, idélalisib.

Les mises en garde et contre-indications de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, sans données de mécanisme d'action, et avec un signal de sécurité plausible (troubles du magnésium et du calcium) allant à l'encontre d'un bénéfice osseux.

<!-- review:begin fr-lic-20261106-panitumumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, sans données de mécanisme d'action, et avec un signal de sécurité plausible (troubles du magnésium et du calcium) allant à l'encontre d'un bénéfice osseux. L'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-panitumumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (via DrugBank)
- Études précliniques sur le rôle de l'EGFR dans l'os et sur l'effet du panitumumab sur le métabolisme osseux
- Revue de la littérature et des registres d'essais pour l'ostéoporose médicamenteuse
- Clarification de la disponibilité commerciale du produit en France

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « L'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 66403621 (VECTIBIX 20 mg/ml) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VECTIBIX 20 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [VECTIBIX 20 mg/ml, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/vectibix-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

