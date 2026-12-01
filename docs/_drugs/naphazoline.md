---
layout: default
title: Naphazoline
parent: Prédiction du modèle uniquement (L5)
nav_order: 524
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Naphazoline : nouvelle indication prédite, Hypotrichose simple du cuir chevelu (niveau de preuve L5). Indication d'origine : Non renseignée dans les AMM (usage connu : rougeur oculaire…"
monitor_inn: "naphazoline"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
---

# Naphazoline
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

## Naphazoline : D'un décongestionnant vasoconstricteur à l'hypotrichose simple du cuir chevelu
{: .text-alpha }

## Résumé en Une Phrase

Naphazoline est un vasoconstricteur agoniste alpha-adrénergique de la famille des imidazolines, utilisé en ophtalmologie pour réduire la rougeur oculaire et en décongestion nasale.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypotrichose simple du cuir chevelu**, mais **aucun essai clinique** et **aucune publication** ne soutiennent cette direction : il s'agit d'une prédiction purement algorithmique.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les AMM (usage connu : rougeur oculaire, décongestion) |
| Nouvelle Indication Prédite | Hypotrichose simple du cuir chevelu |
| Score de Prédiction TxGNN | 0,9983 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Naphazoline est (traduction non officielle) : « Agoniste des récepteurs adrénergiques alpha ». Texte original en anglais : "Adrenergic receptor alpha agonist" ([ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706), CC BY-SA 3.0 ; consulté le 2026-12-01). Sur la base des informations connues, la naphazoline agit sur les récepteurs alpha-adrénergiques (α1A, α2A, α2C) et provoque une vasoconstriction qui réduit la rougeur des yeux en resserrant les vaisseaux dilatés.

Le score de la prédiction provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. L'hypotrichose simple est une maladie génétique du développement du follicule pileux (variants de CDSN, APCDD1, RPL21, par exemple). Une vasoconstriction topique ne devrait pas corriger ce type de défaut, et aucune activité favorisant la croissance du follicule n'est documentée.

Les autres prédictions du classement présentent le même problème. Pour l'alopécie, les traitements établis (minoxidil, finastéride, inhibiteurs de JAK) agissent par vasodilatation, inhibition de la 5-alpha-réductase ou modulation immunitaire, un mécanisme opposé à la vasoconstriction de la naphazoline. Les prédictions pour les glaucomes (à angle ouvert et héréditaire primaire) ne sont pas non plus étayées. Une plausibilité très faible existe au niveau de la classe des agonistes alpha (brimonidine), mais la naphazoline n'est pas un hypotenseur oculaire établi.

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
| 67338728 | COLLYRE BLEU LAITER, flacon | Collyre | LABORATOIRES FRILAB | Active |
| 62545178 | XYLOCAINE 5 POUR CENT A LA NAPHAZOLINE, solution pour application muqueuse | Solution pour application | ASPEN PHARMA TRADING (IRLANDE) | Active |
| 69345098 | DERINOX, solution pour pulvérisation nasale | Solution pour pulvérisation | DESMA PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie, et non texte de notice) : hypertension, hyperglycémie, diabète et acidocétose diabétique, glaucome à angle fermé, maladies cardiovasculaires, hyperthyroïdie (dont maladie de Basedow et thyréotoxicose), infections oculaires et conjonctivite.
- **Cibles pharmacologiques** : récepteurs α1A, α2A et α2C humains. Cela explique les effets sympathomimétiques, avec notamment un risque de déclencher une fermeture de l'angle chez les yeux prédisposés.
- **Interactions médicamenteuses** : aucune interaction médicament-médicament cliniquement qualifiée n'est disponible. Seules des données de cibles pharmacologiques ont été compilées.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai ni publication. Le mécanisme vasoconstricteur n'a pas de lien plausible avec les troubles du développement du follicule pileux, et il est même opposé à celui des traitements établis de l'alopécie.
- Les données de sécurité officielles sont absentes.

<!-- review:begin fr-lic-20261201s-naphazoline-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 3 AMM françaises sur 3 sont valides, et les données de sécurité officielles sont absentes. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-naphazoline-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications officielles issues des notices de l'ANSM (point bloquant)
- Les données détaillées sur le mécanisme d'action
- Des études précliniques sur la croissance du follicule pileux, pour justifier tout travail ultérieur
- Une évaluation de la compatibilité des voies d'administration (topique cutanée contre formes ophtalmique et nasale existantes)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-01 | « 3 AMM sur 3 valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

