---
layout: default
title: Neostigmine
parent: Prédiction du modèle uniquement (L5)
nav_order: 531
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "neostigmine"
predicted_indications: ["autoimmune disease of peripheral nervous system", "disease of receptor activity", "hypersplenism (disease)", "atypical hemolytic-uremic syndrome with B factor anomaly", "bronchitis", "fetal akinesia deformation sequence", "myasthenia, congenital, refractory to acetylcholinesterase inhibitors"]
description: "Neostigmine : nouvelle indication prédite, Autoimmune disease of peripheral nervous system (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Neostigmine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Neostigmine: Autoimmune disease of peripheral nervous system
{: .text-alpha }

## Résumé en Une Phrase

La néostigmine est un inhibiteur réversible de l'acétylcholinestérase, initialement utilisé pour traiter la myasthénie grave et les maladies de la jonction neuromusculaire.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **myasthénie grave avec hyperplasie du thymus**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette indication précise.
Il s'agit donc d'une prédiction fondée uniquement sur le modèle, plus proche d'un sous-type d'une indication existante que d'un véritable repositionnement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Autoimmune disease of peripheral nervous system |
| Score de Prédiction TxGNN | 0.9997 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Neostigmine (traduction non officielle) : « Le méthylsulfate de néostigmine est un inhibiteur compétitif de la cholinestérase. En réduisant la dégradation de l'acétylcholine, le méthylsulfate de néostigmine induit une augmentation de l'acétylcholine dans la fente synaptique, laquelle entre en compétition pour le même site de liaison que les curares non dépolarisants, et lève le bloc neuromusculaire. » Texte original en anglais : "Neostigmine methylsulfate is a competitive cholinesterase inhibitor. By reducing the breakdown of acetylcholine, neostigmine methylsulfate induces an increase in acetylcholine in the synaptic cleft which competes for the same binding site as nondepolarizing neuromuscular blocking agents, and reverses the neuromuscular blockade." ([DailyMed: neostigmine prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=95fb1b3d-be9a-fdb4-e053-2a95a90a5e90), version du 2023-05-15 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques établies, la néostigmine inhibe l'acétylcholinestérase, ce qui augmente l'acétylcholine disponible au niveau de la jonction neuromusculaire. Cela compense en partie la réduction des récepteurs fonctionnels observée dans la myasthénie grave.

L'hyperplasie du thymus est un sous-type fréquent de myasthénie grave. Le mécanisme symptomatique est donc le même que pour l'indication d'origine, et la prédiction est cohérente avec ce mécanisme.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour cette indication.

*Pour information, parmi les autres indications prédites, la littérature disponible reste très majoritairement mécanistique, animale ou composée de cas isolés (par exemple, une revue sur les présentations inhabituelles de la myasthénie grave pour la forme des ceintures, PMID 27854225). Aucune ne fournit de données d'efficacité contrôlées propres à la néostigmine.*

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61601542 | PROSTIGMINE 0,5 mg/1 ml, solution injectable | Solution injectable | VIATRIS MEDICAL | Active |
| 62036900 | NEOSTIGMINE RENAUDIN 5 mg/5 mL, solution injectable | Solution injectable | LABORATOIRE RENAUDIN | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-neostigmine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PROSTIGMINE 0,5 mg/1 ml, solution injectable (code CIS 61601542), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Myasthénie,
> · Test à la prostigmine pour le diagnostic de la myasthénie,
> · Décurarisation post-opératoire (après curarisation par curares non dépolarisant).

Source : [PROSTIGMINE 0,5 mg/1 ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61601542/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61601542 ; date d'AMM : 1998-03-04 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-neostigmine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : épilepsie, ulcère gastroduodénal, asthme (y compris intrinsèque et allergique), arrêt cardiaque soudain, maladie de la conduction cardiaque, péritonite, hyperthyroïdie (maladie de Basedow, thyrotoxicose), obstruction des voies urinaires, maladie de Hirschsprung et syndromes apparentés (dont le syndrome de Mowat-Wilson).
- **Interactions médicamenteuses** : 47 interactions recensées. Parmi celles qui sont listées, une est de niveau **majeur** (bupropion). Les autres sont de niveau modéré, notamment :
  - les corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide) ;
  - les anticholinergiques (atropine, hyoscyamine, glycopyrronium, dicyclomine, trospium, méthscopolamine, clidinium, mépenzolate) ;
  - les aminosides (néomycine, kanamycine, paromomycine) ;
  - certains agents de préparation colique (acide picosulfurique, polyéthylène glycol, sulfate de sodium).
- **Points de vigilance liés aux autres prédictions** : l'inhibition de la cholinestérase est mécanistiquement défavorable dans la bronchite (augmentation des sécrétions et bronchoconstriction). Elle est aussi potentiellement nocive dans certains syndromes myasthéniques congénitaux.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication spécifiques au sous-type. Elle concerne une indication déjà couverte par l'usage existant de la néostigmine.
- Les données de sécurité de la notice sont absentes (lacune bloquante pour la sélection de sécurité).

<!-- review:begin fr-lic-20261106-neostigmine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'unique AMM française est annulée et les données de sécurité de la notice sont absentes (lacune bloquante pour la sélection de sécurité). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-neostigmine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications officielles).
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Vérifier si la myasthénie grave avec hyperplasie du thymus constitue réellement une nouvelle indication ou un simple sous-type de l'indication existante.
- Clarifier la situation réglementaire actuelle.
- Pour la suite de l'évaluation, les autres candidats ayant un niveau de preuve plus avancé (par exemple la myasthénie néonatale, L4, au stade « question de recherche ») nécessiteraient une évaluation dédiée de la posologie et de la sécurité chez le nouveau-né.
- Ne pas poursuivre les prédictions jugées probablement fausses (par exemple la myasthénie congénitale réfractaire aux inhibiteurs de l'acétylcholinestérase, l'hypersplénisme, le syndrome hémolytique et urémique atypique).

<!-- review:begin fr-lic-20261106-neostigmine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire actuelle (AMM annulée, disponibilité d'autres présentations). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-neostigmine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'unique AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée, disponibilité d'autres présentations) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: neostigmine prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=95fb1b3d-be9a-fdb4-e053-2a95a90a5e90) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PROSTIGMINE 0,5 mg/1 ml, solution injectable est citée | Section sourcée ajoutée | [PROSTIGMINE 0,5 mg/1 ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61601542/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

