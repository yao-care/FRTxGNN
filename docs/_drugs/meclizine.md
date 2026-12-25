---
layout: default
title: Meclizine
parent: Prédiction du modèle uniquement (L5)
nav_order: 476
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "meclizine"
predicted_indications: ["allergic urticaria", "common cold", "nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "cold urticaria"]
description: "Meclizine : nouvelle indication prédite, Urticaire allergique (allergic urticaria) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Meclizine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Meclizine: Urticaire allergique (allergic urticaria)
{: .text-alpha }

## Résumé en Une Phrase

La méclozine est un antihistaminique H1 de première génération à activité anticholinergique centrale, initialement utilisé pour le vertige d'origine centrale et le mal des transports.
Le modèle TxGNN prédit qu'elle pourrait être utile pour l'**urticaire allergique**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Urticaire allergique (allergic urticaria) |
| Score de Prédiction TxGNN | 0.9967 |
| Niveau de Preuve | L5 (argument mécanistique indirect lié à la classe pharmacologique ; aucune étude spécifique à la méclozine) |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Meclizine (traduction non officielle) : « Le mécanisme précis par lequel la méclizine exerce son effet thérapeutique est inconnu, mais on présume qu'il implique un antagonisme du récepteur H1 de l'histamine. » Texte original en anglais : "The precise mechanism by which meclizine exerts its therapeutic effect is unknown but is presumed to involve antagonism of the histamine H1 receptor." ([DailyMed: Meclizine Hydrochloride (meclizine) prescribing information, St. Mary's Medical Park Pharmacy](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d2ff762-041d-74ed-e063-6394a90ac588), version du 2026-10-06 ; consulté le 2026-11-19). Sur la base des informations connues, la méclozine est un antihistaminique H1 de première génération doté d'une activité anticholinergique centrale. Son efficacité dans le vertige et le mal des transports repose sur cette action centrale.

L'urticaire allergique est une affection médiée par l'histamine, et le blocage des récepteurs H1 est le mécanisme établi du soulagement symptomatique. La prédiction est donc plausible par effet de classe. Le même raisonnement s'applique à l'urticaire au froid, également prédite (score de 0,9922), pour laquelle les antihistaminiques H1 sont le traitement de première intention.

Toutefois, cet appui est indirect : il est extrapolé d'autres antihistaminiques H1. Les antihistaminiques de seconde génération, recommandés par les lignes directrices, sont déjà disponibles et mieux tolérés (moins de sédation et d'effets anticholinergiques). Cela limite l'intérêt pratique de repositionner la méclozine.

## Autres Indications Prédites (pour information)

| Indication Prédite | Score TxGNN | Niveau de Preuve | Recommandation |
|------|------|------|------|
| Rhume | 0,9949 | L5 | Hold |
| Maladie de la cavité nasale | 0,9948 | L5 | Hold |
| Pharyngite | 0,9945 | L5 | Hold |
| Laryngopharyngite aiguë | 0,9937 | L5 | Hold |
| Urticaire au froid | 0,9922 | L5 | Research Question |

Pour le rhume, l'effet attendu est uniquement symptomatique et modeste (rhinorrhée, éternuements), et il est contrebalancé par la sédation et les effets anticholinergiques. Pour la pharyngite et la laryngopharyngite, l'assèchement des muqueuses pourrait être contre-productif. L'indication « maladie de la cavité nasale » est trop vague pour être évaluée.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60456535 | AGYRAX, comprimé sécable | Comprimé sécable | GEN.ORPH | Active |
| 69465286 | NAVIDOXINE, comprimé sécable | Comprimé sécable | MEDIXAL | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-meclizine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de AGYRAX, comprimé sécable (code CIS 60456535), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Chez l’adulte
> Traitement symptomatique de la crise vertigineuse.
> Prévention et traitement du mal des transports.

Source : [AGYRAX, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60456535/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60456535 ; date d'AMM : 1992-05-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-meclizine-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées.

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hyperplasie bénigne de la prostate, glaucome à angle fermé, sténose du pylore, obstruction du col vésical. Elles sont cohérentes avec l'activité anticholinergique du médicament.
- **Interactions médicamenteuses** : 252 interactions recensées. Les plus importantes :
  - **Majeures** : chlorure de potassium, citrate de potassium.
  - **Modérées** (cumul d'effets anticholinergiques ou dépresseurs du système nerveux central) : atropine, hyoscyamine, glycopyrronium, dicyclomine, clidinium, méthscopolamine, mépenzolate, trospium, morphine, opium, lopéramide, métoclopramide, nabilone, éluxadoline, eliglustat, phénylbutyrate de glycérol.

Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- L'effet de classe des antihistaminiques H1 rend la prédiction pour l'urticaire allergique plausible, mais aucune donnée spécifique à la méclozine n'existe. Le profil de tolérance (sédation, effets anticholinergiques) est défavorable face aux alternatives de seconde génération.

<!-- review:begin fr-lic-20261106-meclizine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le profil de tolérance (sédation, effets anticholinergiques) est défavorable face aux alternatives de seconde génération. De plus, la seule AMM française est annulée, ce qui limite toute voie réglementaire immédiate. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-meclizine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications), lacune bloquante pour tout dépistage de sécurité
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Rechercher des études spécifiques à la méclozine dans l'urticaire (essais, séries de cas)
- Démontrer un avantage potentiel par rapport aux antihistaminiques de seconde génération
- Clarifier la situation réglementaire et la compatibilité des voies d'administration

<!-- review:begin fr-lic-20261106-meclizine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire (AMM annulée) et la compatibilité des voies d'administration » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-meclizine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la seule AMM française est annulée, ce qui limite toute voie réglementaire immédiate » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Meclizine Hydrochloride (meclizine) prescribing information, St. Mary's Medical Park Pharmacy](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d2ff762-041d-74ed-e063-6394a90ac588) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de AGYRAX, comprimé sécable est citée | Section sourcée ajoutée | [AGYRAX, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60456535/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

