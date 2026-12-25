---
layout: default
title: Volanesorsen
parent: Prédiction du modèle uniquement (L5)
nav_order: 819
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Volanesorsen : nouvelle indication prédite, Anémie mégaloblastique (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM"
monitor_inn: "volanesorsen"
predicted_indications: ["megaloblastic anemia (disease)", "sclerosing cholangitis", "sickle cell disease and related diseases", "sickle cell-hemoglobin E disease syndrome", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "sickle cell-hemoglobin c disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "meningococcal infection", "paroxysmal nocturnal hemoglobinuria"]
drugbank_id: DB15067
---

# Volanesorsen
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

## Volanesorsen : De l'indication d'origine non documentée à l'anémie mégaloblastique (prédiction non étayée)
{: .text-alpha }

## Résumé en Une Phrase

Volanesorsen (WAYLIVRA 285 mg, solution injectable en seringue préremplie) est un oligonucléotide antisens ciblant l'ARNm de l'APOC3 pour réduire les triglycérides ; le texte d'indication de son AMM française n'est pas renseigné dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**anémie mégaloblastique**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM |
| Nouvelle Indication Prédite | Anémie mégaloblastique |
| Score de Prédiction TxGNN | 1,0000 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Volanesorsen est (traduction non officielle) : « Inhibiteur antisens de la région 3'UTR de l'ARNm de l'apolipoprotéine C-III ». Texte original en anglais : "Apolipoprotein C-III mRNA 3'UTR antisense inhibitor" ([ChEMBL CHEMBL3544989 (volanesorsen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3544989), CC BY-SA 3.0 ; consulté le 2026-12-01). D'après les informations connues, volanesorsen est un oligonucléotide antisens dirigé contre l'ARNm de l'APOC3, dont l'effet attendu est la baisse des triglycérides. Son indication d'origine n'a pas pu être extraite de l'AMM française.

Aucun lien mécanistique plausible n'a été identifié avec l'anémie mégaloblastique, qui est un trouble lié à une carence en vitamine B12 ou en folates. Le score élevé de TxGNN (1,0000) est une prédiction du modèle seule : elle n'est étayée ni par des essais ni par de la littérature.

Les autres prédictions du classement (cholangite sclérosante, syndromes drépanocytaires, infection à méningocoque, hémoglobinurie paroxystique nocturne) souffrent des mêmes limites : absence de justification mécanistique et de preuves. Les syndromes drépanocytaires partagent des scores identiques (0.9999), ce qui suggère un signal commun issu du modèle TxGNN (deep learning), pouvant refléter des similarités apprises par le modèle entre maladies apparentées, et non des preuves biologiques indépendantes.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65766872 | WAYLIVRA 285 mg, solution injectable en seringue préremplie | Solution injectable | AKCEA THERAPEUTICS IRELAND (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Titulaire : AKCEA THERAPEUTICS IRELAND (Irlande).

---

<!-- review:begin fr-lsmpc-20261225-volanesorsen-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de WAYLIVRA 285 mg, solution injectable en seringue préremplie (code CIS 65766872), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Waylivra est indiqué en complément d’un régime diététique chez les patients adultes atteints d’un syndrome d’hyperchylomicronémie familiale (SHCF) génétiquement confirmé et à risque élevé de pancréatite, chez qui la réponse aux mesures diététiques et à un traitement de réduction des triglycérides a étéinsufisante .

Source : [WAYLIVRA 285 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/waylivra-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65766872 ; date d'AMM : 2019-05-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-volanesorsen-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : thrombopénie.

Veuillez consulter la notice pour les autres informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication ni justification mécanistique. Les données de sécurité de la notice sont manquantes.

<!-- review:begin fr-lic-20261106-volanesorsen-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est de plus annulée, et les données de sécurité de la notice sont manquantes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-volanesorsen-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), ce qui est bloquant pour tout examen de sécurité
- Obtenir les données sur le mécanisme d'action (via DrugBank) pour analyser un éventuel lien mécanistique
- Identifier l'indication d'origine de l'AMM
- Rechercher des études précliniques ou observationnelles en faveur d'un lien avec l'anémie mégaloblastique, ou réorienter l'évaluation vers des indications plus plausibles
- Évaluer la compatibilité des voies d'administration, la thrombopénie étant déjà signalée comme contre-indication dans le graphe de connaissances

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est de plus annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 65766872 (WAYLIVRA 285 mg) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL3544989 (volanesorsen sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3544989) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de WAYLIVRA 285 mg, solution injectable en seringue préremplie est citée | Section sourcée ajoutée | [WAYLIVRA 285 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/waylivra-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

