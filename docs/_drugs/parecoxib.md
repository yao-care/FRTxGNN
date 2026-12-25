---
layout: default
title: Parecoxib
parent: Preuves modérées (L3-L4)
nav_order: 579
evidence_level: L3
indication_count: 3
last_modified_at: 2026-12-25
description: "Parecoxib : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L3). Indication d'origine : Non renseignée (texte d'indication vide dans l'AMM)"
monitor_inn: "parecoxib"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "pulmonary hypertension"]
---

# Parecoxib
{: .fs-9 }

Niveau de preuve: **L3** | Indications prédites: **3** 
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

## Parécoxib : De l'indication originale non renseignée à la migraine
{: .text-alpha }

## Résumé en Une Phrase

Le parécoxib est un inhibiteur sélectif de la COX-2 (prodrogue du valdécoxib), qui figure dans la BDPM sous forme injectable (DYNASTAT 40 mg). Son indication d'origine n'est pas renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **migraine** (*migraine disorder*), avec **0 essai clinique** et **1 publication clinique** (une étude pilote comparative avec des triptans) soutenant actuellement cette direction.

<!-- review:begin fr-lic-20261201s-parecoxib-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « commercialisé sous forme injectable (DYNASTAT 40 mg). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-parecoxib-1 -->

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée (texte d'indication vide dans l'AMM) |
| Nouvelle Indication Prédite | Migraine (*migraine disorder*) |
| Score de Prédiction TxGNN | 0,9955 |
| Niveau de Preuve | L3 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Parecoxib est (traduction non officielle) : « Inhibiteur de la cyclo-oxygénase-2 ». Texte original en anglais : "Cyclooxygenase-2 inhibitor" ([ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le parécoxib est la prodrogue du valdécoxib, un inhibiteur sélectif de la COX-2 doté de propriétés anti-inflammatoires et analgésiques.

Dans la migraine, la synthèse de prostaglandine E2 (PGE2) dépendante de la COX-2 contribue à l'inflammation neurogène et à la sensibilisation trigéminale. L'inhibition de la COX-2 est donc plausible sur le plan mécanistique pour traiter les crises aiguës. Des travaux précliniques vont dans ce sens : l'IL-1β stimule la synthèse de PGE2 dépendante de la COX-2 et la libération de CGRP dans des cellules de ganglions trigéminaux de rat (PMID 21394197), et le parécoxib modifie l'extravasation de protéines plasmatiques et l'expression de c-fos chez le rat (PMID 16492237).

Les autres prédictions du modèle sont plus fragiles. La migraine avec aura du tronc cérébral n'est étayée par aucune donnée spécifique. La « susceptibilité à la migraine avec ou sans aura » est un phénotype de prédisposition génétique, et non une indication traitable : elle sert surtout d'indicateur du mécanisme général de la migraine. Pour l'hypertension pulmonaire, le lien mécanistique est faible et la direction de sécurité incertaine (voir ci-dessous).

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

---

## Preuves de la Littérature

Publication clinique pour la migraine :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [21996647](https://pubmed.ncbi.nlm.nih.gov/21996647/) | 2011 | Étude clinique pilote (comparaison avec des triptans ; schéma à confirmer) | Clinical Neuropharmacology | Compare l'effet de la perfusion intraveineuse de parécoxib 40 mg, du rizatriptan oral 10 mg (comprimé orodispersible) et du sumatriptan en injection sous-cutanée dans les crises aiguës de migraine |

Publications complémentaires (soutien mécanistique et indications voisines) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [16492237](https://pubmed.ncbi.nlm.nih.gov/16492237/) | 2006 | Préclinique (in vivo, rat) | Headache | Effets du parécoxib sur l'extravasation de protéines plasmatiques méningées et l'expression de c-fos dans le noyau trigéminal caudal, dans un modèle de activation trigémino-vasculaire |
| [21394197](https://pubmed.ncbi.nlm.nih.gov/21394197/) | 2011 | Préclinique (in vitro, cellules de ganglions trigéminaux de rat) | PLoS One | L'IL-1β stimule la synthèse de PGE2 dépendante de la COX-2 et la libération de CGRP |
| [19527795](https://pubmed.ncbi.nlm.nih.gov/19527795/) | 2009 | Préclinique (modèle animal, septicémie néonatale du porcelet) | Prostaglandins & Other Lipid Mediators | Le parécoxib ne supprime pas la synthèse de thromboxane ; étude sur l'hypertension pulmonaire associée au sepsis, sans test d'efficacité dans cette maladie |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66278897 | DYNASTAT 40 mg, poudre pour solution injectable | Poudre pour solution injectable | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-parecoxib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DYNASTAT 40 mg, poudre pour solution injectable (code CIS 66278897), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement à court terme des douleurs post-opératoires chez les adultes.
> La décision de prescrire un inhibiteur sélectif de la cyclo-oxygénase-2 (COX-2) doit être basée sur l’évaluation de l’ensemble des risques spécifiques à chaque patient (voir rubriques 4.3 et 4.4).

Source : [DYNASTAT 40 mg, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/dynastat-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 66278897 ; date d'AMM : 2002-03-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-parecoxib-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Le parécoxib étant un inhibiteur de la COX-2, un déséquilibre de la balance prostacycline/thromboxane peut entraîner des risques cardiovasculaires et vasculaires pulmonaires, ce qui rend la direction de sécurité incertaine pour l'hypertension pulmonaire. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La seule publication clinique (étude pilote, schéma non confirmé) et l'absence d'essai enregistré donnent un niveau de preuve L3. Le profil de sécurité est inconnu faute de notice. À ce stade, il s'agit d'une question de recherche plutôt que d'une candidature prête à avancer.

<!-- review:begin fr-lic-20261106-parecoxib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le profil de sécurité est inconnu faute de notice, et l'AMM annulée avec une forme uniquement injectable limite la faisabilité pratique. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-parecoxib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications) : lacune bloquante pour le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Confirmer le schéma, la phase et les résultats de l'étude PMID 21996647 (taille d'échantillon, critères de jugement, comparateurs)
- Clarifier l'indication d'origine du parécoxib
- Évaluer la compatibilité de la voie d'administration (injectable uniquement) avec la prise en charge des crises de migraine
- Rechercher des essais contrôlés randomisés supplémentaires et évaluer le risque cardiovasculaire de la COX-2

<!-- review:begin fr-lic-20261106-parecoxib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier l'indication d'origine du parécoxib et la raison de l'annulation de l'AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-parecoxib-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'AMM annulée avec une forme uniquement injectable limite la faisabilité pratique » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et la raison de l'annulation de l'AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690) |
| 2026-12-01 | « commercialisé (DYNASTAT) » → figure dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DYNASTAT 40 mg, poudre pour solution injectable est citée | Section sourcée ajoutée | [DYNASTAT 40 mg, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/dynastat-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

