---
layout: default
title: Fluticasone
parent: Prédiction du modèle uniquement (L5)
nav_order: 342
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Fluticasone : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L5). Indication d'origine : Non précisée dans les données compilées (les textes d'indication des…"
monitor_inn: "fluticasone"
predicted_indications: ["migraine disorder", "Prinzmetal angina", "migraine with brainstem aura"]
drugbank_id: DB13867
---

# Fluticasone
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Fluticasone : D'un corticoïde inhalé/nasal à la migraine (prédiction à très faible niveau de preuve)
{: .text-alpha }

## Résumé en Une Phrase

Fluticasone est un corticoïde (glucocorticoïde) utilisé par voie nasale, inhalée et cutanée, commercialisé notamment sous les noms Flixonase, Flixotide et Avamys.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **migraine**, avec un score élevé, mais **aucun essai clinique** et **une seule publication** (qui traite d'effets indésirables, non d'efficacité) sont associés à cette prédiction.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non précisée dans les données compilées (les textes d'indication des AMM sont vides) |
| Nouvelle Indication Prédite | Migraine (*migraine disorder*) |
| Score de Prédiction TxGNN | 0,9920 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Fluticasone (traduction non officielle) : « Le propionate de fluticasone est un corticostéroïde trifluoré de synthèse doté d'une activité anti-inflammatoire. Il a été démontré in vitro que le propionate de fluticasone présente une affinité de liaison pour le récepteur humain des glucocorticoïdes 18 fois supérieure à celle de la dexaméthasone, presque deux fois supérieure à celle du 17-monopropionate de béclométasone (BMP), le métabolite actif du dipropionate de béclométasone, et plus de 3 fois supérieure à celle du budésonide. » Texte original en anglais : "Fluticasone propionate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone propionate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is 18 times that of dexamethasone, almost twice that of beclomethasone-17-monopropionate (BMP), the active metabolite of beclomethasone dipropionate, and over 3 times that of budesonide." ([DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2), version du 2026-10-23 ; consulté le 2026-11-19). D'après les connaissances générales, la fluticasone est un glucocorticoïde à action anti-inflammatoire locale, administré par voie nasale, inhalée ou cutanée. Les données compilées ne permettent pas d'en tirer une indication d'origine officielle.

Un lien hypothétique existe : l'inflammation neurogène participe à la physiopathologie de la migraine, et un anti-inflammatoire pourrait théoriquement agir sur ce processus. Il s'agit toutefois d'une **hypothèse spéculative** : aucun mécanisme crédible n'est établi.

La seule publication retrouvée porte sur les troubles neuropsychiatriques associés aux corticoïdes intranasaux. Elle concerne la sécurité, non l'efficacité, et suggère plutôt un risque d'effets indésirables neurologiques qu'un bénéfice. Le score élevé vient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, non une preuve biologique.

Deux autres prédictions de score comparable (angor de Prinzmetal, 0,9919 ; migraine avec aura du tronc cérébral, 0,9909) ne reposent sur aucune étude. La seconde est un sous-type de la migraine et reflète probablement la même prédiction. Aucun lien plausible n'est établi pour l'angor de Prinzmetal.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [18681087](https://pubmed.ncbi.nlm.nih.gov/18681087/) | 2008 | Revue | Annals of Allergy, Asthma & Immunology | Analyse des signalements de pharmacovigilance de l'OMS : grappe de cas de troubles neuropsychiatriques lors de l'usage de corticoïdes intranasaux. Étude de sécurité, sans démonstration d'efficacité dans la migraine |

---

## Informations de Marché en France

Les textes d'indication ne sont pas renseignés.

<!-- review:begin fr-lic-20261106-fluticasone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont annulées. Les textes d'indication ne sont pas renseignés. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fluticasone-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61748649 | FLIXONASE 50 microgrammes/dose, suspension nasale en flacon pulvérisateur avec pompe dose… | Suspension | GLAXOSMITHKLINE | Active |
| 62933355 | FLIXOTIDE 125 microgrammes/dose, suspension pour inhalation en flacon pressurisé | Suspension pour inhalation | GLAXOSMITHKLINE | Active |
| 63872528 | FLIXOVATE 0,005 %, pommade | Pommade | GLAXOSMITHKLINE | Active |
| 65156075 | FLIXOTIDE DISKUS 500 microgrammes/dose, poudre pour inhalation en récipient unidose | Poudre pour inhalation | GLAXOSMITHKLINE | Active |
| 60564219 | FIXORINOX 50 microgrammes/dose, suspension pour pulvérisation nasale | Suspension pour pulvérisation | THERABEL PHARMA (LUXEMBOURG) | Active |
| 66545581 | FLIXOTIDE 250 microgrammes/dose, suspension pour inhalation en flacon pressurisé | Suspension pour inhalation | GLAXOSMITHKLINE | Active |
| 68652265 | FLIXOTIDE 50 microgrammes/dose, suspension pour inhalation en flacon pressurisé | Suspension pour inhalation | GLAXOSMITHKLINE | Active |
| 69713543 | PROPIONATE DE FLUTICASONE TEVA 125 microgrammes/dose, suspension pour inhalation en flaco… | Suspension pour inhalation | TEVA (PAYS-BAS) | Active |
| 61856322 | FLIXOTIDE DISKUS 100 microgrammes/dose, poudre pour inhalation en récipient unidose | Poudre pour inhalation | GLAXOSMITHKLINE | Active |
| 66160831 | FLUTICASONE FUROATE TEVA 27,5 microgrammes/pulvérisation, suspension pour pulvérisation n… | Suspension pour pulvérisation | TEVA (PAYS-BAS) | Active |
| 65796011 | FLIXOVATE 0,05 %, crème | Crème | GLAXOSMITHKLINE | Active |
| 64103073 | FLUTICASONE FUROATE SUBSTIPHARM 27,5 microgrammes/pulvérisation, suspension pour pulvéris… | Suspension pour pulvérisation | SUBSTIPHARM | Active |
| 64115257 | FLIXOTIDE DISKUS 250 microgrammes/dose, poudre pour inhalation en récipient unidose | Poudre pour inhalation | GLAXOSMITHKLINE | Active |
| 68250875 | PROPIONATE DE FLUTICASONE TEVA 250 microgrammes/dose, suspension pour inhalation en flaco… | Suspension pour inhalation | TEVA (PAYS-BAS) | Active |
| 66921927 | AVAMYS 27,5 microgrammes/pulvérisation, suspension pour pulvérisation nasale | Suspension pour pulvérisation | GLAXOSMITHKLINE TRADING SERVICES (IRLANDE) | Active |
| 60781984 | PROPIONATE DE FLUTICASONE/SALMETEROL ARROW AIRMASTER 250 microgrammes/ 50 microgrammes/do… | Poudre pour inhalation | ARROW GENERIQUES | Active |
| 69376535 | PROPIONATE DE FLUTICASONE/SALMETEROL SANDOZ 125 microgrammes/ 25 microgrammes/dose, suspe… | Suspension pour inhalation | SANDOZ | Active |
| 65420621 | PROPIONATE DE FLUTICASONE/SALMETEROL BGR 125 microgrammes/25 microgrammes/dose, suspensio… | Suspension pour inhalation | BIOGARAN | Active |
| 68306249 | PROPIONATE DE FLUTICASONE/SALMETEROL ZENTIVA 500 microgrammes/50 microgrammes/dose, poudr… | Poudre pour inhalation | ZENTIVA FRANCE | Active |
| 64050311 | REVINTY ELLIPTA 92 microgrammes/22 microgrammes, poudre pour inhalation en récipient unid… | Poudre et poudre pour inhalation | GLAXOSMITHKLINE TRADING SERVICES (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-fluticasone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FIXORINOX 50 microgrammes/dose, suspension pour pulvérisation nasale (code CIS 60564219), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Rhinite allergique saisonnière de l'adulte et l'adolescent à partir de 12 ans.

Source : [FIXORINOX 50 microgrammes/dose, suspension pour pulvérisation nasale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60564219/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60564219 ; date d'AMM : 2010-05-18 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fluticasone-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 474 interactions recensées. Parmi les principales :
  - **Majeure** : clarithromycine.
  - **Modérées** : aprépitant, insuline humaine inhalée (action rapide).
  - Plusieurs autres interactions (par ex. prednisone, triamcinolone, simvastatine, oméprazole) sont de niveau non précisé.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations de sécurité.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur un score du modèle (niveau L5), sans essai clinique ni preuve d'efficacité. La seule publication disponible évoque plutôt un risque neuropsychiatrique. De plus, les données de sécurité de la notice sont absentes (blocage pour le dépistage de sécurité).

<!-- review:begin fr-lic-20261201s-fluticasone-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « De plus, le médicament est commercialisé en France (20 AMM valides) et les données » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-fluticasone-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice ANSM (mises en garde, contre-indications, indications d'origine).
- Données détaillées sur le mécanisme d'action (DrugBank).
- Recherche de preuves précliniques ou observationnelles reliant la fluticasone à la migraine.
- Évaluation de la compatibilité de la voie d'administration avec la migraine.
- Clarification du statut réglementaire actuel (la plupart des AMM sont actives ; certaines sont abrogées ou archivées).

<!-- review:begin fr-lic-20261115-fluticasone-1 -->

> **Correction de vérification (2026-11-15)**: Texte initial : « Clarification du statut réglementaire actuel (AMM annulées). » D’après la BDPM complète (CIS_bdpm et CIS_COMPO_bdpm, 2026-11-15), les spécialités contenant PROPIONATE DE FLUTICASONE comptent 58 AMM, dont 54 actives et 4 abrogées ou archivées. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt).

<!-- review:end fr-lic-20261115-fluticasone-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 20 AMM recensées sont annulées » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-15 | « Clarification du statut réglementaire actuel (AMM  » → « Clarification du statut réglementaire actuel (la p » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2) |
| 2026-12-01 | « commercialisé, 20 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FIXORINOX 50 microgrammes/dose, suspension pour pulvérisation nasale est citée | Section sourcée ajoutée | [FIXORINOX 50 microgrammes/dose, suspension pour pulvérisation nasale — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60564219/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

