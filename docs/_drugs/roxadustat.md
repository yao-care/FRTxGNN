---
layout: default
title: Roxadustat
parent: Prédiction du modèle uniquement (L5)
nav_order: 683
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "ROXADUSTAT"
predicted_indications: ["dry eye syndrome", "bone Paget disease", "dentinogenesis imperfecta", "squamous cell carcinoma"]
description: "Roxadustat : nouvelle indication prédite, Syndrome de l'œil sec (dry eye syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : 5 (valides : 5)"
---

# Roxadustat
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Roxadustat: Syndrome de l'œil sec (dry eye syndrome)
{: .text-alpha }

## Résumé en Une Phrase

Roxadustat est un inhibiteur de la prolyl-hydroxylase du facteur induit par l'hypoxie (HIF-PH), initialement utilisé pour traiter l'anémie réfractaire.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome de l'œil sec**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome de l'œil sec (dry eye syndrome) |
| Score de Prédiction TxGNN | 0.9951 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Roxadustat est (traduction non officielle) : « Inhibiteur de la prolyl hydroxylase du facteur induit par l'hypoxie ». Texte original en anglais : "Hypoxia-inducible factor prolyl hydroxylase inhibitor" ([ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations connues, roxadustat inhibe les prolyl-hydroxylases (EGLN1-3), ce qui stabilise HIF-1α et HIF-2α. Cette stabilisation stimule la production d'érythropoïétine, d'où son utilisation dans l'anémie liée à l'insuffisance rénale chronique. L'EMA l'a approuvé dans cette indication en août 2021.

Sur le plan théorique, l'activation de HIF pourrait influencer la réponse à l'hypoxie de la cornée, la réparation épithéliale et l'inflammation de la surface oculaire. Toutefois, ce lien reste spéculatif : aucune donnée clinique ou bibliographique ne le confirme, et le score élevé du modèle (0,9951) ne renseigne pas sur le sens de l'effet.

Par ailleurs, une activation systémique de HIF soulève des préoccupations théoriques (angiogenèse, thrombose) peu compatibles avec une affection bénigne de la surface oculaire. La similarité avec l'indication d'origine n'a pas pu être évaluée.

## Autres Indications Prédites (à titre d'information)

| Rang | Indication | Score TxGNN | Niveau de Preuve | Commentaire |
|------|------|------|------|------|
| 2 | Maladie osseuse de Paget | 0,9912 | L5 | Rôle de HIF dans le remodelage osseux, mais lien spéculatif et sens de l'effet incertain |
| 3 | Dentinogenèse imparfaite | 0,9906 | L5 | Aucun mécanisme clair ; le score provient du modèle TxGNN (apprentissage profond) et peut refléter des similitudes apprises par le modèle entre maladies apparentées, et non une preuve biologique |
| 4 | Carcinome épidermoïde | 0,9902 | L5 | L'activation de HIF est associée à la progression tumorale : risque potentiel plutôt que bénéfice |

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte des indications approuvées n'est pas disponible.

<!-- review:begin fr-lic-20261106-roxadustat-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 5 AMM du produit EVRENZO (Astellas Pharma Europe, Pays-Bas) sont toutes annulées. Le texte des indications approuvées n'est pas disponible. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-roxadustat-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69086973 | EVRENZO 70 mg, comprimé pelliculé | Comprimé pelliculé | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 66917067 | EVRENZO 20 mg, comprimé pelliculé | Comprimé pelliculé | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 65259762 | EVRENZO 50 mg, comprimé pelliculé | Comprimé pelliculé | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 67935673 | EVRENZO 150 mg, comprimé pelliculé | Comprimé pelliculé | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 63274908 | EVRENZO 100 mg, comprimé pelliculé | Comprimé pelliculé | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-roxadustat-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de EVRENZO 100 mg, comprimé pelliculé (code CIS 63274908), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Evrenzo est indiqué dans le traitement des patients adultes présentant une anémie symptomatique associée à une maladie rénale chronique (MRC).

Source : [EVRENZO 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/evrenzo-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 63274908 ; date d'AMM : 2021-08-18 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-roxadustat-1 -->

## Considérations de Sécurité

- **Interactions et pharmacologie** : une interaction pharmacologique est répertoriée avec la cible EGLN2 (egl-9 family hypoxia inducible factor 2), cohérente avec le mécanisme d'inhibition des HIF-prolyl-hydroxylases. Aucun niveau de gravité n'est précisé.
- **Préoccupations théoriques** : l'activation systémique de HIF pourrait favoriser l'angiogenèse et la thrombose, et être défavorable dans les contextes tumoraux (notamment le carcinome épidermoïde).

Veuillez consulter la notice pour les mises en garde et contre-indications détaillées, qui n'ont pas pu être obtenues pour ce rapport.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication. Les données de sécurité issues de la notice sont absentes ; le médicament est commercialisé en France, avec 5 AMM valides sur 5.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications), étape bloquante pour le criblage de sécurité
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank)
- Réaliser une revue de la littérature et des études précliniques sur le rôle de HIF dans l'œil sec
- Évaluer la compatibilité de voie d'administration (une voie topique oculaire serait plus adaptée qu'une voie systémique)
- Clarifier le statut réglementaire en France : le médicament est commercialisé, avec 5 AMM valides sur 5

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 5 AMM du produit EVRENZO (Astellas Pharma Europe, Pays-Bas) sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de EVRENZO 100 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [EVRENZO 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/evrenzo-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

