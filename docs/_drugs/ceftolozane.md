---
layout: default
title: Ceftolozane
parent: Prédiction du modèle uniquement (L5)
nav_order: 149
evidence_level: L5
indication_count: 10
monitor_inn: "ceftolozane"
predicted_indications: ["Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "urogenital tuberculosis", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease"]
last_modified_at: 2026-11-24
description: "Ceftolozane : nouvelle indication prédite, Urétrite à Ureaplasma (Ureaplasma urethritis) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Ceftolozane
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **10** 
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

## Ceftolozane : bêta-lactamine de la famille des céphalosporines (inhibition de la synthèse de la paroi bactérienne) → Urétrite à Ureaplasma (Ureaplasma urethritis)
{: .text-alpha }

## Résumé en Une Phrase

Ceftolozane est une céphalosporine injectable à usage hospitalier, qui agit sur la paroi des bactéries.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**urétrite à Ureaplasma (Ureaplasma urethritis)**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Urétrite à Ureaplasma (Ureaplasma urethritis) |
| Score de Prédiction TxGNN | 0,9989 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Ceftolozane est (traduction non officielle) : « Inhibiteur des protéines bactériennes de liaison aux pénicillines ». Texte original en anglais : "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250), CC BY-SA 3.0 ; consulté le 2026-12-01). D'après les connaissances générales, le ceftolozane est une céphalosporine : elle bloque les protéines de liaison aux pénicillines (PLP) et empêche ainsi la construction de la paroi bactérienne. Son activité est optimisée contre *Pseudomonas aeruginosa* et les entérobactéries.

Sur le plan biologique, cette prédiction est peu plausible. Les *Ureaplasma* n'ont pas de paroi cellulaire, ce qui rend les bêta-lactamines naturellement inefficaces. Le score élevé s'explique très probablement par la proximité, dans le modèle, entre les infections urinaires et les infections de l'urètre, plutôt que par une logique pharmacologique.

Cette prédiction ne doit donc pas être considérée comme une piste thérapeutique crédible en l'état.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le ceftolozane figure dans les données locales (ZERBAXA) ; le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261201s-ceftolozane-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Une AMM figure dans les données locales : elle est valide et le ceftolozane est commercialisé en France. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-ceftolozane-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65166404 | ZERBAXA 1 g/0,5 g, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | MERCK SHARP & DOHME (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

**Interactions Médicamenteuses** : 11 interactions de niveau modéré ont été relevées :
- Aminosides : kanamycine, néomycine, streptomycine, amikacine (y compris sa forme liposomale), gentamicine
- Anticoagulants : warfarine, dicoumarol
- Autres : chloramphénicol, éthinylestradiol, acide mycophénolique

Les mises en garde et contre-indications détaillées ne sont pas disponibles dans les données compilées pour ce rapport. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle, sans aucune étude clinique ni publication. Elle est en outre contredite par la biologie : les *Ureaplasma* n'ont pas de paroi, donc les bêta-lactamines sont inefficaces.

**Pour avancer, les éléments suivants seraient nécessaires :**
- Des données in vitro de sensibilité d'*Ureaplasma* au ceftolozane (très improbables au vu du mécanisme)
- Les mises en garde et contre-indications issues de la notice officielle
- Les données détaillées sur le mécanisme d'action
- À défaut, privilégier les traitements établis de ces urétrites

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-01 | « une AMM valide, commercialisé » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

