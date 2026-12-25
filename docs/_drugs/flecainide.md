---
layout: default
title: Flecainide
parent: Preuves élevées (L1-L2)
nav_order: 329
evidence_level: L2
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "flecainide"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "ABri amyloidosis", "sarcoglycanopathy", "Wildervanck syndrome", "macrocephaly, dysmorphic facies, and psychomotor retardation", "duodenal obstruction", "cerebrovascular disorder", "nephrogenic syndrome of inappropriate antidiuresis"]
description: "Flecainide : nouvelle indication prédite, Accident vasculaire cérébral (stroke disorder) (niveau de preuve L2). En France, AMM dans la BDPM : au moins 20"
---

# Flecainide
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **9** 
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

## Flecainide: Accident vasculaire cérébral (stroke disorder)
{: .text-alpha }

## Résumé en Une Phrase

La flécaïnide est un antiarythmique de classe 1C, initialement utilisé pour le traitement de la fibrillation atriale.
Le modèle TxGNN prédit qu'elle pourrait être utile pour l'**accident vasculaire cérébral (AVC)**, mais le lien est indirect : **1 essai clinique de Phase 3** (dont le critère principal est l'arythmie, et non l'AVC) et une littérature surtout centrée sur la fibrillation atriale soutiennent actuellement cette piste.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Accident vasculaire cérébral (stroke disorder) |
| Score de Prédiction TxGNN | 0.9991 |
| Niveau de Preuve | L2 (plafonné : essai de Phase 3 sans résultats, critère de substitution) |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Flecainide (traduction non officielle) : « Le flécaïnide possède une activité anesthésique locale et appartient au groupe des antiarythmiques stabilisants de membrane (classe 1) ; il présente des effets électrophysiologiques caractéristiques de la classe IC des antiarythmiques. Électrophysiologie Chez l'homme, le flécaïnide entraîne une diminution dose-dépendante de la conduction intracardiaque dans toutes les parties du cœur, l'effet le plus marqué s'exerçant sur le système His-Purkinje (conduction H-V). » Texte original en anglais : "Flecainide has local anesthetic activity and belongs to the membrane stabilizing (Class 1) group of antiarrhythmic agents; it has electrophysiologic effects characteristic of the IC class of antiarrhythmics. Electrophysiology In man, flecainide produces a dose-related decrease in intracardiac conduction in all parts of the heart with the greatest effect on the His-Purkinje system (H-V conduction)." ([DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4), version du 2026-06-11 ; consulté le 2026-11-19). Sur la base des informations connues, la flécaïnide est un bloqueur des canaux sodiques de classe 1C, utilisé pour le contrôle du rythme dans la fibrillation atriale, et son efficacité sur cette arythmie est documentée.

Le lien avec l'AVC passe par un mécanisme indirect : en réduisant la charge en fibrillation atriale, un traitement de contrôle du rythme pourrait diminuer le risque d'AVC cardio-embolique. L'essai de Phase 3 NCT05213104 teste la flécaïnide pour prévenir l'arythmie atriale après fermeture d'un foramen ovale perméable (FOP), une intervention réalisée en prévention secondaire de l'AVC cryptogénique.

Il faut toutefois rester prudent : la flécaïnide n'a pas démontré qu'elle prévenait elle-même les événements cérébrovasculaires. Elle est par ailleurs contre-indiquée en cas de cardiopathie structurelle, fréquente dans les populations à risque d'AVC. Les autres prédictions (syndrome du sinus malade, amylose ABri, sarcoglycanopathie, etc.) ne reposent sur aucune donnée clinique et certaines sont mécanistiquement discutables, voire potentiellement dangereuses.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT05213104](https://clinicaltrials.gov/study/NCT05213104) | Phase 3 | Actif, non en recrutement (fin prévue : 09/2026) | 186 | Flécaïnide pour réduire le risque d'arythmie ou de tachycardie atriale après fermeture du FOP. Le critère principal est l'arythmie, pas la récidive d'AVC ; résultats non encore disponibles. |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [38702961](https://pubmed.ncbi.nlm.nih.gov/38702961/) | 2024 | ECR (analyse secondaire) | Europace | EAST-AFNET 4 : sécurité et efficacité à long terme des bloqueurs des canaux sodiques (flécaïnide, propafénone) pour le contrôle précoce du rythme |
| [25820938](https://pubmed.ncbi.nlm.nih.gov/25820938/) | 2015 | Revue systématique / méta-analyse | Cochrane Database Syst Rev | Antiarythmiques pour le maintien du rythme sinusal après cardioversion de la fibrillation atriale |
| [38551548](https://pubmed.ncbi.nlm.nih.gov/38551548/) | 2024 | Revue / méta-analyse | JACC Clin Electrophysiol | Antiarythmiques de classe 1C pour la suppression des ESV dans la cardiomyopathie non ischémique |
| [41152878](https://pubmed.ncbi.nlm.nih.gov/41152878/) | 2025 | Cohorte | BMC Medicine | Utilisation concomitante d'anticoagulants oraux directs et d'antiarythmiques en interaction, risque d'AVC et de saignement dans la FA non valvulaire |
| [41954064](https://pubmed.ncbi.nlm.nih.gov/41954064/) | 2026 | Cohorte | J Am Heart Assoc | Résultats à long terme des antiarythmiques de classe 1C dans la fibrillation atriale |
| [8729366](https://pubmed.ncbi.nlm.nih.gov/8729366/) | 1995 | Étude électrophysiologique | Arch Mal Coeur Vaiss | Vulnérabilité atriale chez 38 patients avec AVC ischémique inexpliqué et effets de la flécaïnide intraveineuse |
| [25430048](https://pubmed.ncbi.nlm.nih.gov/25430048/) | 2014 | Revue | BMJ Clin Evid | Fibrillation atriale aiguë, qui augmente le risque d'AVC et d'insuffisance cardiaque |
| [27884575](https://pubmed.ncbi.nlm.nih.gov/27884575/) | 2017 | Cas clinique | J Emerg Med | Aspect de Brugada provoqué par un surdosage en flécaïnide |

---

## Informations de Marché en France

Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous ; aucun texte d'indication approuvée n'est disponible.

<!-- review:begin fr-lic-20261201s-flecainide-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « 20 AMM valides sont recensées ; aucun texte d'indication approuvée n'est disponible. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-flecainide-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61126992 | FLECAINIDE BIOGARAN 100 mg, comprimé sécable | Comprimé sécable | BIOGARAN | Active |
| 69087107 | FLECAINIDE ARROW LAB 100 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 61264178 | FLECAINE 100 mg, comprimé sécable | Comprimé sécable | VIATRIS MEDICAL | Active |
| 62949651 | FLECAINIDE BIOGARAN LP 200 mg, gélule à libération prolongée | Gélule à libération prolongée | BIOGARAN | Active |
| 64631754 | FLECAINIDE BIOGARAN LP 100 mg, gélule à libération prolongée | Gélule à libération prolongée | BIOGARAN | Active |
| 62015977 | FLECAINIDE BIOGARAN LP 50 mg, gélule à libération prolongée | Gélule à libération prolongée | BIOGARAN | Active |
| 62512769 | FLECAINIDE TEVA LP 150 mg, gélule à libération prolongée | Gélule à libération prolongée | TEVA SANTE | Active |
| 69961371 | FLECAINIDE TEVA LP 100 mg, gélule à libération prolongée | Gélule à libération prolongée | TEVA SANTE | Active |
| 64197133 | FLECAINIDE VIATRIS 100 mg, comprimé sécable | Comprimé sécable | VIATRIS SANTE | Active |
| 69487126 | FLECAINE 10 mg/ml, solution injectable | Solution injectable | VIATRIS MEDICAL | Active |
| 64645960 | FLECAÏNE L.P. 100 mg, gélule à libération prolongée | Gélule à libération prolongée | VIATRIS MEDICAL | Active |
| 69989424 | FLECAÏNE L.P. 150 mg, gélule à libération prolongée | Gélule à libération prolongée | VIATRIS MEDICAL | Active |
| 65116508 | FLECAINIDE ZENTIVA LP 200 mg, gélule à libération prolongée | Gélule à libération prolongée | ZENTIVA FRANCE | Active |
| 60856668 | FLECAINIDE TEVA LP 200 mg, gélule à libération prolongée | Gélule à libération prolongée | TEVA SANTE | Active |
| 65290658 | FLECAINIDE ZENTIVA LP 50 mg, gélule à libération prolongée | Gélule à libération prolongée | ZENTIVA FRANCE | Active |
| 65017848 | FLECAÏNE L.P. 200 mg, gélule à libération prolongée | Gélule à libération prolongée | VIATRIS MEDICAL | Active |
| 68256579 | FLECAÏNE L.P. 50 mg, gélule à libération prolongée | Gélule à libération prolongée | VIATRIS MEDICAL | Active |
| 60356613 | FLECAINIDE ZENTIVA LP 100 mg, gélule à libération prolongée | Gélule à libération prolongée | ZENTIVA FRANCE | Active |
| 67352838 | FLECAINIDE VIATRIS LP 100 mg, gélule à libération prolongée | Gélule à libération prolongée | VIATRIS SANTE | Active |
| 69292959 | FLECAINIDE ZENTIVA LP 150 mg, gélule à libération prolongée | Gélule à libération prolongée | ZENTIVA FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-flecainide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FLECAINIDE ZENTIVA LP 100 mg, gélule à libération prolongée (code CIS 60356613), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement et prévention des récidives des troubles du rythme ventriculaires documentés, symptomatiques et invalidants, en l'absence confirmée d'altération de la fonction ventriculaire gauche et/ou de coronaropathie avérée. Il convient d'initier le traitement avec des posologies faibles et de pratiquer des contrôles ECG.

Source : [FLECAINIDE ZENTIVA LP 100 mg, gélule à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60356613/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60356613 ; date d'AMM : 2013-10-07 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-flecainide-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie rénale, maladie hépatique, maladie de la vésicule biliaire, carence en potassium, infarctus du myocarde, thrombose coronaire, hémoglobinopathie, bloc auriculo-ventriculaire, syndrome du sinus malade (y compris forme familiale), pyourétère.
- **Signaux de sécurité décrits dans la littérature** : effet proarythmique, notamment en cas de cardiopathie structurelle ou d'ischémie ; aspect de Brugada en cas de surdosage.
- **Interactions médicamenteuses** : 215 interactions recensées. Parmi les principales :
  - **Majeures** : dolasétron, éliglustat.
  - **Modérées** : famotidine, cimétidine, clarithromycine, lévofloxacine, bupropion, lopéramide, palonosétron, trospium, lorcasérine et plusieurs laxatifs/préparations intestinales (bisacodyl, lactulose, lactitol, macrogol, picosulfate, sulfate de sodium).
  - **Mineures** : acide ascorbique, citrate de potassium, métronidazole.

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être consultées ; veuillez vous référer à la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le lien avec l'AVC est indirect : le seul essai de Phase 3 porte sur l'arythmie après fermeture de FOP, sans résultats disponibles, et aucune preuve ne montre que la flécaïnide prévient l'AVC. Le profil de risque (cardiopathie structurelle fréquente chez les patients à risque d'AVC, 215 interactions) justifie d'attendre avant d'aller plus loin.

<!-- review:begin fr-lic-20261201p-flecainide-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « 215 interactions) et l'absence d'AMM valide en France justifient d'attendre » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-flecainide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les résultats de l'essai NCT05213104 (fin prévue en septembre 2026) et, idéalement, un essai avec un critère principal d'AVC ou d'événement cérébrovasculaire.
- Les mises en garde et contre-indications officielles de la notice (ANSM).
- Les données sur le mécanisme d'action (DrugBank).
- La clarification du statut réglementaire en France.
- Un plan de surveillance de la sécurité cardiaque et un dépistage des cardiopathies structurelles avant toute utilisation.

<!-- review:begin fr-lic-20261201s-flecainide-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « La clarification du statut réglementaire en France (médicament commercialisé, 20 AMM valides). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-flecainide-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: flecainide acetate prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee9595d5-08a1-4529-9215-ddc3c7f929c4) |
| 2026-12-01 | « 20 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | prémisse « 20 AMM valides » retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « absence d'AMM valide en France » retiré de la justification (décision inchangée) | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FLECAINIDE ZENTIVA LP 100 mg, gélule à libération prolongée est citée | Section sourcée ajoutée | [FLECAINIDE ZENTIVA LP 100 mg, gélule à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60356613/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

