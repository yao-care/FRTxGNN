---
layout: default
title: Natalizumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 527
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "NATALIZUMAB"
predicted_indications: ["bronchitis", "parapsoriasis", "psoriasis", "severe nonproliferative diabetic retinopathy", "acute lichenoid pityriasis"]
description: "Natalizumab : nouvelle indication prédite, Bronchite (bronchitis) (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Natalizumab
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **5** 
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

## Natalizumab: Bronchite (bronchitis)
{: .text-alpha }

## Résumé en Une Phrase

Natalizumab est un anticorps monoclonal bloquant l'intégrine alpha-4, initialement utilisé pour le traitement de la maladie de Crohn, des maladies inflammatoires chroniques de l'intestin et de la sclérose en plaques.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **bronchite**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Bronchite (bronchitis) |
| Score de Prédiction TxGNN | 0.9946 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Natalizumab (traduction non officielle) : « Le natalizumab se lie à la sous-unité α4 des intégrines α4β1 et α4β7 exprimées à la surface de tous les leucocytes, à l'exception des neutrophiles, et inhibe l'adhésion des leucocytes médiée par α4 à leur(s) contre-récepteur(s). Les récepteurs de la famille α4 des intégrines comprennent la molécule d'adhésion cellulaire vasculaire 1 (VCAM-1), exprimée sur l'endothélium vasculaire activé, et la molécule d'adhésion cellulaire de l'adressine mucosale 1 (MAdCAM-1), présente sur les cellules endothéliales vasculaires du tractus gastro-intestinal. » Texte original en anglais : "Natalizumab binds to the α4-subunit of α4β1 and α4β7 integrins expressed on the surface of all leukocytes except neutrophils, and inhibits the α4-mediated adhesion of leukocytes to their counter-receptor(s). The receptors for the α4 family of integrins include vascular cell adhesion molecule-1 (VCAM-1), which is expressed on activated vascular endothelium, and mucosal addressin cell adhesion molecule-1 (MAdCAM-1) present on vascular endothelial cells of the gastrointestinal tract." ([DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962), version du 2026-10-09 ; consulté le 2026-11-19). D'après les connaissances générales, natalizumab bloque l'intégrine alpha-4 et réduit la migration des leucocytes vers les tissus enflammés. Cet effet est à l'origine de son efficacité dans la maladie de Crohn et la sclérose en plaques.

En théorie, ce blocage pourrait atténuer le recrutement de cellules inflammatoires dans les voies respiratoires. Toutefois, cette hypothèse reste purement spéculative : natalizumab est aussi immunosuppresseur et pourrait augmenter le risque d'infections respiratoires. Un bénéfice dans la bronchite est donc peu plausible sans données supplémentaires. Le score TxGNN est très élevé, mais il s'agit uniquement d'une prédiction computationnelle.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte de l'indication approuvée n'est pas renseigné.

<!-- review:begin fr-lic-20261106-natalizumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les trois AMM recensées sont toutes annulées ; le texte de l'indication approuvée n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-natalizumab-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60779570 | TYRUKO 300 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | SANDOZ (AUTRICHE) | Active |
| 61863110 | TYSABRI 150 mg, solution injectable en seringue préremplie | Solution injectable | BIOGEN NETHERLANDS (PAYS-BAS) | Active |
| 68722564 | TYSABRI 300 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | BIOGEN NETHERLANDS (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-natalizumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TYRUKO 300 mg, solution à diluer pour perfusion (code CIS 60779570), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Tyruko est indiqué en monothérapie comme traitement de fond chez les adultes présentant des formes très actives de sclérose en plaques rémittente-récurrente (SEP-RR) pour les groupes de patients suivants :
> • Patients présentant une forme très active de la maladie malgré un traitement complet et bien conduit par au moins un traitement de fond (pour les exceptions et les informations sur les périodes de relais de traitement, voir rubriques 4.4 et 5.1).

Source : [TYRUKO 300 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tyruko-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60779570 ; date d'AMM : 2023-09-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-natalizumab-1 -->

## Considérations de Sécurité

- **Contre-indication issue du graphe de connaissances** (et non du texte de la notice) : leucoencéphalopathie multifocale progressive (LEMP).
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - **Majeures** : corticoïdes (hydrocortisone, prednisone, prednisolone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), mercaptopurine, lévamisole, triméthrexate, ibritumomab tiuxétan, tositumomab, iobenguane (I-131).
  - **Modérée** : naltrexone.
  - **Mineures** : sels de zinc (sulfate, acétate, gluconate, chlorure).
- Les signalements de la littérature associent également natalizumab à un risque de LEMP et à des cas de psoriasis induit ou aggravé.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la bronchite repose uniquement sur le modèle (L5), sans essai ni publication. Le risque d'infection respiratoire et de LEMP rend un bénéfice peu plausible. Par ailleurs, le médicament est commercialisé en France (3 AMM valides sur 3).

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications officielles de la notice (ANSM), actuellement manquantes et bloquantes pour l'évaluation de sécurité
- Les données détaillées sur le mécanisme d'action
- Des données précliniques ou cliniques sur natalizumab dans la bronchite
- Une clarification du statut réglementaire en France

<!-- review:begin fr-lic-20261106-natalizumab-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une clarification du statut réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-natalizumab-2 -->

---

### Annexe : autres indications prédites (non retenues)

| Rang | Maladie | Score TxGNN | Niveau | Décision | Commentaire |
|---|---|---|---|---|---|
| 2 | Parapsoriasis | 0,9937 | L4 | Hold | Un seul cas clinique rapportant des effets indésirables dermatologiques (avec fingolimod) ; signal de sécurité, pas de bénéfice |
| 3 | Psoriasis | 0,9919 | L4 | Hold | Données contradictoires : une série de 18 patients rapporte une amélioration, mais plusieurs cas décrivent un psoriasis induit ou aggravé ; aucun essai |
| 4 | Rétinopathie diabétique non proliférante sévère | 0,9918 | L5 | Hold | Aucune donnée ; risque de LEMP en usage systémique |
| 5 | Pityriasis lichénoïde aigu | 0,9904 | L4 | Hold | Même cas clinique que ci-dessus, confondu par l'exposition au fingolimod ; aucun soutien |

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es trois AMM recensées sont toutes annulées ; l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TYRUKO 300 mg, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [TYRUKO 300 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tyruko-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

