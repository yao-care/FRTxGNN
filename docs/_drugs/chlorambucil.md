---
layout: default
title: Chlorambucil
parent: Prédiction du modèle uniquement (L5)
nav_order: 160
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "CHLORAMBUCIL"
predicted_indications: ["ALK-positive large B-cell lymphoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "small cell lung carcinoma"]
description: "Chlorambucil : nouvelle indication prédite, ALK-positive large B-cell lymphoma (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Chlorambucil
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

## Chlorambucil: ALK-positive large B-cell lymphoma
{: .text-alpha }

## Résumé en Une Phrase

Chlorambucil est un agent alkylant de l'ADN, initialement utilisé pour traiter le lymphome de Hodgkin, le lymphome folliculaire, la leucémie lymphoblastique aiguë et d'autres hémopathies lymphoïdes.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **lymphome pulmonaire primitif** (la prédiction de rang 4, retenue ici car c'est la seule à disposer d'un corpus de littérature substantiel et à avoir atteint l'étape S1).
Cette direction est actuellement soutenue par **11 publications** (aucun essai clinique enregistré), dont la plupart sont anciennes, rétrospectives ou peu spécifiques.

Le rang 4 a été retenu comme candidat principal en raison de la qualité relative de ses preuves.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | ALK-positive large B-cell lymphoma |
| Score de Prédiction TxGNN | 0.9961 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Chlorambucil (traduction non officielle) : « Le chlorambucil, un dérivé aromatique de la moutarde azotée, est un agent alkylant. Le chlorambucil interfère avec la réplication de l'ADN et induit l'apoptose cellulaire par l'accumulation de p53 cytosolique et l'activation subséquente de Bax, un promoteur de l'apoptose. » Texte original en anglais : "Chlorambucil, an aromatic nitrogen mustard derivative, is an alkylating agent. Chlorambucil interferes with DNA replication and induces cellular apoptosis via the accumulation of cytosolic p53 and subsequent activation of Bax, an apoptosis promoter." ([DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213), version du 2025-01-08 ; consulté le 2026-11-19). D'après les informations connues, le chlorambucil est un agent alkylant (moutarde azotée) qui réticule l'ADN des cellules lymphoïdes, avec une efficacité établie dans plusieurs hémopathies B.

Le lymphome pulmonaire primitif correspond le plus souvent à un lymphome de la zone marginale de type MALT, un lymphome B indolent extranodal. Cette tumeur est proche, par sa nature de lymphome B de bas grade, des indications d'origine (lymphome folliculaire, néoplasme des cellules B matures). Les alkylants comme le chlorambucil ont été utilisés dans les lymphomes MALT, y compris dans des recommandations de prise en charge des lymphomes extranodaux et dans des séries rétrospectives.

Le mécanisme (réticulation de l'ADN dans des clones B de bas grade) est donc cohérent, mais le lien reste indirect : les preuves sont anciennes, rétrospectives ou non spécifiques, et le chlorambucil est aujourd'hui largement supplanté par des stratégies plus récentes.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [3307632](https://pubmed.ncbi.nlm.nih.gov/3307632/) | 1987 | Essai de phase II | Gan to Kagaku Ryoho | 8 patients avec hémopathies traités par chlorambucil ; rémission partielle chez 2 LLC, 1 lymphome folliculaire et 1 pseudolymphome pulmonaire ; myélosuppression |
| [18603558](https://pubmed.ncbi.nlm.nih.gov/18603558/) | 2008 | Recommandations | Haematologica | Recommandations italiennes pour les lymphomes pulmonaires et médiastinaux primitifs |
| [19541720](https://pubmed.ncbi.nlm.nih.gov/19541720/) | 2009 | Cohorte | Eur Respir J | 63 cas parisiens de lymphome pulmonaire MALT : caractéristiques et pronostic |
| [25452791](https://pubmed.ncbi.nlm.nih.gov/25452791/) | 2015 | Cas clinique / revue | Exp Ther Med | Lymphome MALT pulmonaire chez une patiente de 19 ans et revue de la littérature |
| [11289295](https://pubmed.ncbi.nlm.nih.gov/11289295/) | 2001 | Cas clinique | Dis Colon Rectum | Lymphome MALT simultané du côlon et du poumon ; traitement incluant mitoxantrone et chlorambucil |
| [3699123](https://pubmed.ncbi.nlm.nih.gov/3699123/) | 1986 | Série de cas / revue | Eur J Respir Dis | Lymphome non hodgkinien pulmonaire primitif traité par chlorambucil pendant 5 mois |
| [6248988](https://pubmed.ncbi.nlm.nih.gov/6248988/) | 1980 | Cas clinique | Sem Hop | Lymphosarcome pulmonaire sécrétant une IgM ; rémission sous chlorambucil continu avec 3 ans de suivi |
| [36672456](https://pubmed.ncbi.nlm.nih.gov/36672456/) | 2023 | Cohorte | Cancers | Ibrutinib vs chlorambucil dans la LLC/LL (RESONATE-2) ; contexte comparatif, non spécifique au lymphome pulmonaire |
| [14654083](https://pubmed.ncbi.nlm.nih.gov/14654083/) | 2004 | Mécanistique | Leuk Res | Rôle potentiel de la COX-2 dans la pathogenèse des lymphomes |
| [11250989](https://pubmed.ncbi.nlm.nih.gov/11250989/) | 2001 | Cas-témoins | J Clin Oncol | Cancer du poumon après maladie de Hodgkin et lien avec le traitement (sécurité) |
| [9000608](https://pubmed.ncbi.nlm.nih.gov/9000608/) | 1997 | Cohorte | Br J Cancer | Seconds cancers après maladie de Hodgkin (Royal Marsden) (sécurité) |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66518292 | CHLORAMINOPHENE 2 mg, gélule | Gélule | TECHNI-PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-chlorambucil-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CHLORAMINOPHENE 2 mg, gélule (code CIS 66518292), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> CHLORAMINOPHENE 2 mg, gélule est indiqué chez les adultes dans :
> · Leucémie lymphoïde chronique.
> · Lymphomes hodgkiniens et non hodgkiniens.
> · Néphropathies membraneuses avec syndrome néphrotique idiopathique (protéinurie ≥ 3,5 g par jour ou ratio protéine/créatinine > 2) en association avec les corticostéroïdes.

Source : [CHLORAMINOPHENE 2 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66518292/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66518292 ; date d'AMM : 1997-12-04 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-chlorambucil-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (agent alkylant, moutarde azotée) |
| Risque de Myélosuppression | Élevé (les données de la littérature signalent une myélosuppression ; neutropénie, thrombopénie, leucopénie et anémie figurent parmi les contre-indications du graphe de connaissances) |
| Classification d'Émétogénicité | Faible à moyenne (selon la classe du médicament) |
| Éléments de Surveillance | NFS avec formule et plaquettes, fonction hépatique et rénale |
| Protection de Manipulation | Suivre les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : épilepsie, thrombopénie, syndrome néphrotique (y compris familial et néphrose lipoïdique), neutropénie, agranulocytose, anémie (y compris macrocytaire), pneumopathie interstitielle, atteinte hépatique d'origine médicamenteuse, leucopénie, lymphopénie, fibrose pulmonaire, leucémies aiguës (dont leucémies de lignée ambiguë et à phénotype mixte).
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Majeures : déférifrone, samarium (153Sm) lexidronam.
  - Modérées : amphotéricine B (y compris formes lipidique, sulfate de cholestéryle et liposomale), palifermine, chlorure de strontium Sr-89, mercaptopurine, roflumilast, chloramphénicol (y compris ophtalmique).
  - Mineure : lévofloxacine.
- **Signaux de la littérature** : risque de seconds cancers après traitement (cancer du poumon, leucémies aiguës) ; toxicité neurologique (crises convulsives) à haute dose.

Pour les mises en garde officielles, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves pour le lymphome pulmonaire primitif (L3) sont anciennes, rétrospectives et indirectes, sans essai clinique enregistré. Le chlorambucil est largement remplacé par des thérapies ciblées. Les données de sécurité de la notice sont manquantes, ce qui bloque le passage au criblage de sécurité.

<!-- review:begin fr-lic-20261106-chlorambucil-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le chlorambucil n'a plus d'AMM valide en France et est largement remplacé par des thérapies ciblées. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-chlorambucil-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications officielles issues de la notice de l'ANSM
- Données détaillées sur le mécanisme d'action (MOA)
- Données cliniques récentes et spécifiques au lymphome MALT pulmonaire (essais prospectifs ou séries contemporaines) comparant le chlorambucil aux standards actuels
- Évaluation du risque de seconds cancers et plan de surveillance hématologique
- Clarification du statut réglementaire

<!-- review:begin fr-lic-20261106-chlorambucil-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire, l'AMM unique étant annulée » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-chlorambucil-2 -->

**Note sur les autres prédictions :** les prédictions de rang 1 et 2 (LLC/LL avec hypermutation somatique IGHV et LLC/LL pré-centre germinatif) sont de proche parenté avec les indications d'origine mais sans preuve spécifique (niveau L4, Hold). Le lymphome B à grand cellules ALK-positif, l'adénocarcinome fœtal pulmonaire bien différencié et le blastome pulmonaire (niveau L5) reposent uniquement sur la prédiction du modèle. La leucémie lymphoblastique aiguë est déjà une indication d'origine. Le carcinome pulmonaire à petites cellules (L3, Hold) repose sur des données anciennes et précliniques sans rôle évident dans la pratique actuelle.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « n'a plus d'AMM valide en France et » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « l'AMM unique étant annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CHLORAMINOPHENE 2 mg, gélule est citée | Section sourcée ajoutée | [CHLORAMINOPHENE 2 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66518292/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

