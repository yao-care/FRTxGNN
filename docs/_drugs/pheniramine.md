---
layout: default
title: Pheniramine
parent: Prédiction du modèle uniquement (L5)
nav_order: 594
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "pheniramine"
predicted_indications: ["nasal cavity disease"]
description: "Pheniramine : nouvelle indication prédite, Nasal cavity disease (niveau de preuve L5). En France, AMM dans la BDPM : 9 (valides : 9)"
---

# Pheniramine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Pheniramine: Nasal cavity disease
{: .text-alpha }

## Résumé en Une Phrase

La phéniramine est un antihistaminique H1 de première génération, initialement utilisé dans la rhinite allergique, la rhinite vasomotrice, la pharyngite, le rhume et l'urticaire.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Nasal cavity disease |
| Score de Prédiction TxGNN | 0.9928 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 9 sur 9) |
| Nombre d'AMM | 9 (valides : 9) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Pheniramine est (traduction non officielle) : « Antagoniste des récepteurs H1 de l'histamine ». Texte original en anglais : "Histamine H1 receptor antagonist" ([ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653), CC BY-SA 3.0 ; consulté le 2026-12-01). Sur la base des informations connues, la phéniramine appartient à la classe des antihistaminiques H1 de première génération. Son action repose sur le blocage des récepteurs H1 de l'histamine, avec des effets anticholinergiques et sédatifs habituels dans cette classe.

L'urticaire et l'angioedème figurent déjà parmi les indications d'origine du médicament. L'urticaire allergique est donc mécanistiquement cohérente avec le blocage H1 connu. Le score TxGNN élevé reflète surtout ce chevauchement avec des indications existantes, et non un véritable signal de repositionnement.

Ces deux prédictions ne reposent sur aucun essai ni publication.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [40324831](https://pubmed.ncbi.nlm.nih.gov/40324831/) | 2025 | Rapport de cas | Indian J Pharmacol | Perte de connaissance après administration concomitante de phéniramine IV et d'hydrocortisone lors d'une réaction anaphylactique : événement indésirable grave |
| [40125237](https://pubmed.ncbi.nlm.nih.gov/40125237/) | 2025 | Rapport de cas | Cureus | Réaction d'hypersensibilité immédiate à la phéniramine dans un syndrome d'hypersensibilité médicamenteuse multiple |
| [16854350](https://pubmed.ncbi.nlm.nih.gov/16854350/) | 2006 | Rapport de cas | Allergol Immunopathol | Œdème facial menaçant le pronostic vital après ingestion d'une chenille processionnaire du pin, mimant une réaction allergique |
| [2859711](https://pubmed.ncbi.nlm.nih.gov/2859711/) | 1985 | Revue | Z Hautkr | Revue mondiale de l'astémizole, comparé à des antihistaminiques classiques dont la phéniramine ; ne concerne pas directement la phéniramine |

Ces publications ne documentent pas l'efficacité de la phéniramine dans l'urticaire allergique : trois portent sur des événements indésirables ou des cas atypiques.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60759678 | PARACETAMOL/VITAMINE C/PHENIRAMINE VIATRIS CONSEIL SANS SUCRE 500 mg/200 mg/25 mg, poudre… | Poudre pour solution buvable | VIATRIS SANTE | Active |
| 69329731 | FERVEX ADULTES, granulés pour solution buvable en sachet | Granulés pour solution buvable | UPSA | Active |
| 69738404 | FERVEX ADULTES FRAMBOISE, granulés pour solution buvable en sachet | Granulés pour solution buvable | UPSA | Active |
| 66238760 | RHINOFEBRAL SANS SUCRE, poudre pour solution buvable en sachet édulcorée à laspartam | Poudre pour solution buvable | KENVUE FRANCE | Active |
| 61697350 | HUMEXLIB ETAT GRIPPAL PARACETAMOL/VITAMINE C/PHENIRAMINE 500 mg/200 mg/25 mg SANS SUCRE,… | Poudre pour solution buvable | LABORATOIRES URGO HEALTHCARE | Active |
| 66947007 | FERVEX ADULTES SANS SUCRE, granulés pour solution buvable en sachet | Granulés pour solution buvable | UPSA | Active |
| 61541629 | HUMEXLIB ETAT GRIPPAL PARACETAMOL/VITAMINE C/PHENIRAMINE 500 mg/200 mg/25 mg, poudre pour… | Poudre pour solution buvable | LABORATOIRES URGO HEALTHCARE | Active |
| 69241765 | RHINOFEBRAL JOUR ET NUIT, poudre pour solution buvable en sachet édulcorée à l'aspartam | Poudre buvable buvable et poudre buvable buvable | KENVUE FRANCE | Active |
| 66418648 | FERVEX ENFANTS SANS SUCRE, granulés pour solution buvable en sachet | Granulés pour solution buvable | UPSA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM recensées figurent dans le tableau ci-dessus. Il s'agit exclusivement d'associations fixes (paracétamol, vitamine C, phéniramine) destinées à l'état grippal.

<!-- review:begin fr-lic-20261106-pheniramine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Au total, 9 AMM sont recensées et toutes sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pheniramine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : hypertension, insuffisance hépatique et maladies hépatiques, maladie rénale, épilepsie, insomnie, BPCO, bronchite, ulcère gastrique ou peptique, gastrite, pancréatite, maladies de la vésicule biliaire, thrombocytopénie, hyperglycémie, diabète et acidocétose diabétique, hypothyroïdie et myxœdème, maladie inflammatoire de l'intestin, troubles psychotiques et autres troubles mentaux, hypertrophie bénigne de la prostate, dermatite herpétiforme.
- **Interactions médicamenteuses** : aucune interaction retrouvée dans la base consultée.
- **Alerte issue de la littérature** : des cas de réaction d'hypersensibilité à la phéniramine et d'événement indésirable grave (perte de connaissance après administration intraveineuse) sont rapportés.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles, qui n'ont pas pu être récupérées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction est essentiellement redondante avec des indications existantes (urticaire, angioedème) et n'est étayée par aucun essai clinique ni publication d'efficacité (niveau L4 ; L5 pour les deux autres prédictions).

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice ANSM (analyse du PDF).
- Obtenir les données de mécanisme d'action (par exemple via DrugBank).
- Rechercher des essais contrôlés ou des revues systématiques de la phéniramine dans l'urticaire allergique.
- Évaluer si l'indication présente un intérêt réel au-delà des indications déjà connues.

<!-- review:begin fr-lic-20261106-pheniramine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Rechercher des essais contrôlés ou des revues systématiques de la phéniramine dans l'urticaire allergique. / Clarifier les raisons de l'annulation des AMM et vérifier la disponibilité de formes (notamment injectables ou orales en monothérapie) compatibles avec l'usage visé. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pheniramine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et toutes sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarifier les raisons de l'annulation des AMM et vérifier la disponibilité de formes (notamment injectables ou orales en monothérapie) compa » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

