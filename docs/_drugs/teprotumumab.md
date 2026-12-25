---
layout: default
title: Teprotumumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 741
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "teprotumumab"
predicted_indications: ["monosomy X", "esophageal varices with bleeding", "esophageal varices without bleeding", "mixed gonadal dysgenesis", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Turner syndrome due to structural X chromosome anomalies", "mosaic monosomy X", "sex chromosome disorder of sex development", "varicose disease", "X chromosome number anomaly"]
description: "Teprotumumab : nouvelle indication prédite, Monosomie X (monosomy X) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Teprotumumab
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

## Teprotumumab: Monosomie X (monosomy X)
{: .text-alpha }

## Résumé en Une Phrase

Le téprotumumab est un anticorps monoclonal initialement utilisé pour traiter l'exophtalmie endocrinienne (ophtalmopathie associée à la thyroïde).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **monosomie X (syndrome de Turner)**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Monosomie X (monosomy X) |
| Score de Prédiction TxGNN | 0.9979 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Teprotumumab (traduction non officielle) : « Le mécanisme d’action du téprotumumab-trbw chez les patients atteints d’orbitopathie dysthyroïdienne n’a pas été entièrement caractérisé. Le téprotumumab-trbw se lie à l’IGF-1R et bloque son activation et sa signalisation. » Texte original en anglais : "Teprotumumab-trbw's mechanism of action in patients with Thyroid Eye Disease has not been fully characterized. Teprotumumab-trbw binds to IGF-1R and blocks its activation and signaling." ([DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce), version du 2026-09-28 ; consulté le 2026-11-19). Sur la base des informations connues, le téprotumumab est un anticorps monoclonal inhibiteur du récepteur du facteur de croissance analogue à l'insuline de type 1 (IGF-1R). Son efficacité dans l'exophtalmie endocrinienne repose sur ce blocage.

Le lien avec la monosomie X (syndrome de Turner) provient uniquement d'une prédiction du modèle TxGNN (apprentissage profond). La signalisation de l'IGF-1 intervient dans la croissance, qui est altérée dans le syndrome de Turner. Toutefois, inhiber l'IGF-1R irait plutôt à l'encontre de l'objectif habituel de stimulation de la croissance. **Aucune justification thérapeutique plausible n'est étayée par les données disponibles.**

Les autres prédictions du même classement appartiennent en grande partie à des groupes liés entre eux, ce qui indique qu'elles ne constituent pas des preuves indépendantes :
- **Groupe Turner / chromosome X** : mosaïque monosomie X, syndrome de Turner par anomalies structurelles du chromosome X, anomalie du nombre de chromosomes X, trouble du développement sexuel d'origine chromosomique, dysgénésie gonadique mixte.
- **Groupe varices** : varices œsophagiennes avec ou sans saignement, maladie variqueuse. Aucun lien mécanistique clair avec le blocage de l'IGF-1R ; le score provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.
- **Maladie mitochondriale (anomalies de l'ADN nucléaire)** : lien indirect et spéculatif.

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
| 68452994 | TEPEZZA 500 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | AMGEN EUROPE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-teprotumumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TEPEZZA 500 mg, poudre pour solution à diluer pour perfusion (code CIS 68452994), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> TEPEZZA est indiqué chez l’adulte pour le traitement de l’ophtalmopathie basedowienne modérée à sévère.

Source : [TEPEZZA 500 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tepezza-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 68452994 ; date d'AMM : 2025-06-19 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-teprotumumab-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications de la notice ne sont pas disponibles dans les données compilées ; veuillez consulter la notice pour ces informations.

**Interactions médicamenteuses** : 45 interactions de niveau modéré ont été identifiées, principalement avec des antidiabétiques (20 sont détaillées dans les données). Il s'agit probablement d'un risque de déséquilibre glycémique (hyperglycémie), ce qui est cohérent avec le blocage de l'IGF-1R, mais le mécanisme n'est pas précisé dans les données. Exemples :
- Inhibiteurs de l'alpha-glucosidase et biguanides : acarbose, metformine
- Thiazolidinediones : pioglitazone
- Sulfamides hypoglycémiants : chlorpropamide, glimépiride, glipizide, glibenclamide, acétohexamide
- Inhibiteurs de la DPP-4 : alogliptine, saxagliptine, linagliptine
- Inhibiteurs du SGLT2 : canagliflozine, dapagliflozine, empagliflozine, ertugliflozine
- Agonistes du GLP-1 : albiglutide, dulaglutide, sémaglutide, exénatide
- Insuline humaine

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication. Le mécanisme (inhibition de l'IGF-1R) semble en contradiction avec les objectifs thérapeutiques du syndrome de Turner.

<!-- review:begin fr-lic-20261106-teprotumumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le mécanisme (inhibition de l'IGF-1R) semble en contradiction avec les objectifs thérapeutiques du syndrome de Turner. De plus, l'AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque le criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-teprotumumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice sur le site de l'ANSM (donnée bloquante).
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Établir un argumentaire biologique plausible pour l'inhibition de l'IGF-1R dans le syndrome de Turner, ou envisager une indication candidate alternative plus cohérente.
- Rechercher des études précliniques ou observationnelles avant tout développement clinique.

<!-- review:begin fr-lic-20261106-teprotumumab-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Établir un argumentaire biologique plausible pour l'inhibition de l'IGF-1R dans le syndrome de Turner, ou envisager une indication candidate alternative plus cohérente. / Clarifier les raisons de l'annulation de l'AMM et le statut de commercialisation actuel. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-teprotumumab-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque le criblage de sécurité » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarifier les raisons de l'annulation de l'AMM et le statut de commercialisation actuel » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TEPEZZA 500 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [TEPEZZA 500 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/tepezza-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

