---
layout: default
title: Gemeprost
parent: Prédiction du modèle uniquement (L5)
nav_order: 358
evidence_level: L5
indication_count: 5
last_modified_at: 2026-10-28
monitor_inn: "gemeprost"
predicted_indications: ["atypical coarctation of aorta", "amenorrhea (disease)", "non-syndromic esophageal malformation", "aortic malformation", "pulmonary hypertension"]
description: "Gemeprost : nouvelle indication prédite, Atypical coarctation of aorta (niveau de preuve L5). En France, aucune AMM dans la BDPM pour ces données"
---

# Gemeprost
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

## Gemeprost: Atypical coarctation of aorta
{: .text-alpha }

## Résumé en Une Phrase

Gemeprost est un analogue de la prostaglandine E1 (PGE1), utilisé en gynécologie-obstétrique par voie vaginale (pessaire) pour le ramollissement du col utérin et l'interruption de grossesse. Aucune indication n'est enregistrée dans les données d'AMM françaises compilées pour ce rapport.
Le modèle TxGNN le prédit comme potentiellement efficace pour l'**aménorrhée**, avec **0 essai clinique** et **8 publications** (de 1987 à 1995). Ces publications portent sur l'interruption médicale de grossesse précoce et non sur le traitement de l'aménorrhée pathologique : il s'agit très probablement d'un artefact d'appariement des indications.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Atypical coarctation of aorta |
| Score de Prédiction TxGNN | 0.9953 |
| Niveau de Preuve | L5 (attribué prudemment ; voir ci-dessous) |
| Statut de Marché en France | Non commercialisé (aucune autorisation enregistrée) |
| Nombre d'AMM | 0 (valides : 0) |
| Décision Recommandée | Hold (question de recherche) |

Remarque : d'autres prédictions (coarctation atypique de l'aorte, malformation œsophagienne non syndromique, malformation aortique, hypertension pulmonaire) ont des scores comparables (0,9915 à 0,9953) mais n'ont aucune preuve clinique ni bibliographique (L5). L'aménorrhée est la seule prédiction disposant de littérature et fait donc l'objet de ce rapport.

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, gemeprost est un analogue de la PGE1. Il provoque un ramollissement du col utérin et des contractions utérines, ce qui correspond à son usage obstétrical connu.

Les publications associées à la prédiction « aménorrhée » décrivent l'usage de gemeprost chez des femmes en aménorrhée gestationnelle (jusqu'à 56-63 jours), seul ou après la mifépristone (RU 486), ou comme préparation cervicale avant aspiration. Le terme « aménorrhée » reflète ici le contexte de la grossesse débutante, et non le traitement d'une aménorrhée en tant que maladie.

Il ne s'agit donc pas d'un véritable repositionnement : le lien mécanistique avec le traitement d'une aménorrhée pathologique n'est pas démontré. Les autres prédictions (malformations aortiques ou œsophagiennes, hypertension pulmonaire) reposent uniquement sur le calcul du modèle. Le lien avec la PGE1, qui maintient la perméabilité du canal artériel chez le nouveau-né, concerne un autre composé, une autre voie et un autre contexte clinique ; il reste spéculatif.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [1751434](https://pubmed.ncbi.nlm.nih.gov/1751434/) | 1991 | ECR | Br J Obstet Gynaecol | Comparaison de la préparation cervicale avant aspiration du premier trimestre : mifépristone 200 mg vs pessaire de gemeprost 1 mg |
| [1525104](https://pubmed.ncbi.nlm.nih.gov/1525104/) | 1992 | Étude comparative (design non vérifié) | Br J Obstet Gynaecol | Gemeprost vaginal seul (1 mg toutes les 6 h, jusqu'à 3 doses) vs mifépristone puis gemeprost, pour l'avortement jusqu'à 56 jours |
| [2582769](https://pubmed.ncbi.nlm.nih.gov/2582769/) | 1989 | Étude clinique | Contraception | Perte sanguine chez 222 femmes ; avortement complet chez 98 % avec mifépristone + gemeprost |
| [8546658](https://pubmed.ncbi.nlm.nih.gov/8546658/) | 1995 | Étude clinique | Aust N Z J Obstet Gynaecol | Évaluation quantitative de la perte sanguine lors de l'interruption précoce de grossesse (mifépristone + gemeprost) |
| [2891991](https://pubmed.ncbi.nlm.nih.gov/2891991/) | 1987 | Étude clinique | Lancet | Avortement thérapeutique chez 100 femmes (< 56 jours) avec mifépristone puis pessaire de gemeprost |
| [7507707](https://pubmed.ncbi.nlm.nih.gov/7507707/) | 1993 | Étude clinique/biochimique | Br J Obstet Gynaecol | Variations de l'alpha-fœtoprotéine et des hormones placentaires après deux méthodes d'avortement médical |
| [3069265](https://pubmed.ncbi.nlm.nih.gov/3069265/) | 1988 | Revue | Baillieres Clin Obstet Gynaecol | Anti-progestatifs et analogues de prostaglandines pour l'interruption de grossesse |
| [3193407](https://pubmed.ncbi.nlm.nih.gov/3193407/) | 1988 | Revue | J Reprod Fertil Suppl | Prostaglandines et anti-gestagènes pour l'interruption de grossesse précoce |

## Informations de Marché en France

## Considérations de Sécurité

Aucune donnée de sécurité exploitable n'est disponible : les mises en garde et contre-indications de la notice ANSM n'ont pas pu être récupérées, et aucune interaction médicamenteuse n'a été retrouvée. Veuillez consulter la notice pour les informations de sécurité.

À noter, sur la base des propriétés connues d'un analogue de la PGE1 : l'activité utérotonique marquée est un point d'attention majeur dans tout contexte autre qu'obstétrical.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le score TxGNN est élevé (0,9936), mais la littérature disponible concerne l'interruption médicale de grossesse précoce, et non le traitement de l'aménorrhée pathologique. Il s'agit d'un artefact d'appariement et non d'un repositionnement réel. Les quatre autres prédictions n'ont aucune preuve (L5) et leur plausibilité mécanistique est faible, hormis une certaine plausibilité biologique pour l'hypertension pulmonaire.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), une lacune bloquante pour le dépistage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Vérifier le design et le texte intégral des études (notamment PMID 1525104 et 1751434) pour confirmer le niveau de preuve
- Clarifier si une indication d'aménorrhée pathologique a un fondement biologique réel, ou écarter cette prédiction comme artefact
- Pour l'hypertension pulmonaire : travaux précliniques substantiels préalables, compte tenu de la forme pessaire vaginale, et des traitements prostanoïdes déjà disponibles

<!-- review:begin fr-lic-20261201s-gemeprost-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « , de l'absence de commercialisation et des traitements prostanoïdes déjà disponibles » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-gemeprost-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-01 | prémisse « absence de commercialisation » retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

