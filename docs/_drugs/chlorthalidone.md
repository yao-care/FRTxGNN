---
layout: default
title: Chlorthalidone
parent: Prédiction du modèle uniquement (L5)
nav_order: 165
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "chlorthalidone"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease", "acute pulmonary heart disease", "congenital hypotrichosis milia"]
description: "Chlorthalidone : nouvelle indication prédite, Glaucome héréditaire primaire (primary hereditary glaucoma) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Chlorthalidone
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Chlorthalidone: Glaucome héréditaire primaire (primary hereditary glaucoma)
{: .text-alpha }

## Résumé en Une Phrase

La chlortalidone est un diurétique de type thiazidique, initialement utilisé pour traiter l'hypertension artérielle et l'insuffisance cardiaque congestive.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **glaucome héréditaire primaire**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement informatique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Glaucome héréditaire primaire (primary hereditary glaucoma) |
| Score de Prédiction TxGNN | 0.9992 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Chlorthalidone (traduction non officielle) : « La chlortalidone est un diurétique oral à longue durée d'action doté d'une activité antihypertensive. Les effets diurétiques de la chlortalidone et des diurétiques benzothiadiaziniques (thiazidiques) semblent découler de mécanismes similaires, et l'effet maximal de la chlortalidone et des thiazidiques semble être similaire. » Texte original en anglais : "Chlorthalidone is a long-acting oral diuretic with antihypertensive activity. The diuretic effects of chlorthalidone and the benzothiadiazine (thiazide) diuretics appear to arise from similar mechanisms and the maximal effect of chlorthalidone and the thiazides appear to be similar." ([DailyMed: Thalitone (chlorthalidone) prescribing information, Casper Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc5a0299-115b-4e60-bb3f-c75a95c51c15), version du 2026-06-25 ; consulté le 2026-11-19). Sur la base des informations connues, la chlortalidone est un diurétique de type thiazidique, dont l'efficacité dans l'hypertension et l'insuffisance cardiaque est établie. Elle agit en réduisant le volume plasmatique et la pression artérielle.

Un lien théorique avec le glaucome pourrait passer par des modifications de l'équilibre hydro-électrolytique ou par une inhibition de l'anhydrase carbonique (décrite pour la chlortalidone), qui pourrait abaisser la pression intraoculaire. Cette hypothèse reste toutefois spéculative et n'est étayée par aucune donnée fournie.

Le glaucome héréditaire primaire est un trouble structurel ou développemental de l'évacuation de l'humeur aqueuse. Un diurétique systémique est peu susceptible d'en traiter la cause, et les traitements topiques établis sont bien plus ciblés. Le score élevé du modèle reflète vraisemblablement une prédiction informatique plutôt qu'une preuve biologique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62980497 | TENORETIC 50 mg/12,5 mg, comprimé pelliculé | Comprimé pelliculé | ATNAHS PHARMA NETHERLANDS (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : insuffisance hépatique, maladie rénale, anurie, épilepsie, troubles anxieux, pancréatite, ulcère gastroduodénal, lupus érythémateux systémique, asthme, carence en potassium, goutte et hyperuricémie, hypercalcémie, néphrocalcinose, psoriasis, infarctus du myocarde, diabète de type 2, arrêt cardiaque soudain, entre autres.
- **Interactions médicamenteuses** : 210 interactions recensées. Parmi celles listées :
  - **Majeures** : cisapride, dolasétron.
  - **Modérées** : acarbose, metformine, alogliptine, albiglutide (antidiabétiques) ; hydrocortisone, dexaméthasone, triamcinoline, béclométasone (corticoïdes) ; oméprazole, rabéprazole ; amphotéricine B ; bupropion ; morphine ; cholécalciférol.
  - **Mineures** : doxycycline, hyoscyamine, atropine.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le soutien se limite à un score de prédiction informatique, sans essai ni publication. Le mécanisme est spéculatif.
- Les autres indications prédites ne sont pas plus solides : la plupart sont également au niveau L5. Seule la cardiopathie pulmonaire chronique atteint le niveau L4, avec un rapport de 1967 peu fiable.

<!-- review:begin fr-lic-20261106-chlorthalidone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le mécanisme est spéculatif et l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-chlorthalidone-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice officielle de l'ANSM (mises en garde et contre-indications), actuellement manquante et bloquante pour le filtrage de sécurité
- Données détaillées sur le mécanisme d'action (MOA)
- Études précliniques ou cliniques sur l'effet de la chlortalidone sur la pression intraoculaire
- Hypothèse mécanistique claire pour le glaucome héréditaire, qui est une maladie structurelle
- Évaluation de la voie d'administration et de la compatibilité avec une formulation adaptée

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Thalitone (chlorthalidone) prescribing information, Casper Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc5a0299-115b-4e60-bb3f-c75a95c51c15) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

