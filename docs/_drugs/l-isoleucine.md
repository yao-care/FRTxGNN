---
layout: default
title: L-Isoleucine
parent: Prédiction du modèle uniquement (L5)
nav_order: 431
evidence_level: L5
indication_count: 1
drugbank_id: DB00167
monitor_inn: "Isoleucine"
predicted_indications: ["gastroparesis (disease)"]
last_modified_at: 2026-12-22
description: "L-Isoleucine : nouvelle indication prédite, Gastroparésie (gastroparesis (disease)) (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# L-Isoleucine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## L-Isoleucine: Gastroparésie (gastroparesis (disease))
{: .text-alpha }

## Résumé en Une Phrase

L-Isoleucine est un acide aminé à chaîne ramifiée, présent dans de nombreuses solutions de nutrition parentérale commercialisées en France.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **gastroparésie (gastroparesis)**, mais aucun essai clinique ni aucune publication ne soutient actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Gastroparésie (gastroparesis (disease)) |
| Score de Prédiction TxGNN | 0.9932 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. La L-isoleucine est un acide aminé à chaîne ramifiée impliqué dans la synthèse protéique, la captation du glucose et le métabolisme énergétique.

Un lien hypothétique serait que les acides aminés et les voies de détection des nutriments modulent la vidange gastrique, la libération d'hormones intestinales (par exemple CCK, GLP-1) et l'état nutritionnel des patients atteints de gastroparésie. Ce raisonnement reste spéculatif et non étayé par des données.

Il faut aussi noter que les acides aminés alimentaires peuvent ralentir la vidange gastrique, ce qui irait à l'encontre d'un bénéfice dans cette maladie. La seule base de cette prédiction est un score TxGNN élevé, sans étude à l'appui.

## Informations de Marché en France

Au moins 20 AMM sont recensées ; cette liste peut être partielle. Parmi elles, 19 sont valides et 1 est annulée. Les produits listés sont des solutions ou émulsions contenant de la L-isoleucine, notamment pour perfusion et dialyse péritonéale. Les textes d'indication ne sont pas renseignés dans les données locales.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61960303 | AMINOVEN 10 POUR CENT, solution pour perfusion | Solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 69667989 | AMINOVEN 5 POUR CENT, solution pour perfusion | Solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 63183821 | AMINOPLASMAL 8, solution pour perfusion | Solution pour perfusion | B BRAUN MELSUNGEN | Active |
| 67972077 | AMINOPLASMAL 12, solution pour perfusion | Solution pour perfusion | B BRAUN MELSUNGEN | Active |
| 62947013 | AMINOPLASMAL 25, solution pour perfusion | Solution pour perfusion | B BRAUN MELSUNGEN | Active |
| 64743130 | AMINOSTAB, solution injectable pour perfusion en flacon | Solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 60274212 | REANUTRIFLEX, émulsion pour perfusion | Émulsion pour perfusion | B BRAUN MELSUNGEN | Active |
| 65461618 | NUTRINEAL PD4 A 1,1 % D'ACIDES AMINES, solution pour dialyse péritonéale | Solution pour dialyse péritonéale | VANTIVE | Active |
| 62932118 | REANUTRIFLEX OMEGA, émulsion pour perfusion | Émulsion pour perfusion | B BRAUN MELSUNGEN | Active |
| 67592324 | OLIMEL N12, émulsion pour perfusion | Émulsion pour perfusion | BAXTER | Active |
| 69063120 | OLIMEL N9, émulsion pour perfusion | Émulsion pour perfusion | BAXTER | Active |
| 66743613 | VAMINOLACT, solution pour perfusion en flacon | Solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 61983743 | OLIMEL N7, émulsion pour perfusion | Émulsion pour perfusion | BAXTER | Active |
| 62789435 | PRIMENE 10 %, solution injectable pour perfusion | Solution pour perfusion | BAXTER | Active |
| 63740918 | SMOFKABIVEN, émulsion pour perfusion | Solution et solution et émulsion pour perfusion | FRESENIUS KABI FRANCE | Active |
| 61117445 | CLINIMIX N9 G15 E, solution pour perfusion en poche bicompartiment | Solution et solution pour perfusion | BAXTER | Active |
| 60715870 | SMOFKABIVEN PROTEINE, émulsion pour perfusion | Émulsion pour perfusion | FRESENIUS KABI FRANCE | Active |
| 69985493 | VINTENE, solution injectable pour perfusion | Solution pour perfusion | BAXTER | Active |
| 60420681 | PERIKABIVEN, émulsion pour perfusion | Solution et émulsion et solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 61786735 | AMINOMIX 500, solution pour perfusion | Solution et solution pour perfusion | FRESENIUS KABI FRANCE | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'est recensée dans les données compilées pour ce rapport.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique ni publication. Les données de sécurité issues de la notice manquent, ce qui bloque le passage à l'étape de criblage de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser les mises en garde et contre-indications des notices ANSM
- Obtenir les données sur le mécanisme d'action (par exemple via DrugBank)
- Rechercher des études précliniques ou cliniques portant directement sur la gastroparésie
- Évaluer si un effet sur la vidange gastrique irait dans le sens du bénéfice ou à son encontre
- Vérifier la compatibilité des voies d'administration (actuellement surtout perfusion)
## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

