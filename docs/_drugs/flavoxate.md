---
layout: default
title: Flavoxate
parent: Prédiction du modèle uniquement (L5)
nav_order: 328
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "FLAVOXATE"
predicted_indications: ["attention deficit hyperactivity disorder, inattentive type", "irritable bowel syndrome", "specific developmental disorder", "attention deficit-hyperactivity disorder", "cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "peptic ulcer disease"]
description: "Flavoxate : nouvelle indication prédite, Attention deficit hyperactivity disorder, inattentive type (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Flavoxate
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Flavoxate: Attention deficit hyperactivity disorder, inattentive type
{: .text-alpha }

## Résumé en Une Phrase

Le flavoxate est un relaxant des muscles lisses connu pour son usage en urologie (urgences mictionnelles). L'indication d'origine figurant dans l'AMM française n'est pas renseignée dans les données compilées.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome de l'intestin irritable** (prédiction la plus cohérente sur le plan mécanistique parmi les 8 candidates), mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Attention deficit hyperactivity disorder, inattentive type |
| Score de Prédiction TxGNN | 0.9975 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

> Remarque : le titre du rapport retient le syndrome de l'intestin irritable, car c'est la prédiction la plus cohérente sur le plan mécanistique. La prédiction de rang 1 (TDAH, forme inattentive) n'a aucun lien mécanistique établi avec le flavoxate.

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Flavoxate (traduction non officielle) : « Le chlorhydrate de flavoxate s'oppose aux spasmes des muscles lisses des voies urinaires et exerce son effet directement sur le muscle. Dans une étude unique menée chez 11 sujets sains de sexe masculin, le délai d'apparition de l'action était de 55 minutes. » Texte original en anglais : "Flavoxate hydrochloride counteracts smooth muscle spasm of the urinary tract and exerts its effect directly on the muscle. In a single study of 11 normal male subjects, the time to onset of action was 55 minutes." ([DailyMed: flavoxate hydrochloride prescribing information, PuraCap Laboratories LLC dba Blu Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6a06eda-2480-4c0d-8d1e-9e3e89d3ee88), version du 2025-12-11 ; consulté le 2026-11-19). D'après les informations connues, le flavoxate est un relaxant des muscles lisses à propriétés antimuscariniques, inhibitrices des phosphodiestérases et antagonistes calciques, utilisé dans les urgences mictionnelles.

Pour le **syndrome de l'intestin irritable**, le raisonnement est plausible : la relaxation spasmolytique et antimuscarinique du muscle lisse est la base de l'usage d'agents apparentés (hyoscine, dicyclomine) dans cette pathologie. Il s'agit toutefois d'une hypothèse, sans aucune donnée clinique propre au flavoxate.

Les autres prédictions sont nettement plus fragiles :
- **TDAH (deux formes) et trouble spécifique du développement** : aucun lien mécanistique établi ; le score provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Toute pertinence neurologique serait spéculative.
- **Vessie neurogène** : mécanisme plausible (effet sur le détrusor), mais le terme est marqué comme obsolète dans l'ontologie et devrait être remplacé par un terme actuel (ex. hyperactivité neurogène du détrusor).
- **Ulcère peptique** : un rationnel de classe existe (antimuscariniques utilisés autrefois en appoint), mais ils ont été supplantés par les IPP et l'éradication d'*H. pylori*.
- **Gastroduodénite** : lien faible ; l'action antispasmodique ne traite pas l'inflammation ni la composante acide.
- **Syndrome de la queue de cheval** : lien indirect ; urgence neurochirurgicale, le flavoxate ne pourrait agir que sur les symptômes vésicaux secondaires.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63383409 | URISPAS 200 mg, comprimé pelliculé | Comprimé pelliculé | BOUCHARA-RECORDATI | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-flavoxate-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de URISPAS 200 mg, comprimé pelliculé (code CIS 63383409), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> URISPAS est indiqué dans l’impériosité urinaire chez la femme avec ou sans fuite, exclusivement en cas de vessie instable, à l'exclusion des incontinences d'effort.

Source : [URISPAS 200 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63383409/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63383409 ; date d'AMM : 1981-04-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-flavoxate-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie, et non texte de notice) : glaucome à angle fermé, sténose du pylore, iléus paralytique, occlusion intestinale, myopathie viscérale familiale, ulcère peptique actif, obstruction des voies urinaires.
  - À noter : l'ulcère peptique actif figure parmi ces contre-indications, ce qui va à l'encontre de la prédiction « ulcère peptique ».
- **Interactions médicamenteuses** : 74 interactions identifiées.
  - **Majeures** : chlorure de potassium, citrate de potassium.
  - **Modérées** (extraits) : hyoscyamine, atropine, scopolamine, glycopyrronium, clidinium, dicyclomine, trospium, propanthéline (effets anticholinergiques cumulés), lopéramide, morphine, métoclopramide, prucalopride, éluxadoline, dronabinol, nabilone.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Toutes les prédictions reposent uniquement sur le modèle (niveau L5), sans essai ni publication.
- Le syndrome de l'intestin irritable est l'hypothèse la plus cohérente, mais elle reste à confirmer. Les prédictions neuropsychiatriques (TDAH) ne sont pas étayées.

<!-- review:begin fr-lic-20261106-flavoxate-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Toutes les prédictions reposent uniquement sur le modèle (niveau L5), sans essai ni publication. De plus, l'AMM française est annulée et son indication d'origine n'est pas documentée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-flavoxate-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice ANSM (mises en garde et contre-indications), actuellement bloquante pour le criblage de sécurité
- Données sur le mécanisme d'action (via DrugBank)
- Revue de la littérature et des registres d'essais pour le flavoxate dans le syndrome de l'intestin irritable
- Réévaluation de la sécurité à la lumière des contre-indications (obstruction intestinale, ulcère actif) et des effets anticholinergiques cumulés
- Remplacement du terme obsolète « vessie neurogène » par un terme actuel avant toute évaluation

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et son indication d'origine n'est pas documentée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: flavoxate hydrochloride prescribing information, PuraCap Laboratories LLC dba Blu Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6a06eda-2480-4c0d-8d1e-9e3e89d3ee88) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de URISPAS 200 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [URISPAS 200 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63383409/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

