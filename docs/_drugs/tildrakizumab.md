---
layout: default
title: Tildrakizumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 762
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Tildrakizumab : nouvelle indication prédite, Rétinopathie diabétique non proliférante sévère (niveau de preuve L5). Indication d'origine : Non disponible dans les données compilées"
monitor_inn: "TILDRAKIZUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract", "drug-induced osteoporosis"]
---

# Tildrakizumab
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Tildrakizumab : De l'indication d'origine non documentée à la rétinopathie diabétique non proliférante sévère
{: .text-alpha }

## Résumé en Une Phrase

Tildrakizumab est un anticorps monoclonal anti-IL-23 p19 (commercialisé sous le nom ILUMETRI). Les données compilées pour ce rapport ne précisent pas son indication d'origine.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **rétinopathie diabétique non proliférante sévère**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non disponible dans les données compilées |
| Nouvelle Indication Prédite | Rétinopathie diabétique non proliférante sévère |
| Score de Prédiction TxGNN | 0,9963 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Tildrakizumab (traduction non officielle) : « Le tildrakizumab est un anticorps monoclonal IgG1/k humanisé qui se lie sélectivement à la sous-unité p19 de l'IL-23 et inhibe son interaction avec le récepteur de l'IL-23. L'IL-23 est une cytokine naturelle impliquée dans les réponses inflammatoires et immunitaires. » Texte original en anglais : "Tildrakizumab is a humanized IgG1/k monoclonal antibody that selectively binds to the p19 subunit of IL-23 and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in inflammatory and immune responses." ([DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde), version du 2026-11-02 ; consulté le 2026-11-19). Sur la base des informations connues, tildrakizumab est un anticorps monoclonal dirigé contre la sous-unité p19 de l'IL-23, une cytokine de l'axe inflammatoire IL-23/IL-17.

Une inflammation chronique de bas grade, dont la signalisation de l'axe IL-23/IL-17, pourrait contribuer aux lésions vasculaires rétiniennes de la rétinopathie diabétique. Ce lien reste toutefois **hypothétique**. Le traitement de référence cible le VEGF et la vascularisation rétinienne, et non l'IL-23.

Le score élevé (0,9963) est une prédiction purement computationnelle. En l'absence d'essais, de publications et de données sur le mécanisme d'origine, il ne suffit pas à justifier la poursuite du projet.

### Autres indications prédites (pour information)

| Rang | Indication prédite | Score TxGNN | Niveau de preuve | Commentaire |
|---|---|---|---|---|
| 2 | Rétinopathie diabétique | 0,9953 | L5 | Même raisonnement que ci-dessus : rôle inflammatoire secondaire de l'axe IL-23/Th17, spéculatif. L'immunosuppression systémique chez des patients diabétiques exigerait une évaluation attentive du risque infectieux. |
| 3 | Cataracte diabétique | 0,9921 | L5 | Lien mécanistique faible (voie des polyols, stress osmotique et oxydatif). Un biomédicament serait peu plausible pour une affection traitée chirurgicalement. |
| 4 | Ostéoporose d'origine médicamenteuse | 0,9920 | L5 | L'axe IL-23/IL-17 influence l'ostéoclastogenèse, d'où un lien indirect plausible. Aucun effet protecteur osseux démontré. C'est la prédiction biologiquement la plus plausible, mais elle reste computationnelle. |

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65992266 | ILUMETRI 200 mg, solution injectable en seringue préremplie | Solution injectable | ALMIRALL (ESPAGNE) | Active |
| 69596271 | ILUMETRI 100 mg, solution injectable en seringue préremplie | Solution injectable | ALMIRALL (ESPAGNE) | Active |
| 69150269 | ILUMETRI 100 mg, solution injectable en stylo prérempli | Solution injectable | ALMIRALL (ESPAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM du tableau ci-dessus ont pour titulaire ALMIRALL (Espagne) ; leur statut à jour figure dans l'Aperçu rapide et dans ce tableau.

<!-- review:begin fr-lic-20261201s-tildrakizumab-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les trois AMM (titulaire : ALMIRALL, Espagne) sont valides ; le médicament est commercialisé. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-tildrakizumab-1 -->

<!-- review:begin fr-lsmpc-20261225-tildrakizumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ILUMETRI 200 mg, solution injectable en seringue préremplie (code CIS 65992266), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Ilumetri est indiqué dans le traitement du psoriasis en plaques modéré à sévère chez l’adulte qui nécessite un traitement systémique.

Source : [ILUMETRI 200 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ilumetri-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65992266 ; date d'AMM : 2022-04-25 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tildrakizumab-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité (mises en garde et contre-indications non disponibles dans les données compilées).

**Interactions médicamenteuses** : 78 interactions recensées. Parmi les principales :
- **Majeures** : adalimumab, baricitinib, certolizumab pegol, cladribine (risque d'immunosuppression cumulée)
- **Modérées** : roflumilast, tacrolimus, ciclosporine, azathioprine, alemtuzumab, anakinra, canakinumab, dénosumab, alefacept, ainsi que certains vaccins (anatoxine tétanique, vaccin charbonneux, vaccin cholérique vivant)
- **Mineures** : sels de zinc (sulfate, acétate, gluconate, chlorure)

Chez des patients diabétiques, une immunosuppression systémique nécessiterait une évaluation spécifique du risque infectieux.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication. Le lien mécanistique avec la rétinopathie diabétique est spéculatif, et les données de sécurité de la notice font défaut.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde, contre-indications, indications approuvées), élément bloquant pour le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Mener une revue de la littérature préclinique sur le rôle de l'IL-23/IL-17 dans la rétinopathie diabétique
- Évaluer la compatibilité des voies d'administration (injectable systémique vs voies oculaires) et le profil de sécurité infectieuse chez les patients diabétiques
- Clarifier la situation réglementaire en France

<!-- review:begin fr-lic-20261106-tildrakizumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tildrakizumab-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde) |
| 2026-12-01 | « trois AMM valides » → titulaire conservé, renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ILUMETRI 200 mg, solution injectable en seringue préremplie est citée | Section sourcée ajoutée | [ILUMETRI 200 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ilumetri-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

