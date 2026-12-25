---
layout: default
title: Emicizumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 279
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "emicizumab"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "thrombotic thrombocytopenic purpura", "fetal and neonatal alloimmune thrombocytopenia", "flood factor deficiency"]
description: "Emicizumab : nouvelle indication prédite, Pseudo-von Willebrand disease (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Emicizumab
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

## Emicizumab: Pseudo-von Willebrand disease
{: .text-alpha }

## Résumé en Une Phrase

Emicizumab est un anticorps bispécifique initialement utilisé pour le traitement de l'hémophilie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **déficit acquis en facteur de coagulation**, dont la forme principale documentée est l'hémophilie A acquise. Les données compilées pour ce rapport montrent **aucun essai clinique enregistré** mais **20 publications**, dont plusieurs études prospectives à un seul bras.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pseudo-von Willebrand disease |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 (plafonné : études à un seul bras, non randomisées) |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold (maintien en attente) ; étape de recherche à approfondir |

*Remarque : le score le plus élevé du modèle (0,9999) concerne la pseudo-maladie de von Willebrand, mais celle-ci n'est soutenue par aucune preuve (L5) et son lien mécanistique est faible. Ce rapport se concentre donc sur l'indication la mieux étayée, le déficit acquis en facteur de coagulation (classé 5e par le modèle).*

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Emicizumab (traduction non officielle) : « HEMLIBRA relie le facteur IX activé et le facteur X afin de restaurer la fonction du facteur VIII activé manquant, nécessaire à une hémostase efficace. » Texte original en anglais : "HEMLIBRA bridges activated factor IX and factor X to restore the function of missing activated factor VIII that is needed for effective hemostasis." ([DailyMed: Hemlibra (emicizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2483adba-fab6-4d1b-96c5-c195577ed071), version du 2025-07-11 ; consulté le 2026-11-19). Sur la base des informations pharmacologiques connues, emicizumab est un anticorps bispécifique qui lie le facteur IX activé et le facteur X, et reproduit la fonction de cofacteur du facteur VIII activé.

Dans l'hémophilie A acquise, des autoanticorps neutralisent le facteur VIII. Emicizumab n'a pas d'homologie structurale avec le facteur VIII et n'est donc pas neutralisé par ces inhibiteurs. Il rétablit le pontage entre FIXa et FX, ce qui offre une justification biologique directe et cohérente.

Cette logique ne vaut que pour l'hémophilie A acquise, et non pour l'ensemble des déficits acquis en facteurs de coagulation. Pour les autres prédictions (troubles plaquettaires, purpura thrombotique thrombocytopénique, etc.), le lien mécanistique est faible ou spéculatif.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement dans les données compilées. Les études prospectives citées ci-dessous sont identifiées par la littérature, mais leurs numéros d'enregistrement n'ont pas pu être vérifiés.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [36696195](https://pubmed.ncbi.nlm.nih.gov/36696195/) | 2023 | Essai de phase III ouvert, bras unique | J Thromb Haemost | Première étude prospective multicentrique de la prophylaxie par emicizumab dans l'hémophilie A acquise (Japon) |
| [37858328](https://pubmed.ncbi.nlm.nih.gov/37858328/) | 2023 | Essai de phase II ouvert, bras unique | Lancet Haematol | GTH-AHA-EMI : emicizumab protège des saignements et permet de différer l'immunosuppression pendant les 12 premières semaines |
| [39134043](https://pubmed.ncbi.nlm.nih.gov/39134043/) | 2025 | Étude prospective à bras unique (analyse finale) | Thromb Haemost | AGEHA : prophylaxie par emicizumab avec ou sans immunosuppression, y compris chez les patients inéligibles à l'immunosuppression |
| [40795229](https://pubmed.ncbi.nlm.nih.gov/40795229/) | 2025 | Cohorte | Blood Adv | Suivi à 2 ans de GTH-AHA-EMI : bénéfice de survie durable avec immunosuppression différée |
| [38936699](https://pubmed.ncbi.nlm.nih.gov/38936699/) | 2024 | Cohorte comparative | J Thromb Haemost | Comparaison entre emicizumab et traitement immunosuppresseur dans la prise en charge de l'hémophilie A acquise |
| [38049124](https://pubmed.ncbi.nlm.nih.gov/38049124/) | 2024 | Recommandations de consensus | Hamostaseologie | Recommandations du groupe GTH-AHA sur l'emploi d'emicizumab dans l'hémophilie A acquise |
| [39361769](https://pubmed.ncbi.nlm.nih.gov/39361769/) | 2024 | Cohorte rétrospective multicentrique | Blood Adv | 62 patients traités hors AMM par emicizumab dans 12 centres américains |
| [37276345](https://pubmed.ncbi.nlm.nih.gov/37276345/) | 2023 | Série de cas | Haemophilia | Emicizumab dans l'hémophilie A acquise, sans essai randomisé disponible |
| [39536818](https://pubmed.ncbi.nlm.nih.gov/39536818/) | 2025 | Revue narrative | J Thromb Haemost | Prise en charge de l'hémophilie A acquise à l'ère d'emicizumab |
| [40683780](https://pubmed.ncbi.nlm.nih.gov/40683780/) | 2025 | Revue | Blood Rev | Tendances actuelles de la prise en charge de l'hémophilie A acquise |

Les dix autres publications récupérées (revues, avis d'experts, étude de dosage fonctionnel) n'ont pas été détaillées. Pour le thrombasthénie de Glanzmann, la seule publication retrouvée ([37391649](https://pubmed.ncbi.nlm.nih.gov/37391649/)) concerne le facteur VIIa recombinant et non emicizumab ; elle constitue un contexte indirect.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62696479 | HEMLIBRA 30 mg/mL, solution injectable | Solution injectable | ROCHE REGISTRATION (ALLEMAGNE) | Active |
| 61529993 | HEMLIBRA 150 mg/mL, solution injectable | Solution injectable | ROCHE REGISTRATION (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-emicizumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de HEMLIBRA 150 mg/mL, solution injectable (code CIS 61529993), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Hemlibra est indiqué en prophylaxie pour prévenir les épisodes hémorragiques chez les patients atteints d’hémophilie A (déficit congénital en facteur VIII) :
> ● avec inhibiteurs anti-facteur VIII
> ● sans inhibiteur anti-facteur VIII qui ont :
> - une forme sévère (FVIII &lt; 1 %)
> - une forme modérée (FVIII ≥ 1 % et ≤ 5 %) avec un phénotype hémorragique sévère.

Source : [HEMLIBRA 150 mg/mL, solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/hemlibra-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61529993 ; date d'AMM : 2018-02-23 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-emicizumab-1 -->

## Considérations de Sécurité

**Interactions médicamenteuses** (5 interactions identifiées) :
- **Complexe coagulant anti-inhibiteur (APCC)** : interaction **majeure**. Un risque de microangiopathie thrombotique est connu en cas d'association.
- Facteur antihémophilique recombinant humain : interaction modérée.
- Facteur VIIa recombinant humain : interaction modérée.
- Interactions pharmacologiques avec les cibles facteur X et facteur IX (liaison de l'anticorps, sans niveau de gravité attribué).

**Point d'attention lié aux prédictions** : pour le purpura thrombotique thrombocytopénique (score 0,9961), un agent pro-hémostatique est mécanistiquement contre-indiqué.

Veuillez consulter la notice pour les mises en garde et contre-indications, non disponibles dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Pour l'hémophilie A acquise, les preuves sont substantielles (études prospectives de phases II/III à un seul bras, cohortes, consensus), mais elles sont non randomisées et ne couvrent pas l'ensemble des déficits acquis en facteurs de coagulation. L'ensemble des autres prédictions repose uniquement sur le modèle (L5) ou sur un lien indirect (L4).
- Les données de sécurité de la notice (ANSM) sont manquantes, ce qui bloque le passage à l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-emicizumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les données de sécurité de la notice (ANSM) sont manquantes, ce qui bloque le passage à l'étape de criblage de sécurité, et les deux AMM françaises sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-emicizumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Télécharger et analyser la notice ANSM (mises en garde et contre-indications)
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Vérifier les identifiants d'essais enregistrés (NCT) pour les études sur l'hémophilie A acquise
- Préciser le statut réglementaire actuel d'emicizumab en France
- Redéfinir l'indication cible comme « hémophilie A acquise » plutôt que « déficit acquis en facteur de coagulation »
- Vérifier le terme « flood factor deficiency » dans l'ontologie source, probablement une erreur de données

<!-- review:begin fr-lic-20261106-emicizumab-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Préciser le statut réglementaire actuel d'emicizumab en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-emicizumab-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et les deux AMM françaises sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Hemlibra (emicizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2483adba-fab6-4d1b-96c5-c195577ed071) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de HEMLIBRA 150 mg/mL, solution injectable est citée | Section sourcée ajoutée | [HEMLIBRA 150 mg/mL, solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/hemlibra-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

