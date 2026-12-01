---
layout: default
title: Bacitracin
parent: Prédiction du modèle uniquement (L5)
nav_order: 88
evidence_level: L5
indication_count: 10
monitor_inn: "bacitracin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "infective urethral stricture", "post-infectious syndrome", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy"]
last_modified_at: 2026-11-24
description: "Bacitracin : nouvelle indication prédite, Kératoconjonctivite épithéliale ponctuée (punctate epithelial keratoconjunctivitis) (niveau de preuve L5). Indication d'origine : Non renseignée dans les don…"
---

# Bacitracin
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

## Bacitracine : antibiotique polypeptidique (inhibiteur de la synthèse de la paroi bactérienne) → kératoconjonctivite épithéliale ponctuée (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Résumé en Une Phrase

La bacitracine est un antibiotique polypeptidique qui agit sur la synthèse de la paroi des bactéries.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **kératoconjonctivite épithéliale ponctuée (punctate epithelial keratoconjunctivitis)**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Kératoconjonctivite épithéliale ponctuée (punctate epithelial keratoconjunctivitis) |
| Score de Prédiction TxGNN | 0,9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Bacitracin est (traduction non officielle) : « Inhibiteur du pyrophosphate de C55-isoprényle ». Texte original en anglais : "C55-isoprenyl pyrophosphate inhibitor" ([ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des connaissances générales, la bacitracine est un antibiotique polypeptidique qui inhibe la synthèse de la paroi cellulaire bactérienne (blocage de la déphosphorylation de l'undécaprényl pyrophosphate). Elle est surtout active contre les bactéries à Gram positif, comme les staphylocoques.

La kératoconjonctivite épithéliale ponctuée touche la surface de l'œil, comme d'autres atteintes oculaires de surface pour lesquelles les antibactériens topiques sont utilisés. Ce rapprochement reste indirect : cette affection est souvent d'origine virale ou non infectieuse, situation où un antibactérien apporterait peu de bénéfice.

Le score élevé du modèle (0,9999) est donc à interpréter avec prudence. Il ne s'appuie sur aucune étude publiée dans les données compilées, et le lien mécanistique est déduit de connaissances générales et non des données.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64835493 | TRUE TEST 36, patch pour test épicutané | Patch(s) | SMARTPRACTICE DENMARK (DANEMARK) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 84 interactions recensées. Parmi celles affichées, les interactions de niveau majeur concernent :
  - les aminosides (kanamycine, néomycine, streptomycine) ;
  - le déférasirox ;
  - des produits de contraste iodés (diatrizoate, iodipamide, iodixanol, iohexol).

  Plusieurs interactions de niveau modéré concernent notamment la mésalazine, le balsalazide, l'olsalazine, la sulfasalazine, la vancomycine, l'exénatide et l'acide picosulfurique.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Aucun essai clinique ni publication ne porte sur la kératoconjonctivite épithéliale ponctuée. La prédiction repose uniquement sur le modèle, donc le niveau de preuve est L5. Cette affection étant souvent virale ou non infectieuse, l'intérêt d'un antibactérien reste incertain.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action issues de DrugBank
- Mises en garde et contre-indications de la notice ANSM
- Études (essais ou publications) portant directement sur cette affection
- Vérification de la voie d'administration et de la formulation, la forme recensée dans la BDPM étant un patch pour test épicutané (TRUE TEST 36)

<!-- review:begin fr-lic-20261201s-bacitracin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « la seule AMM locale étant un patch pour test épicutané » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-bacitracin-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558) |
| 2026-12-01 | « la seule AMM locale » → forme recensée dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

