---
layout: default
title: Ginseng
parent: Prédiction du modèle uniquement (L5)
nav_order: 361
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ginseng : nouvelle indication prédite, Ostéoporose médicamenteuse (drug-induced osteoporosis) (niveau de preuve L5). Indication d'origine : Non renseignée dans l'AMM"
monitor_inn: "ginseng"
predicted_indications: ["drug-induced osteoporosis", "acne (disease)", "severe nonproliferative diabetic retinopathy", "hemorrhagic disease of newborn", "cortical cataract", "nuclear senile cataract", "diabetic retinopathy", "amenorrhea (disease)", "immature cataract", "craniostenosis cataract"]
---

# Ginseng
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

## Ginseng : D'une indication d'origine non renseignée à l'ostéoporose médicamenteuse
{: .text-alpha }

## Résumé en Une Phrase

Ginseng (DrugBank DB01404) est présent en France sous forme de préparation homéopathique (GINSENG BOIRON, dilutions 2CH à 30CH ou 4DH à 60DH). Aucune indication approuvée n'est renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**ostéoporose médicamenteuse**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette prédiction.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans l'AMM |
| Nouvelle Indication Prédite | Ostéoporose médicamenteuse (drug-induced osteoporosis) |
| Score de Prédiction TxGNN | 0,9995 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Le ginseng est une plante médicinale dont les principaux constituants actifs sont les ginsénosides. Aucune indication d'origine n'est documentée dans l'AMM française, ce qui empêche d'établir un lien direct entre l'usage initial et la nouvelle indication.

Des travaux précliniques évoquent une influence des ginsénosides sur le métabolisme osseux. Cette piste reste une hypothèse : les données compilées pour ce rapport ne contiennent aucune étude qui la confirme pour l'ostéoporose médicamenteuse. Le score de 0.9995 provient du modèle TxGNN (deep learning) et peut refléter des similarités que le modèle a apprises entre maladies voisines, et non une preuve biologique.

Le produit recensé dans la BDPM (GINSENG BOIRON) est une préparation homéopathique fortement diluée. La transposition de données obtenues avec des extraits de ginseng ou des ginsénosides à cette préparation est donc très incertaine.

<!-- review:begin fr-lic-20261201s-ginseng-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le produit commercialisé en France est une préparation homéopathique fortement diluée. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-ginseng-1 -->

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
| 62760800 | GINSENG BOIRON, degré de dilution compris entre 2CH et 30CH ou entre 4DH et 60DH | Comprimé et solution(s) et granules et poudre et pommade | BOIRON | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261201s-ginseng-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Ce médicament est commercialisé en France : 1 AMM valide sur 1. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-ginseng-2 -->

---

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 83 interactions sont recensées. Parmi celles analysées, toutes sont de niveau **modéré**. Elles concernent surtout les médicaments antidiabétiques, avec un risque probable d'effet hypoglycémiant additif :
  - Antidiabétiques oraux : metformine, pioglitazone, acarbose, glimépiride, chlorpropamide.
  - Inhibiteurs de la DPP-4 : alogliptine, linagliptine.
  - Inhibiteurs du SGLT2 : canagliflozine, dapagliflozine, empagliflozine.
  - Agonistes du GLP-1 : albiglutide, dulaglutide, sémaglutide, lixisénatide.
  - Insulines : asparte, dégludec, détémir, glargine, glulisine.
  - Acide acétylsalicylique.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour l'ostéoporose médicamenteuse repose uniquement sur le score du modèle (niveau L5), sans essai ni publication. Son indication d'origine n'est pas documentée.

<!-- review:begin fr-lic-20261106-ginseng-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le produit n'a plus d'AMM en vigueur et son indication d'origine n'est pas documentée. » Supprimé : l'affirmation contredisait les données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ginseng-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les informations de sécurité de la notice ANSM (mises en garde, contre-indications), actuellement manquantes et bloquantes pour l'étape de screening de sécurité.
- Les données sur le mécanisme d'action, par exemple via DrugBank, pour analyser le lien mécanistique avec le métabolisme osseux.
- Des études précliniques ou cliniques portant spécifiquement sur le ginseng ou les ginsénosides dans l'ostéoporose médicamenteuse.
- Une clarification de la pertinence des données du ginseng (extraits) pour une préparation homéopathique diluée.

**Remarque :** parmi les autres prédictions, la **rétinopathie diabétique** dispose de la base de preuves la plus riche (20 publications, niveau L4). Elle comprend surtout des études précliniques et des revues, ainsi qu'une étude prospective randomisée en double aveugle de 2026 sur le ginseng rouge coréen. Elle mérite une évaluation distincte, sous réserve de la confirmation des résultats cliniques.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Le produit n'a plus d'AMM en vigueur et s » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | « produit commercialisé » → produit recensé dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « commercialisé, 1 AMM valide sur 1 » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

