---
layout: default
title: Methocarbamol
parent: Prédiction du modèle uniquement (L5)
nav_order: 486
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Methocarbamol : nouvelle indication prédite, Syndrome de la queue de cheval (niveau de preuve L5). Indication d'origine : Non précisée dans les données d'AMM compilées (texte d'indication vid…"
monitor_inn: "methocarbamol"
predicted_indications: ["cauda equina syndrome", "irritable bowel syndrome", "panuveitis (disease)", "anaphylaxis", "iris disease", "uveitis", "ventricular tachycardia", "food-dependent exercise-induced anaphylaxis", "conjunctivitis", "obsolete bundle branch block"]
---

# Methocarbamol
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

## Méthocarbamol : D'un myorelaxant central au syndrome de la queue de cheval
{: .text-alpha }

## Résumé en Une Phrase

Le méthocarbamol est un myorelaxant à action centrale, utilisé classiquement pour soulager les spasmes musculaires douloureux. Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome de la queue de cheval**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non précisée dans les données d'AMM compilées (texte d'indication vide) |
| Nouvelle Indication Prédite | Syndrome de la queue de cheval |
| Score de Prédiction TxGNN | 0,9998 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 4) |
| Nombre d'AMM | 4 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Methocarbamol (traduction non officielle) : « Le mécanisme d'action du méthocarbamol chez l'homme n'a pas été établi, mais pourrait être dû à une dépression générale du SNC. Il n'a aucune action directe sur le mécanisme contractile du muscle strié, sur la plaque motrice ou sur la fibre nerveuse. » Texte original en anglais : "The mechanism of action of methocarbamol in humans has not been established, but may be due to general CNS depression. It has no direct action on the contractile mechanism of striated muscle, the motor end plate or the nerve fiber." ([DailyMed: Methocarbamol Tablets, Usp, 500 Mg (methocarbamol) prescribing information, Marlex Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2e38ac9-1cf3-14ca-e053-2a95a90a8522), version du 2026-11-06 ; consulté le 2026-11-19). Sur la base des informations connues, le méthocarbamol est un myorelaxant à action centrale dont le mécanisme exact reste mal défini ; on lui attribue une action par dépression du système nerveux central.

Le lien avec le syndrome de la queue de cheval est très spéculatif. Il s'agit d'une urgence neurologique compressive qui nécessite une décompression chirurgicale. Au mieux, la myorelaxation pourrait soulager de façon symptomatique les spasmes dorsaux associés, sans agir sur la cause de la maladie. Le score élevé du modèle ne repose sur aucune donnée clinique.

Les autres prédictions du modèle (syndrome de l'intestin irritable, panuvéite, anaphylaxie, uvéite, etc.) sont également sans soutien clinique. Pour l'anaphylaxie, les deux publications retrouvées ne soutiennent pas un usage thérapeutique : elles traitent de la prise en charge générale des piqûres d'arthropodes et du profil d'effets indésirables des myorelaxants centraux.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour le syndrome de la queue de cheval.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60665015 | METHOCARBAMOL ARROW 500 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 67212035 | LUMIRELAX 500 mg, comprimé | Comprimé | LABORATOIRES JUVISE PHARMACEUTICALS | Active |
| 63342106 | METHOCARBAMOL BIOGARAN 500 mg, comprimé | Comprimé | BIOGARAN | Active |
| 60845223 | LUMIRELAX 10 %, crème | Crème | LABORATOIRES JUVISE PHARMACEUTICALS | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-methocarbamol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de METHOCARBAMOL ARROW 500 mg, comprimé pelliculé (code CIS 60665015), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> METHOCARBAMOL ARROW est indiqué chez l’adulte et l’enfant de plus de 15 ans dans le traitement des contractures musculaires douloureuses lorsque la réponse aux traitements non médicamenteux et médicamenteux de première intention s’avère insuffisante.

Source : [METHOCARBAMOL ARROW 500 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60665015/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60665015 ; date d'AMM : 2023-05-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-methocarbamol-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie du graphe PrimeKG, et non texte de la notice) : épilepsie, maladie rénale, maladie hépatique, maladie de la vésicule biliaire, thrombocytopénie, purpura thrombopénique, ulcère gastroduodénal (y compris actif), gastrite, goutte, abus/dépendance aux substances, hémophilie, anémie (y compris macrocytaire), déficit congénital en prothrombine, maladie hémorragique par carence en vitamine K, maladie de von Willebrand, polype nasal, syndrome de Reye, maladie d'Alzheimer, maladie de Pick, dégénérescence cérébelleuse.
- **Interactions médicamenteuses** : 126 interactions recensées. Les principales, de niveau majeur, concernent la morphine (y compris sa forme liposomale). Des interactions de niveau modéré sont signalées avec le dronabinol, la nabilone, le métoclopramide, l'opium et la sibutramine ; ces associations relèvent d'une addition d'effets sédatifs centraux.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, avec un mécanisme plausible très faible. Par ailleurs, le médicament est commercialisé en France, avec des AMM valides (statut des AMM : voir l'Aperçu rapide), et la notice de sécurité est manquante, ce qui bloque l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261124-methocarbamol-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « avec 2 AMM valides sur 2, » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-methocarbamol-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice officielle (ANSM) : mises en garde et contre-indications
- Données détaillées sur le mécanisme d'action (par ex. via DrugBank)
- Revue de la littérature ciblée sur le méthocarbamol et les atteintes radiculaires ou spasmes associés à la queue de cheval
- Clarification de l'indication d'origine et de la situation réglementaire
- Si une piste est retenue, étude préclinique ou pilote avant tout essai clinique

<!-- review:begin fr-lic-20261106-methocarbamol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification de l'indication d'origine et de la situation réglementaire (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-methocarbamol-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Methocarbamol Tablets, Usp, 500 Mg (methocarbamol) prescribing information, Marlex Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2e38ac9-1cf3-14ca-e053-2a95a90a8522) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de METHOCARBAMOL ARROW 500 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [METHOCARBAMOL ARROW 500 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60665015/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

