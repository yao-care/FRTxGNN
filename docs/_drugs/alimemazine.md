---
layout: default
title: Alimemazine
parent: Prédiction du modèle uniquement (L5)
nav_order: 38
evidence_level: L5
indication_count: 3
monitor_inn: "alimemazine"
predicted_indications: ["IgE responsiveness, atopic", "nasal cavity disease", "recalcitrant atopic dermatitis"]
last_modified_at: 2026-12-25
description: "Alimemazine : nouvelle indication prédite, Réactivité IgE atopique (IgE responsiveness, atopic) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Alimemazine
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

## Alimémazine : antihistaminique H1 phénothiazinique → Réactivité IgE atopique (IgE responsiveness, atopic)
{: .text-alpha }

## Résumé en Une Phrase

L'alimémazine est un antihistaminique H1 sédatif de la famille des phénothiazines, aux propriétés anticholinergiques.
Le modèle TxGNN prédit qu'elle pourrait être utile pour la **réactivité IgE atopique (IgE responsiveness, atopic)**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Réactivité IgE atopique (IgE responsiveness, atopic) |
| Score de Prédiction TxGNN | 0,9960 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, l'alimémazine appartient à la classe des antihistaminiques H1 de première génération (phénothiazines), avec des propriétés sédatives et anticholinergiques. Elle agit sur les symptômes médiés par l'histamine.

La réactivité IgE atopique est un trait immunologique sous-jacent plutôt qu'une maladie définie par ses symptômes. Les antihistaminiques H1 traitent les symptômes en aval liés à l'histamine, mais ne modifient ni la production d'IgE ni la prédisposition atopique elle-même. Le lien mécanistique est donc faible.

Le score élevé du modèle n'est étayé par aucune preuve clinique retrouvée. Il reflète probablement la proximité de cette entité avec des affections allergiques proches dans les données du modèle, et non un effet démontré.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66801066 | THERALENE 5 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | LABORATOIRE XO | Active |
| 67410412 | THERALENE 4 POUR CENT, solution buvable | Solution buvable | LABORATOIRE XO | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-alimemazine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de THERALENE 5 mg, comprimé pelliculé sécable (code CIS 66801066), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Adulte: traitement des insomnies occasionnelles ou transitoires.
> · Enfant de plus de 6 ans et pesant plus de 20 kg : traitement de courte durée et de deuxième intention des insomnies d'endormissement liées à un état d'hyperéveil (vigilance accrue liée à des manifestations anxieuses au coucher), après échec des mesures comportementales seules.

Source : [THERALENE 5 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66801066/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66801066 ; date d'AMM : 1986-10-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-alimemazine-1 -->

## Considérations de Sécurité

- **Contre-indications relevées pour cette classe de médicament (hors texte de notice)** : syndrome du QT long (y compris familial), torsades de pointes, arrêt cardiaque soudain, troubles de la conduction cardiaque, infarctus du myocarde, hypotension orthostatique, épilepsie, maladies hépatiques, neutropénie, agranulocytose, leucopénie, thrombocytopénie, anémie, hyperplasie bénigne de la prostate, abus de substances/dépendance, hyperglycémie, obésité, carcinome mammaire féminin, ainsi que d'autres affections neurologiques (atrophie multisystématisée, dystonie, blépharospasme, maladie des noyaux gris centraux).
- **Interactions médicamenteuses** : 563 interactions recensées. Interactions majeures : bupropion, citrate de potassium. Interactions modérées, notamment : épinéphrine, atropine, hyoscyamine, glycopyrronium, morphine, clarithromycine, lopéramide, ainsi que plusieurs antidiabétiques (acarbose, alogliptine, canagliflozine, dapagliflozine, chlorpropamide, albiglutide).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (0,9960), sans essai ni publication, et le lien mécanistique est faible : l'alimémazine traite les symptômes histaminiques mais n'agit pas sur la réactivité IgE sous-jacente.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde, contre-indications) auprès de l'ANSM
- Obtenir les données sur le mécanisme d'action
- Identifier des études cliniques ou publications portant directement sur la réactivité IgE atopique
- Préciser un critère d'évaluation clinique concret (par exemple, un symptôme ou une maladie atopique définie) avant toute évaluation ultérieure

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de THERALENE 5 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [THERALENE 5 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66801066/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

