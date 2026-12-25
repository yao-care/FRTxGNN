---
layout: default
title: Atropine
parent: Preuves modérées (L3-L4)
nav_order: 81
evidence_level: L4
indication_count: 2
last_modified_at: 2026-12-25
description: "Atropine : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L4). Indication d'origine : Non renseignée dans les AMM disponibles"
monitor_inn: "ATROPINE"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Atropine
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **2** 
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

## Atropine : Du Domaine Anticholinergique (indication d'origine non précisée) à la Migraine
{: .text-alpha }

## Résumé en Une Phrase

L'atropine est un antagoniste muscarinique non sélectif ; les données compilées pour ce rapport ne précisent pas son indication d'origine dans les AMM françaises.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **migraine** (*migraine disorder*), avec **0 essai clinique** et **11 publications** (surtout précliniques, revues et cas cliniques) sans aucune étude directe chez des patients migraineux.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les AMM disponibles |
| Nouvelle Indication Prédite | Migraine (*migraine disorder*) |
| Score de Prédiction TxGNN | 0,9956 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : 18 sur 18) |
| Nombre d'AMM | 18 (valides : 18) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Atropine (traduction non officielle) : « L'atropine bloque de manière compétitive les effets de l'acétylcholine, y compris l'excès d'acétylcholine dû à une intoxication par les organophosphorés, au niveau des récepteurs cholinergiques muscariniques du muscle lisse, du muscle cardiaque et des cellules des glandes sécrétoires, ainsi que dans les ganglions autonomes périphériques et le système nerveux central. » Texte original en anglais : "Atropine competitively blocks the effects of acetylcholine, including excess acetylcholine due to organophosphorus poisoning, at muscarinic cholinergic receptors on smooth muscle, cardiac muscle, secretory gland cells, and in peripheral autonomic ganglia and the central nervous system." ([DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7), version du 2022-09-15 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, l'atropine est un antagoniste non sélectif des récepteurs muscariniques de l'acétylcholine. Son indication d'origine n'est pas documentée ici, car les AMM ne contiennent aucun texte d'indication.

La littérature préclinique relie la signalisation cholinergique à la physiopathologie de la migraine :
- une modulation cholinergique via les mastocytes méningés dans l'inflammation neurogène (modèle de rat) ;
- la stimulation du ganglion sphénopalatin parasympathique, qui provoque une extravasation de protéines plasmatiques dans la dure-mère (rat) ;
- une implication cholinergique centrale dans l'antinociception.

Le blocage muscarinique pourrait donc, en théorie, réduire l'inflammation neurogène d'origine parasympathique. Toutefois, aucune étude ne teste directement l'atropine chez des patients migraineux. Le score élevé de TxGNN (0,9956) reste une prédiction computationnelle.

**Point de vigilance :** pour la sous-forme « migraine avec aura du tronc cérébral » (score 0,9942, niveau L5, Hold), une seule étude sur le néocortex de souris montre que l'activation cholinergique inhibe la dépression corticale envahissante. Un antagoniste muscarinique comme l'atropine pourrait donc ne pas aider, voire s'opposer à ce mécanisme protecteur.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [17186568](https://pubmed.ncbi.nlm.nih.gov/17186568/) | 2007 | Revue | J Appl Toxicol | Pharmacologie de l'anisodamine, dérivé naturel de l'atropine, moins puissant et moins toxique ; aucune donnée d'efficacité dans la migraine |
| [36485173](https://pubmed.ncbi.nlm.nih.gov/36485173/) | 2024 | Préclinique/Revue | Eur J Neurosci | Rôle de la modulation cholinergique via les mastocytes méningés dans l'inflammation neurogène de la migraine (modèle de rat) |
| [2943405](https://pubmed.ncbi.nlm.nih.gov/2943405/) | 1986 | Observation clinique | Cephalalgia | Chez 4 patients atteints d'hémicrânie paroxystique chronique, l'atropine systémique a réduit nettement la sudation, le larmoiement et la sécrétion nasale liés aux crises |
| [9344563](https://pubmed.ncbi.nlm.nih.gov/9344563/) | 1997 | Préclinique (animal) | Exp Neurol | La stimulation du ganglion sphénopalatin parasympathique induit une extravasation plasmatique dans la dure-mère du rat |
| [8930196](https://pubmed.ncbi.nlm.nih.gov/8930196/) | 1996 | Préclinique (animal) | J Pharmacol Exp Ther | Le système cholinergique central participe à l'antinociception induite par le sumatriptan |
| [40590589](https://pubmed.ncbi.nlm.nih.gov/40590589/) | 2024 | Cas clinique | Pain Med Case Rep | Syndrome de la tête tombante après traitement par toxine botulique chez un patient avec migraines chroniques et sclérose en plaques |
| [1786517](https://pubmed.ncbi.nlm.nih.gov/1786517/) | 1991 | Préclinique (in vitro) | Br J Pharmacol | L'ergotamine et la dihydroergotamine sont de puissants agonistes des récepteurs 5-HT1C (plexus choroïde de porcelet) |
| [10193781](https://pubmed.ncbi.nlm.nih.gov/10193781/) | 1999 | Préclinique (in vitro) | Br J Pharmacol | Inhibition de la relaxation induite par la nicotine dans l'artère basilaire de cobaye par certains analgésiques |

Les publications restantes (cas de glaucome et de myopie liés au topiramate, cas de myocarde sidéré) sont d'une pertinence très limitée et ne sont pas détaillées.

<!-- review:begin fr-lic-20261106-atropine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Deux AMM supplémentaires, également annulées, existent (Atropine Alcon 0,5 % et 0,3 %, collyres). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-atropine-1 -->

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63667263 | ATROPINE (SULFATE) LAVOISIER 0,25 mg/1 ml, solution injectable | Solution injectable | LABORATOIRES CHAIX ET DU MARAIS | Active |
| 61397901 | ATROPINE (SULFATE) LAVOISIER 0,50 mg/ml, solution injectable | Solution injectable | LABORATOIRES CHAIX ET DU MARAIS | Active |
| 66063364 | ATROPINE (SULFATE) AGUETTANT 1 mg/mL, solution injectable | Solution injectable | AGUETTANT | Active |
| 69984085 | ATROPINE ALCON 1 POUR CENT, collyre | Collyre | LABORATOIRES ALCON | Active |
| 61883472 | ATROPINE (SULFATE) LAVOISIER 1 mg/ml, solution injectable | Solution injectable | LABORATOIRES CHAIX ET DU MARAIS | Active |
| 60476979 | ATROPINE ALCON 0,5 POUR CENT, collyre | Collyre | LABORATOIRES ALCON | Active |
| 62533756 | ATROPINE ALCON 0,3 POUR CENT, collyre | Collyre | LABORATOIRES ALCON | Active |
| 61001686 | ATROPINE 1 POUR CENT FAURE, collyre en solution en récipient unidose | Collyre en solution | EUROPHTA | Active |
| 61308525 | ATROPINE (SULFATE) AGUETTANT 0,50 mg/1 mL, solution injectable | Solution injectable | AGUETTANT | Active |
| 62626185 | ATROPINE SULFATE RENAUDIN 0,25 mg/mL, solution injectable en ampoule | Solution injectable | LABORATOIRE RENAUDIN | Active |
| 63358772 | ATROPINE SULFATE AGUETTANT 0,1 mg/mL, solution injectable en seringue préremplie | Solution injectable | AGUETTANT | Active |
| 65395919 | ATROPINE SULFATE RENAUDIN 1 mg/mL, solution injectable en ampoule | Solution injectable | LABORATOIRE RENAUDIN | Active |
| 66792973 | ATROPINE (SULFATE) PHARMACIE CENTRALE DES ARMEES 2 mg/mL, solution injectable | Solution injectable | PHARMACIE CENTRALE DES ARMEES- PCA | Active |
| 67839899 | ATROPINE SULFATE RENAUDIN 0,5 mg/mL, solution injectable en ampoule | Solution injectable | LABORATOIRE RENAUDIN | Active |
| 68551234 | ATROPINE SULFATE AGUETTANT 0,2 mg/mL, solution injectable en seringue préremplie | Solution injectable | AGUETTANT | Active |
| 68950386 | ATROPINE SULFATE ACCORD 0,1 mg/mL solution injectable en seringue préremplie | Solution injectable | ACCORD HEALTHCARE FRANCE | Active |
| 69697199 | ATROPINE (SULFATE) AGUETTANT 0,25 mg/mL, solution injectable | Solution injectable | AGUETTANT | Active |
| 68173375 | INEUROPE, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | PHARMACIE CENTRALE DES ARMEES- PCA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-atropine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ATROPINE ALCON 0,5 POUR CENT, collyre (code CIS 60476979), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement des inflammations uvéales :
> o uvéites antérieures (iritis, iridocyclites) et postérieures,
> o réactions uvéales secondaires à une agression ou un traitement chirurgical.
> · Cycloplégie pour réfraction (indispensable chez l'enfant strabique) en particulier en présence d'un strabisme accommodatif.
> · Dans certains cas, utilisation pour réaliser une pénalisation optique dans le traitement de l'amblyopie en particulier unilatérale.

Source : [ATROPINE ALCON 0,5 POUR CENT, collyre — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60476979/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60476979 ; date d'AMM : 1986-06-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-atropine-1 -->

## Considérations de Sécurité

**Interactions médicamenteuses** (100 interactions recensées ; principales ci-dessous) :
- **Modérées** : toxine botulique de type A, fentanyl, chlorphéniramine, acébutolol, dihydrocodéine, codéine, tramadol, acétylcholine, aclidinium, acrivastine, éthanol, alfentanil, galantamine, phényltoloxamine, amantadine, amitriptyline, hyoscyamine, lopéramide.
- **Mineures** : paracétamol, hydrochlorothiazide.

Ces interactions reflètent surtout des effets anticholinergiques additifs et une dépression du système nerveux central. Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur un score computationnel et des données précliniques indirectes, sans essai clinique ni étude chez les patients migraineux.
- Les informations de sécurité officielles sont absentes.
- Pour la migraine avec aura du tronc cérébral, le mécanisme suggère même un possible effet défavorable.

<!-- review:begin fr-lic-20261106-atropine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées et les informations de sécurité officielles sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-atropine-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications de la notice ANSM (bloquant pour le criblage de sécurité).
- Les données détaillées sur le mécanisme d'action (via DrugBank).
- Les indications d'origine de l'atropine.
- Des études précliniques ou cliniques précoces testant directement l'atropine dans la migraine, avec évaluation de la faisabilité de la voie d'administration.
- Une analyse du rapport bénéfice/risque, notamment des effets anticholinergiques systémiques.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Deux AMM supplémentaires, également annulées, existent (Atropine Alcon 0,5 % et 0,3 %, collyres) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « es AMM françaises sont toutes annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ATROPINE ALCON 0,5 POUR CENT, collyre est citée | Section sourcée ajoutée | [ATROPINE ALCON 0,5 POUR CENT, collyre — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60476979/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

