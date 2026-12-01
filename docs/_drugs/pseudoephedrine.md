---
layout: default
title: Pseudoephedrine
parent: Prédiction du modèle uniquement (L5)
nav_order: 640
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
description: "Pseudoephedrine : nouvelle indication prédite, Maladie de la cavité nasale (nasal cavity disease) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Pseudoephedrine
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

## Pseudoephedrine: Maladie de la cavité nasale (nasal cavity disease)
{: .text-alpha }

## Résumé en Une Phrase

La pseudoéphédrine est un décongestionnant sympathomimétique, initialement utilisé pour la rhinite allergique, la rhinite vasomotrice, la pharyngite et le rhume.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour les **maladies de la cavité nasale**, mais aucun essai clinique n'est enregistré et seules **7 publications** (revue, étude de pharmacologie clinique et modèles animaux) sont associées, ce qui indique une extension des indications existantes plutôt qu'un véritable repositionnement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Maladie de la cavité nasale (nasal cavity disease) |
| Score de Prédiction TxGNN | 0.9975 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Pseudoephedrine est (traduction non officielle) : « Agent libérateur via le transporteur de la noradrénaline ». Texte original en anglais : "Norepinephrine transporter releasing agent" ([ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483), CC BY-SA 3.0 ; consulté le 2026-12-01). Sur la base des informations connues, la pseudoéphédrine est un sympathomimétique indirect à activité alpha-adrénergique. Elle provoque une vasoconstriction des vaisseaux de la muqueuse nasale et réduit ainsi la congestion nasale.

Les indications d'origine (rhinite allergique, rhinite vasomotrice, rhinite, rhume, nasopharyngite) concernent déjà la sphère nasale. La « maladie de la cavité nasale » est une catégorie très proche, voire englobante. Le score élevé du modèle reflète donc probablement une proximité avec les indications existantes, et non une découverte thérapeutique nouvelle.

Les publications disponibles vont dans ce sens : une étude comparant l'effet décongestionnant oral et topique de la d-pseudoéphédrine par rhinométrie acoustique, une revue sur les rhinites non allergiques et plusieurs modèles animaux de congestion nasale. Ces éléments restent indirects ou précliniques.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Revue | Allergy Asthma Proc | Rhinite non allergique : causes inflammatoires et non inflammatoires, symptômes communs (congestion, rhinorrhée, éternuements) |
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | Pharmacologie clinique | Am J Rhinol | Comparaison de l'effet décongestionnant de la phénylpropanolamine et de la d-pseudoéphédrine (rhinométrie acoustique) |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Modèle animal (chat) | Am J Rhinol Allergy | Effet décongestionnant de la loratadine et du montélukast ; d-pseudoéphédrine étudiée avec ou sans desloratadine |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Modèle animal (chien) | Am J Rhinol | Modèle de congestion nasale allergique chez le chien sensibilisé à l'ambroisie |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Modèle animal (chien) | J Pharmacol Toxicol Methods | Caractérisation pharmacologique d'un modèle chronique non invasif de congestion nasale |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Modèle animal (chien) | Am J Rhinol | Rhinométrie acoustique chez le chien comme modèle de congestion nasale |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | Modèle animal (préclinique) | J Pharmacol Exp Ther | Agonistes α2c-adrénergiques sélectifs dans des modèles animaux de congestion nasale |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69445376 | RHINADVIL RHUME IBUPROFENE/PSEUDOEPHEDRINE, comprimé enrobé | Comprimé enrobé | HALEON FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : hypertension, insuffisance cardiaque congestive, maladie coronarienne, accident vasculaire cérébral et troubles cérébrovasculaires, épilepsie, diabète et acidocétose diabétique, hypothyroïdie, hyperplasie bénigne de la prostate, insuffisance hépatique, maladie rénale, ulcère gastroduodénal, BPCO, maladie inflammatoire de l'intestin, pancréatite, troubles de la coagulation, abus de substances, entre autres.
- **Interactions médicamenteuses** : 150 interactions recensées. Parmi les exemples, on trouve principalement des interactions de niveau modéré avec des antidiabétiques (acarbose, glimépiride, glipizide, glibenclamide, insulines, inhibiteurs du SGLT2 tels que dapagliflozine, empagliflozine, canagliflozine, ainsi que des agonistes du GLP-1 comme l'exénatide et le dulaglutide) et avec la diéthylpropione. L'interaction avec l'acide ascorbique est de niveau mineur.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la maladie de la cavité nasale correspond à une extension des indications déjà connues de la pseudoéphédrine. Elle n'est appuyée que par des données indirectes ou précliniques (L4), sans essai clinique.

<!-- review:begin fr-lic-20261106-pseudoephedrine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Elle n'est appuyée que par des données indirectes ou précliniques (L4), sans essai clinique. / L'unique AMM française est annulée, et le profil de sécurité (nombreuses contre-indications cardiovasculaires) impose la prudence. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pseudoephedrine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice officielle de l'ANSM (mises en garde et contre-indications), actuellement manquante et bloquante pour l'évaluation de sécurité
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Définir précisément ce que recouvre « maladie de la cavité nasale » par rapport aux indications déjà couvertes
- Rechercher ou mener des essais cliniques contrôlés sur des pathologies nasales précises
- Évaluer le risque cardiovasculaire dans les populations concernées

---

### Note sur les autres prédictions

- **Urticaire allergique** (score 0,9914, niveau L5, Hold) : aucun lien mécanistique n'est soutenu. La pseudoéphédrine n'est pas un antihistaminique H1, et les publications retrouvées portent sur des antihistaminiques, pas sur la pseudoéphédrine.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « L'unique AMM française est annulée, et le profil de sécurité (nombreuses contre-indications cardiovasculaires) impose la prudence » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 69445376 (RHINADVIL RHUME IBUPROFENE/PSEUDOEPHEDRINE) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

