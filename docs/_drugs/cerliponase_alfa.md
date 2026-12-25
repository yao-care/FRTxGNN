---
layout: default
title: Cerliponase Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 155
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Cerliponase Alfa : nouvelle indication prédite, Syndrome de Scheie (niveau de preuve L5). Indication d'origine : Lipofuscinose neuronale céroïde (dont la forme infantile)"
monitor_inn: "CERLIPONASE ALFA"
predicted_indications: ["Scheie syndrome", "Hurler syndrome", "lysosomal storage disease with skeletal involvement", "cholesteryl ester storage disease", "Gaucher disease", "familial encephalopathy with neuroserpin inclusion bodies", "Wolman disease with hypolipoproteinemia and acanthocytosis", "proximal myopathy with extrapyramidal signs", "autosomal ichthyosis syndrome with fatal disease course"]
---

# Cerliponase Alfa
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Cerliponase alfa : De la lipofuscinose neuronale céroïde au syndrome de Scheie
{: .text-alpha }

## Résumé en une phrase

Cerliponase alfa est une enzyme recombinante (tripeptidyl peptidase 1, TPP1) administrée par voie intracérébroventriculaire, initialement utilisée pour la lipofuscinose neuronale céroïde, notamment sa forme infantile.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome de Scheie**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction.
Cette prédiction repose uniquement sur le modèle, et son lien biologique est jugé faible.

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Lipofuscinose neuronale céroïde (dont la forme infantile) |
| Nouvelle indication prédite | Syndrome de Scheie |
| Score de prédiction TxGNN | 0,9998 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision recommandée | Hold |

## Pourquoi cette prédiction est-elle raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cerliponase Alfa (traduction non officielle) : « La maladie CLN2 est une maladie neurodégénérative causée par un déficit en enzyme lysosomale tripeptidyl peptidase-1 (TPP1), qui catabolise les polypeptides dans le SNC. Aucune spécificité de substrat n'est connue pour la TPP1. […] La cerliponase alfa (rhTTP1), une proenzyme, est captée par les cellules cibles du SNC et transloquée vers les lysosomes par l'intermédiaire du récepteur du mannose-6-phosphate cation-indépendant (CI-MPR, également appelé récepteur M6P/IGF2). » Texte original en anglais : "CLN2 disease is a neurodegenerative disease caused by deficiency of the lysosomal enzyme tripeptidyl peptidase-1 (TPP1), which catabolizes polypeptides in the CNS. TPP1 has no known substrate specificity. […] Cerliponase alfa (rhTTP1), a proenzyme, is taken up by target cells in the CNS and is translocated to the lysosomes through the Cation Independent Mannose-6-Phosphate Receptor (CI-MPR, also known as M6P/IGF2 receptor)." ([DailyMed: Brineura (cerliponase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=485ab3c5-0359-4878-872f-2fe1e7df4047), version du 2024-08-05 ; consulté le 2026-11-19). Sur la base des informations connues, cerliponase alfa est une enzymothérapie substitutive qui remplace la TPP1, enzyme lysosomale déficiente dans la forme CLN2 de la lipofuscinose neuronale céroïde.

Le syndrome de Scheie (forme atténuée de la mucopolysaccharidose de type I) est lui aussi une maladie de surcharge lysosomale, mais il est dû à un déficit en alpha-L-iduronidase, une enzyme différente, avec accumulation de glycosaminoglycanes. La TPP1 n'agit pas sur ce substrat, et aucun recoupement mécanistique direct n'est établi.

Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités que le modèle a apprises entre maladies lysosomales apparentées, et non une preuve biologique spécifique. Il existe déjà un traitement substitutif adapté pour la MPS I (laronidase).

Les autres prédictions du modèle (syndrome de Hurler, maladie de Gaucher, maladie de surcharge en esters de cholestérol, maladie de Wolman, etc.) appellent les mêmes réserves : absence de lien mécanistique démontré et absence d'essais cliniques. Pour la maladie de Gaucher, une seule publication de cartographie de l'histoire naturelle a été retrouvée ; elle n'évalue pas cerliponase alfa.

## Preuves d'essais cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la littérature

Aucune littérature associée au syndrome de Scheie n'est disponible actuellement.

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65808346 | BRINEURA 150 mg, solution pour perfusion | Solution et solution pour perfusion | BIOMARIN INTERNATIONAL LIMITED (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cerliponase_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de BRINEURA 150 mg, solution pour perfusion (code CIS 65808346), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Brineura est indiqué pour le traitement de la céroïde lipofuscinose neuronale de type 2 (CLN2), également appelée déficit en tripeptidyl peptidase-1 (TPP1).

Source : [BRINEURA 150 mg, solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/brineura-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65808346 ; date d'AMM : 2017-05-30 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cerliponase_alfa-1 -->

## Considérations de sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et sans lien mécanistique plausible entre la TPP1 et le déficit en alpha-L-iduronidase.
- Les données de sécurité de la notice ne sont pas disponibles.

<!-- review:begin fr-lic-20261106-cerliponase_alfa-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le seul produit autorisé en France (Brineura) a une AMM annulée, et les données de sécurité de la notice ne sont pas disponibles. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cerliponase_alfa-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications) afin de permettre une évaluation de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Démontrer, par des études précliniques, un effet de la TPP1 sur la pathologie de la MPS I
- Évaluer la compatibilité de la voie d'administration intracérébroventriculaire avec la maladie visée
- Comparer avec les traitements déjà disponibles, comme la laronidase

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « e seul produit autorisé en France (Brineura) a une AMM annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Brineura (cerliponase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=485ab3c5-0359-4878-872f-2fe1e7df4047) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de BRINEURA 150 mg, solution pour perfusion est citée | Section sourcée ajoutée | [BRINEURA 150 mg, solution pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/brineura-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

