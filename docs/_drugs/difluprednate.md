---
layout: default
title: Difluprednate
parent: Prédiction du modèle uniquement (L5)
nav_order: 240
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "DIFLUPREDNATE"
predicted_indications: ["familial adrenal hypoplasia with absent pituitary luteinizing hormone", "seborrheic keratosis", "PAGOD syndrome", "vulvar inverted follicular keratosis", "adrenocortical insufficiency", "seborrheic dermatitis", "46,XY disorder of sex development", "necrobiosis lipoidica", "nephrotic syndrome", "iris disease"]
description: "Difluprednate : nouvelle indication prédite, Familial adrenal hypoplasia with absent pituitary luteinizing hormone (niveau de preuve L5). Indication d'origine : Non renseignée dans les données locale"
---

# Difluprednate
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

## Difluprednate: Familial adrenal hypoplasia with absent pituitary luteinizing hormone
{: .text-alpha }

## Résumé en Une Phrase

Le difluprednate est un corticoïde de synthèse puissant, utilisé en ophtalmologie pour traiter l'inflammation et la douleur après chirurgie oculaire ainsi que l'uvéite antérieure.
Le modèle TxGNN place en tête de classement la **forme familiale d'hypoplasie surrénalienne avec absence de LH hypophysaire** (score de 0,9996), mais cette prédiction n'est soutenue par aucune donnée clinique. La piste la plus plausible sur le plan biologique est la **maladie de l'iris**, soutenue par **0 essai clinique** et **1 publication** préclinique.

<!-- review:begin fr-lic-20261106-difluprednate-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le difluprednate est un corticoïde de synthèse puissant, utilisé en ophtalmologie pour traiter l'inflammation et la douleur après chirurgie oculaire ainsi que l'uvéite antérieure. La seule AMM française recensée (une crème dermatologique) est aujourd'hui annulée et ne mentionne aucune indication. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-difluprednate-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Familial adrenal hypoplasia with absent pituitary luteinizing hormone |
| Score de Prédiction TxGNN | 0.9996 |
| Niveau de Preuve | L5 (rang 1) ; L4 (maladie de l'iris) |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold (rang 1) ; question de recherche pour la maladie de l'iris |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Difluprednate (traduction non officielle) : « Les corticostéroïdes inhibent la réponse inflammatoire à divers agents déclenchants et peuvent retarder ou ralentir la cicatrisation. Ils inhibent l'œdème, le dépôt de fibrine, la dilatation capillaire, la migration leucocytaire, la prolifération capillaire, la prolifération des fibroblastes, le dépôt de collagène et la formation de cicatrices associés à l'inflammation. […] Le difluprednate est structurellement similaire aux autres corticostéroïdes. » Texte original en anglais : "Corticosteroids inhibit the inflammatory response to a variety of inciting agents and may delay or slow healing. They inhibit edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] Difluprednate is structurally similar to other corticosteroids." ([DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa), version du 2026-08-18 ; consulté le 2026-11-19). Le difluprednate est toutefois un agoniste du récepteur des glucocorticoïdes (NR3C1), avec une affinité très élevée rapportée (Ki de 0,78 nM). Son effet anti-inflammatoire de classe est bien établi.

**Rang 1 (hypoplasie surrénalienne familiale).** Une logique de substitution en glucocorticoïdes pourrait être avancée. Elle est cependant faible : la maladie résulte d'un défaut congénital du développement (par exemple NR0B1/DAX-1) qu'un corticoïde topique ne corrige pas. Le difluprednate n'a aucun usage de substitution systémique établi.

**Maladie de l'iris (rang 10).** C'est le lien le plus cohérent. Le difluprednate en émulsion ophtalmique est utilisé contre l'inflammation du segment antérieur (uvéite antérieure), étroitement liée aux atteintes de l'iris (iritis, iridocyclite). La seule publication disponible est une étude pharmacocinétique chez le lapin : elle soutient la plausibilité biologique, mais pas l'efficacité clinique. La définition de cette indication reste par ailleurs imprécise.

**Autres prédictions.** Les indications de rang 2 à 9 relèvent soit d'une logique de classe des corticoïdes (dermatite séborrhéique, nécrobiose lipoïdique, syndrome néphrotique, insuffisance surrénalienne), soit d'un lien mécanistique très faible (kératose séborrhéique, syndrome PAGOD, kératose folliculaire inversée vulvaire, trouble du développement sexuel 46,XY). Aucune n'est étayée par des données propres au difluprednate.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [21182429](https://pubmed.ncbi.nlm.nih.gov/21182429/) | 2011 | Étude préclinique (pharmacocinétique, lapin) | J Ocul Pharmacol Ther | Évaluation des caractéristiques pharmacocinétiques et pharmacodynamiques du difluprednate en émulsion ophtalmique, comparé à d'autres agents ophtalmiques, par dosage de liaison au récepteur des glucocorticoïdes |

Cette publication concerne la maladie de l'iris (rang 10). Aucune littérature n'est disponible pour les autres indications prédites.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63588061 | EPITOPIC 0,05 POUR CENT, crème | Crème | ETHYX PHARMACEUTICALS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-difluprednate-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de EPITOPIC 0,05 POUR CENT, crème (code CIS 63588061), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Indications privilégiées où la corticothérapie locale est tenue pour le meilleur traitement :
> o eczéma de contact
> o dermatite atopique
> o lichénification
> · Indications où la corticothérapie locale est l'un des traitements habituels :

Source : [EPITOPIC 0,05 POUR CENT, crème — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63588061/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63588061 ; date d'AMM : 1995-09-07 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-difluprednate-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie du graphe PrimeKG, et non texte de notice) : hypertension oculaire, kératite herpétique (virus HSV), tuberculose oculaire, ulcère cornéen mycosique.
- **Interactions médicamenteuses** : aucune interaction médicament-médicament identifiée. La seule entrée concerne la cible pharmacologique du produit, le récepteur des glucocorticoïdes (agoniste).

Les mises en garde et contre-indications de la notice n'ont pas pu être obtenues. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold** (pour l'ensemble des indications prédites ; la maladie de l'iris peut être retenue comme question de recherche)

**Justification :**
- Toutes les prédictions reposent sur le score du modèle seul (L5), sauf la maladie de l'iris (L4) qui ne dispose que d'une étude préclinique chez l'animal. Aucun essai clinique n'existe.
- Les données de sécurité de la notice manquent, ce qui bloque l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-difluprednate-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Aucun essai clinique n'existe, et le produit n'est plus commercialisé en France (AMM annulée). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-difluprednate-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (ANSM) pour les mises en garde et contre-indications.
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Définir précisément l'indication « maladie de l'iris » et rechercher des données cliniques sur l'uvéite antérieure ou l'iridocyclite avec le difluprednate.
- Vérifier la compatibilité des voies d'administration (formulation ophtalmique contre voie requise pour chaque indication).
- Pour les indications systémiques (insuffisance surrénalienne, syndrome néphrotique), comparer aux traitements établis, car le difluprednate ne dispose d'aucune donnée de dosage systémique.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « La seule AMM française recensée (une crème dermatologique) est aujourd'hui annulée et ne mentionne aucune indication » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et le produit n'est plus commercialisé en France (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de EPITOPIC 0,05 POUR CENT, crème est citée | Section sourcée ajoutée | [EPITOPIC 0,05 POUR CENT, crème — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63588061/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

