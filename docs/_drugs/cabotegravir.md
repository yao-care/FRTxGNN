---
layout: default
title: Cabotegravir
parent: Prédiction du modèle uniquement (L5)
nav_order: 128
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Cabotegravir : nouvelle indication prédite, Polyarthrite rhumatoïde (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "cabotegravir"
predicted_indications: ["rheumatoid arthritis", "sclerosing cholangitis", "bronchitis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "severe nonproliferative diabetic retinopathy"]
---

# Cabotegravir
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

## Cabotégravir : De l'infection par le VIH-1 à la polyarthrite rhumatoïde
{: .text-alpha }

## Résumé en Une Phrase

Le cabotégravir est un inhibiteur de l'intégrase du VIH-1, connu en France sous le nom de VOCABRIA (comprimé et suspension injectable à libération prolongée). Le modèle TxGNN prédit qu'il pourrait être efficace pour la **polyarthrite rhumatoïde**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette prédiction, qui reste purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Polyarthrite rhumatoïde |
| Score de Prédiction TxGNN | 0,9945 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cabotegravir (traduction non officielle) : « Le cabotégravir est un médicament antirétroviral anti-VIH-1. […] Le cabotégravir inhibe l'intégrase du VIH en se liant au site actif de l'intégrase et en bloquant l'étape de transfert de brin de l'intégration de l'acide désoxyribonucléique (ADN) rétroviral, qui est essentielle au cycle de réplication du VIH. La valeur moyenne de la concentration inhibitrice à 50 % (CI 50 ) du cabotégravir dans un essai de transfert de brin utilisant l'intégrase recombinante purifiée du VIH-1 était de 3,0 nM. » Texte original en anglais : "Cabotegravir is an HIV-1 antiretroviral drug. […] Cabotegravir inhibits HIV integrase by binding to the integrase active site and blocking the strand transfer step of retroviral deoxyribonucleic acid (DNA) integration that is essential for the HIV replication cycle. The mean 50% inhibitory concentration (IC 50 ) value of cabotegravir in a strand transfer assay using purified recombinant HIV-1 integrase was 3.0 nM." ([DailyMed: Vocabria (cabotegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66d450fb-cca4-476c-b0c7-c0730e3e4cf3), version du 2025-04-11 ; consulté le 2026-11-19). D'après les connaissances générales, le cabotégravir est un inhibiteur de transfert de brin de l'intégrase (INSTI) du VIH-1. L'intégrase est une enzyme virale sans équivalent humain connu qui soit pertinent pour l'inflammation articulaire auto-immune.

**Aucun lien mécanistique n'est établi** entre l'activité antivirale du cabotégravir et la polyarthrite rhumatoïde. Le score élevé (0,9945) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ; il n'est étayé par aucun essai ni aucune publication. La similarité avec l'indication originale reste à évaluer.

À titre indicatif, les autres prédictions du modèle (cholangite sclérosante, bronchite, syndrome de microphtalmie colobomateuse-dysplasie rhizomélique, rétinopathie diabétique non proliférante sévère) présentent également des scores supérieurs à 0,9903, sans aucune preuve clinique ni bibliographique et sans lien mécanistique plausible.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60543082 | VOCABRIA 30 mg, comprimé pelliculé | Comprimé pelliculé | VIIV HEALTHCARE (PAYS-BAS) | Active |
| 67129301 | VOCABRIA 600 mg, suspension injectable à libération prolongée | Suspension injectable à libération prolongée | VIIV HEALTHCARE (PAYS-BAS) | Active |
| 62595850 | APRETUDE 600 mg, suspension injectable à libération prolongée | Suspension injectable à libération prolongée | VIIV HEALTHCARE (PAYS-BAS) | Active |
| 67664503 | APRETUDE 30 mg, comprimé pelliculé | Comprimé pelliculé | VIIV HEALTHCARE (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cabotegravir-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VOCABRIA 30 mg, comprimé pelliculé (code CIS 60543082), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Vocabria injectable, en association avec la rilpivirine injectable, est indiqué dans le traitement de l’infection par le virus de l’immunodéficience humaine de type 1 (VIH-1) chez les adultes et les adolescents (âgés d’au moins 12 ans et pesant au moins 35 kg), virologiquement contrôlés (ARN du VIH-1 &lt; 50 copies/mL) sous traitement antirétroviral stable, sans preuve de résistance actuelle ou antérieure et sans antécédent d’échec virologique aux agents de la classe des inhibiteurs non- nucléosidiques de la transcriptase inverse (INNTI) et des inhibiteurs d’intégrase (INI) (voir rubriques 4.2, 4.4 et 5.1).

Source : [VOCABRIA 30 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/vocabria-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60543082 ; date d'AMM : 2020-12-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cabotegravir-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 7 interactions de niveau modéré ont été identifiées, toutes avec des antiacides ou des agents contenant des cations polyvalents :
  - carbonate de calcium
  - hydroxyde d'aluminium
  - carbonate de magnésium
  - hydroxyde de magnésium
  - oxyde de magnésium
  - bicarbonate de sodium
  - citrate de sodium

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique, aucune publication, et aucun lien mécanistique plausible entre un inhibiteur de l'intégrase du VIH-1 et la polyarthrite rhumatoïde.

<!-- review:begin fr-lic-20261106-cabotegravir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique, aucune publication, et aucun lien mécanistique plausible entre un inhibiteur de l'intégrase du VIH-1 et la polyarthrite rhumatoïde. Les deux AMM françaises sont par ailleurs annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cabotegravir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Obtenir les données détaillées sur le mécanisme d'action depuis DrugBank
- Rechercher des données précliniques ou mécanistiques reliant le cabotégravir à la voie inflammatoire de la polyarthrite rhumatoïde
- Clarifier l'indication originale et le statut réglementaire actuel du produit en France
- Évaluer la compatibilité des voies d'administration (formes orale et injectable à libération prolongée) avec l'indication visée

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les deux AMM françaises sont par ailleurs annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Vocabria (cabotegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66d450fb-cca4-476c-b0c7-c0730e3e4cf3) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VOCABRIA 30 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [VOCABRIA 30 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/vocabria-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

