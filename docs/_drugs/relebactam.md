---
layout: default
title: Relebactam
parent: Prédiction du modèle uniquement (L5)
nav_order: 658
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "relebactam"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia"]
description: "Relebactam : nouvelle indication prédite, Hyperamylasémie (hyperamylasemia) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Relebactam
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Relebactam: Hyperamylasémie (hyperamylasemia)
{: .text-alpha }

## Résumé en Une Phrase

Le relebactam est un inhibiteur de bêta-lactamases, utilisé uniquement en association avec l'imipénème/cilastatine, initialement indiqué dans les infections urinaires et la pyélonéphrite.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hyperamylasémie**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hyperamylasémie (hyperamylasemia) |
| Score de Prédiction TxGNN | 0.9922 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Relebactam est (traduction non officielle) : « Inhibiteur de la bêta-lactamase SHV-1 ; inhibiteur de la bêta-lactamase bactérienne TEM ; inhibiteur de bêta-lactamase ; inhibiteur de la bêta-lactamase KPC hydrolysant les carbapénèmes ». Texte original en anglais : "Beta-lactamase SHV-1 inhibitor; Bacterial beta-lactamase TEM inhibitor; Beta-lactamase inhibitor; Carbapenem-hydrolyzing beta-lactamase KPC inhibitor" ([ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le relebactam est un inhibiteur de bêta-lactamases de type diazabicyclooctane, sans activité antibactérienne propre. Il protège l'imipénème contre les bêta-lactamases de classes A et C, ce qui explique son utilité dans les infections urinaires compliquées et la pyélonéphrite.

**En réalité, cette prédiction n'est pas étayée mécanistiquement.** L'hyperamylasémie est une anomalie biologique, souvent liée à une atteinte pancréatique ou des glandes salivaires. Aucune voie plausible ne relie l'inhibition des bêta-lactamases bactériennes à son traitement.

Deux autres prédictions (syndrome d'hyperviscosité polyclonale, score identique de 0,9922, et analbuminémie congénitale, 0,9908) présentent le même profil.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65172663 | RECARBRIO 500 mg/500 mg/250 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | MERCK SHARP & DOHME (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées pour ce rapport.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible.

<!-- review:begin fr-lic-20261106-relebactam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible. De plus, la seule AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-relebactam-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (MOA) du relebactam
- Mises en garde et contre-indications issues de la notice de l'ANSM (données bloquantes pour le criblage de sécurité)
- Hypothèse biologique crédible reliant l'inhibition des bêta-lactamases à l'hyperamylasémie
- Études précliniques ou observationnelles, si l'hypothèse est confirmée
- Vérification de la compatibilité des voies d'administration et de la similarité avec l'indication d'origine (en attente)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la seule AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

