---
layout: default
title: Manidipine
parent: Prédiction du modèle uniquement (L5)
nav_order: 471
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Manidipine : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L5). Indication d'origine : Non renseignée dans les AMM disponibles"
monitor_inn: "MANIDIPINE"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "nephrogenic syndrome of inappropriate antidiuresis", "pulmonary hypertension", "Prinzmetal angina", "kyphoscoliotic heart disease", "benign prostatic hyperplasia (disease)", "atrophoderma vermiculata"]
drugbank_id: DB09238
---

# Manidipine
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

## Manidipine : De l'hypertension (classe des inhibiteurs calciques) à la migraine
{: .text-alpha }

## Résumé en Une Phrase

Manidipine est un inhibiteur calcique de la famille des dihydropyridines, dont l'indication d'origine n'est pas renseignée dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **migraine** (*migraine disorder*), mais **aucun essai clinique** et **aucune publication** ne soutiennent directement cette direction.
La prédiction repose donc uniquement sur le modèle (niveau de preuve L5).

<!-- review:begin fr-lic-20261106-manidipine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Manidipine est un inhibiteur calcique de la famille des dihydropyridines, dont l'indication d'origine n'est pas renseignée dans les données compilées pour ce rapport (les AMM françaises sont toutes annulées et sans texte d'indication). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-manidipine-1 -->

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les AMM disponibles |
| Nouvelle Indication Prédite | Migraine (*migraine disorder*) |
| Score de Prédiction TxGNN | 0,9980 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 18 sur 18) |
| Nombre d'AMM | 18 (valides : 18) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, manidipine fait partie de la classe des inhibiteurs calciques de type dihydropyridine (blocage des canaux calciques de type L et T). Son usage habituel est cardiovasculaire, mais aucune indication d'origine n'est documentée dans les données compilées.

Le lien avec la migraine est plausible par analogie de classe : la modulation des canaux calciques est impliquée dans la physiopathologie de la migraine, et un autre inhibiteur calcique, la flunarizine, est utilisé en prophylaxie. Ce lien est toutefois déduit de la classe et de la prédiction du modèle TxGNN (apprentissage profond), et non de données propres à la manidipine.

Les autres prédictions du modèle sont de plausibilité très variable :
- **Plausibles par la classe** : angor de Prinzmetal (le vasospasme coronarien est traité par inhibiteurs calciques), migraine avec aura du tronc cérébral, hypertension pulmonaire.
- **Spéculatives ou peu plausibles** : hyperplasie bénigne de la prostate, cardiopathie cyphoscoliotique.
- **Sans lien mécanistique identifié** : syndrome néphrogénique d'antidiurèse inappropriée et atrophodermie vermiculée. Les scores viennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises entre maladies proches, non une preuve biologique.

L'angor de Prinzmetal est la piste la plus cohérente mécanistiquement, mais aucune donnée spécifique à la manidipine n'a été fournie.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée à la migraine disponible actuellement.

À titre informatif, trois publications ont été retrouvées pour la prédiction « hypertension pulmonaire » (4ᵉ rang). Aucune ne démontre une efficacité de la manidipine dans cette indication :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [9341290](https://pubmed.ncbi.nlm.nih.gov/9341290/) | 1997 | Rapport de cas (effet indésirable) | Nihon Kyobu Shikkan Gakkai zasshi | Pneumopathie interstitielle induite par la manidipine chez une patiente de 62 ans ; amélioration après arrêt et corticothérapie |
| [11457745](https://pubmed.ncbi.nlm.nih.gov/11457745/) | 2001 | Étude clinique (autre médicament : candésartan) | Circulation | Comparaison des effets du candésartan et des inhibiteurs calciques sur la toux et l'hyperréactivité bronchique chez des hypertendus asthmatiques |
| [8667194](https://pubmed.ncbi.nlm.nih.gov/8667194/) | 1996 | Étude préclinique animale | J Pharmacol Exp Ther | Effets vasculaires régionaux d'une dihydropyridine apparentée (MPC-1304) comparée à la nifédipine et à la manidipine chez le rat |

---

## Informations de Marché en France

Les AMM recensées (tableau ci-dessous) sont des comprimés : des génériques et la spécialité de référence IPERTEN (10 et 20 mg). Aucun texte d'indication approuvée n'est disponible.

<!-- review:begin fr-lic-20261106-manidipine-2 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 16 AMM recensées sont des génériques sous forme de comprimés, toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261106-manidipine-2 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67985231 | MANIDIPINE ZYDUS 20 mg, comprimé | Comprimé | ZYDUS FRANCE | Active |
| 60165857 | MANIDIPINE BIOGARAN 10 mg, comprimé | Comprimé | BIOGARAN | Active |
| 63426700 | MANIDIPINE ZENTIVA 10 mg, comprimé | Comprimé | ZENTIVA FRANCE | Active |
| 67302931 | MANIDIPINE ARROW 10 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 66582900 | MANIDIPINE VIATRIS 10 mg, comprimé | Comprimé | VIATRIS SANTE | Active |
| 69437714 | MANIDIPINE ZENTIVA 20 mg, comprimé | Comprimé | ZENTIVA FRANCE | Active |
| 67828244 | MANIDIPINE EG 20 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 62027794 | MANIDIPINE ZYDUS 10 mg, comprimé | Comprimé | ZYDUS FRANCE | Active |
| 61976243 | MANIDIPINE BIOGARAN 20 mg, comprimé | Comprimé | BIOGARAN | Active |
| 67699283 | MANIDIPINE EG 10 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66192569 | MANIDIPINE TEVA 10 mg, comprimé | Comprimé | TEVA SANTE | Active |
| 61752722 | MANIDIPINE TEVA 20 mg, comprimé | Comprimé | TEVA SANTE | Active |
| 63011444 | MANIDIPINE ARROW 20 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 67120494 | MANIDIPINE SANDOZ 20 mg, comprimé | Comprimé | SANDOZ | Active |
| 62444243 | MANIDIPINE SANDOZ 10 mg, comprimé | Comprimé | SANDOZ | Active |
| 60876845 | MANIDIPINE VIATRIS 20 mg, comprimé | Comprimé | VIATRIS SANTE | Active |
| 60456948 | IPERTEN 10 mg, comprimé | Comprimé | CHIESI | Active |
| 65728537 | IPERTEN 20 mg, comprimé | Comprimé | CHIESI | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-manidipine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MANIDIPINE BIOGARAN 10 mg, comprimé (code CIS 60165857), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Hypertension artérielle essentielle légère à modérée.

Source : [MANIDIPINE BIOGARAN 10 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60165857/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60165857 ; date d'AMM : 2010-06-07 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-manidipine-1 -->

## Considérations de Sécurité

- **Signal pulmonaire** : un cas de pneumopathie interstitielle induite par la manidipine a été rapporté dans la littérature (1997), avec évolution favorable après arrêt du traitement et corticothérapie.

Pour les mises en garde, contre-indications et interactions médicamenteuses, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la migraine repose uniquement sur le modèle (L5), sans essai ni publication. Le médicament dispose d'AMM valides en France (statut des AMM : voir l'Aperçu rapide), mais les données de sécurité sont absentes, ce qui bloque le passage à l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261124-manidipine-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 16 AMM françaises sur 16 sont valides » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-manidipine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice (mises en garde et contre-indications) sur le site de l'ANSM, élément bloquant
- Obtenir les données de mécanisme d'action détaillées (DrugBank)
- Lancer une recherche bibliographique ciblée sur la manidipine dans la migraine, et dans l'angor de Prinzmetal, la piste mécanistiquement la plus cohérente
- Évaluer la compatibilité des voies d'administration et la similarité avec l'indication d'origine (actuellement en attente)

<!-- review:begin fr-lic-20261106-manidipine-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Lancer une recherche bibliographique ciblée sur la manidipine dans la migraine, et dans l'angor de Prinzmetal, la piste mécanistiquement la plus cohérente / Clarifier les raisons de l'annulation des AMM françaises et l'indication d'origine » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-manidipine-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (les AMM françaises sont toutes annulées et sans texte d'indication) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-24 | Supprimé : « toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-11-06 | Supprimé : « Clarifier les raisons de l'annulation des AMM françaises et l'indication d'origine » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MANIDIPINE BIOGARAN 10 mg, comprimé est citée | Section sourcée ajoutée | [MANIDIPINE BIOGARAN 10 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60165857/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

