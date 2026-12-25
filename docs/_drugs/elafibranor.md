---
layout: default
title: Elafibranor
parent: Prédiction du modèle uniquement (L5)
nav_order: 273
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Elafibranor : nouvelle indication prédite, Aménorrhée (niveau de preuve L5). Indication d'origine : Non renseignée dans l'AMM française (selon la littérature pharmacolog…"
monitor_inn: "elafibranor"
predicted_indications: ["amenorrhea (disease)"]
---

# Elafibranor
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

## Elafibranor : De l'indication d'origine non renseignée à l'aménorrhée
{: .text-alpha }

## Résumé en Une Phrase

Elafibranor (IQIRVO 80 mg, comprimé pelliculé) est un agoniste double des récepteurs PPARα et PPARδ. Il a été développé à l'origine pour la stéatohépatite non alcoolique (NASH), puis repositionné dans la cholangite biliaire primitive (CBP). Le texte d'indication de l'AMM française n'est pas renseigné dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**aménorrhée**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans l'AMM française (selon la littérature pharmacologique : CBP, après abandon de la NASH) |
| Nouvelle Indication Prédite | Aménorrhée |
| Score de Prédiction TxGNN | 0,9986 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Elafibranor (traduction non officielle) : « L'élafibranor et son principal métabolite actif GFT1007 sont des agonistes des récepteurs activés par les proliférateurs de peroxysomes (PPAR), qui activent tous deux PPAR-alpha, PPAR-gamma et PPAR-delta in vitro. Cependant, le mécanisme par lequel l'élafibranor exerce ses effets thérapeutiques chez les patients atteints de CBP n'est pas bien compris. » Texte original en anglais : "Elafibranor and its main active metabolite GFT1007 are peroxisome proliferator-activated receptor (PPAR) agonists, both of which activate PPAR-alpha, PPAR-gamma, and PPAR-delta in vitro. However, the mechanism by which elafibranor exerts its therapeutic effects in patients with PBC is not well understood." ([DailyMed: Iqirvo (elafibranor) prescribing information, Ipsen Biopharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d78aa14f-6ec1-4b1d-a4ae-e48658137a25), version du 2026-08-11 ; consulté le 2026-11-19). D'après les informations pharmacologiques connues, elafibranor est un agoniste de PPARα et PPARδ (PPARβ/δ). Il est converti dans le foie en son métabolite actif principal, GFT-1007. Dans les études précliniques, il a réduit l'accumulation de graisse hépatique, l'inflammation et la fibrose.

Le lien avec l'aménorrhée reste spéculatif. Une hypothèse possible passerait par la modulation métabolique et inflammatoire des voies endocriniennes, par exemple dans l'aménorrhée liée au syndrome des ovaires polykystiques (SOPK) ou l'aménorrhée hypothalamique fonctionnelle. Aucun mécanisme spécifique à l'aménorrhée n'est établi, et aucune similarité démontrée avec l'indication d'origine n'a pu être évaluée. Le seul appui est le score élevé du modèle, qui est une prédiction computationnelle sans corroboration clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65387954 | IQIRVO 80 mg, comprimé pelliculé | Comprimé pelliculé | IPSEN PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-elafibranor-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de IQIRVO 80 mg, comprimé pelliculé (code CIS 65387954), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Iqirvo est indiqué dans le traitement de la cholangite biliaire primitive (CBP) en association avec l'acide ursodésoxycholique (AUDC) chez les adultes présentant une réponse inadéquate à l'AUDC, ou en monothérapie chez les patients qui ne tolèrent pas l'AUDC.

Source : [IQIRVO 80 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/iqirvo-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65387954 ; date d'AMM : 2024-09-19 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-elafibranor-1 -->

## Considérations de Sécurité

Les données de la notice (mises en garde et contre-indications) ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité.

- **Interactions Médicamenteuses** : la requête est terminée, mais elle ne ressort que des interactions pharmacologiques avec les cibles (PPARα et PPARβ/δ). Aucune interaction médicamenteuse cliniquement classée n'est documentée.
- Aucune contre-indication issue du graphe de connaissances n'a été identifiée.

Remarque : les données de sécurité de l'ANSM manquent et constituent une lacune bloquante pour le criblage de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score TxGNN (niveau L5), sans essai clinique, sans publication et sans mécanisme spécifique établi. Les données de sécurité de la notice sont absentes.

<!-- review:begin fr-lic-20261106-elafibranor-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée et les données de sécurité de la notice sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-elafibranor-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde, contre-indications), lacune bloquante
- Obtenir les données détaillées sur le mécanisme d'action (MOA) via DrugBank
- Rechercher des études précliniques ou observationnelles reliant la modulation PPARα/δ à l'aménorrhée
- Clarifier le statut réglementaire en France et l'indication d'origine
- Évaluer la compatibilité de la voie d'administration et la similarité avec l'indication d'origine

<!-- review:begin fr-lic-20261106-elafibranor-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire en France (AMM annulée) et l'indication d'origine » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-elafibranor-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Iqirvo (elafibranor) prescribing information, Ipsen Biopharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d78aa14f-6ec1-4b1d-a4ae-e48658137a25) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de IQIRVO 80 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [IQIRVO 80 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/iqirvo-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

