---
layout: default
title: Clonidine
parent: Prédiction du modèle uniquement (L5)
nav_order: 188
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "CLONIDINE"
predicted_indications: ["faciodigitogenital syndrome", "specific developmental disorder", "chondromyxoid fibroma", "trichotillomania", "Tourette syndrome", "obesity disorder", "hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "migraine disorder", "manic bipolar affective disorder"]
description: "Clonidine : nouvelle indication prédite, Faciodigitogenital syndrome (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Clonidine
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

## Clonidine: Faciodigitogenital syndrome
{: .text-alpha }

## Résumé en Une Phrase

La clonidine est un agoniste alpha-2 adrénergique à action centrale, initialement utilisé dans le traitement de l'hypertension artérielle, du glaucome à angle ouvert et du trouble déficit de l'attention avec hyperactivité (TDAH).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **syndrome de Gilles de la Tourette**, avec **2 essais cliniques** (de phase 4, de petite taille) et **19 publications** soutenant actuellement cette direction.
Cette indication correspond toutefois davantage à un usage déjà établi dans les recommandations qu'à un repositionnement réellement nouveau.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Faciodigitogenital syndrome |
| Score de Prédiction TxGNN | 1.0000 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Proceed with Guardrails |

> Remarque : les prédictions classées aux rangs 1 à 4 (syndrome facio-digito-génital, trouble spécifique du développement, fibrome chondromyxoïde, trichotillomanie) ont des scores TxGNN plus élevés mais des preuves nulles ou très faibles (L4-L5). Le syndrome de Gilles de la Tourette, bien que classé 5e par score, est la prédiction la mieux étayée par les données ; il a donc été retenu comme indication principale de ce rapport.

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Clonidine (traduction non officielle) : « La clonidine stimule les récepteurs alpha-adrénergiques du tronc cérébral. Cette action entraîne une réduction du flux sympathique issu du système nerveux central ainsi qu'une diminution des résistances périphériques, des résistances vasculaires rénales, de la fréquence cardiaque et de la pression artérielle. » Texte original en anglais : "Clonidine stimulates alpha-adrenoreceptors in the brain stem. This action results in reduced sympathetic outflow from the central nervous system and in decreases in peripheral resistance, renal vascular resistance, heart rate, and blood pressure." ([DailyMed: Qlonilik (clonidine hydrochloride) prescribing information, CMP Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=826de1dc-378e-4c90-86d1-e33f7a4248cd), version du 2026-08-12 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, la clonidine est un agoniste des récepteurs alpha-2 adrénergiques : elle réduit l'activité noradrénergique centrale et la décharge sympathique, ce qui explique son effet antihypertenseur.

Ce même mécanisme est pertinent dans les tics : la réduction de la transmission noradrénergique module les circuits cortico-striato-thalamo-corticaux impliqués dans le syndrome de Gilles de la Tourette. La clonidine figure comme option dans les lignes directrices européennes de 2022 pour les tics, en particulier en présence d'un TDAH associé.

Les effets observés restent modestes selon les méta-analyses. Cette indication est d'ailleurs plutôt un usage déjà établi qu'un repositionnement inédit.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00152750](https://clinicaltrials.gov/study/NCT00152750) | Phase 4 | Inconnu | 32 | Effet de la clonidine administrée la nuit (amélioration du sommeil) sur l'agressivité diurne d'enfants atteints du syndrome de Gilles de la Tourette avec TDAH associé |
| [NCT00370838](https://clinicaltrials.gov/study/NCT00370838) | Phase 4 | Terminé | 12 | Comparaison du lévétiracétam et de la clonidine sur les tics de l'enfant (essai croisé en double aveugle) ; effectif très faible |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [36528030](https://pubmed.ncbi.nlm.nih.gov/36528030/) | 2023 | Méta-analyse en réseau | Lancet Child Adolesc Health | Comparaison de l'efficacité, de la tolérance et de l'acceptabilité des traitements pharmacologiques chez l'enfant et le jeune adulte |
| [34757514](https://pubmed.ncbi.nlm.nih.gov/34757514/) | 2022 | Recommandations | Eur Child Adolesc Psychiatry | Recommandations européennes (partie III) sur le traitement pharmacologique des tics |
| [38695046](https://pubmed.ncbi.nlm.nih.gov/38695046/) | 2024 | Étude clinique | Psychiatry Investigation | Efficacité et sécurité du patch de clonidine dans le syndrome de Gilles de la Tourette avec TDAH |
| [31061209](https://pubmed.ncbi.nlm.nih.gov/31061209/) | 2019 | Revue systématique | Neurology | Traitement des tics dans le syndrome de Gilles de la Tourette et les tics chroniques |
| [34286606](https://pubmed.ncbi.nlm.nih.gov/34286606/) | 2021 | Revue systématique | J Psychopharmacol | Qualité des preuves des traitements pharmacologiques chez l'enfant et l'adulte |
| [27132945](https://pubmed.ncbi.nlm.nih.gov/27132945/) | 2016 | Revue systématique | J Child Psychol Psychiatry | Traitements du syndrome chez l'enfant et le jeune |
| [23473832](https://pubmed.ncbi.nlm.nih.gov/23473832/) | 2013 | Revue | Eur J Paediatr Neurol | Options pharmacologiques en cas de TDAH associé |
| [89558](https://pubmed.ncbi.nlm.nih.gov/89558/) | 1979 | Rapport clinique précoce | Lancet | De faibles doses de clonidine améliorent l'état de certains enfants non répondeurs à l'halopéridol |
| [6109915](https://pubmed.ncbi.nlm.nih.gov/6109915/) | 1981 | Étude clinique | Lancet | Clonidine dans le syndrome de Gilles de la Tourette |
| [1414629](https://pubmed.ncbi.nlm.nih.gov/1414629/) | 1992 | Étude clinique | Adv Neurol | Clonidine et clonazépam dans le syndrome de Gilles de la Tourette |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64256681 | CATAPRESSAN 0,15 mg/ml, solution injectable | Solution injectable | GLENWOOD GMBH PHARMAZEUTISCHE ERZEUGNISSE | Active |
| 68678872 | CATAPRESSAN 0,15 mg, comprimé sécable | Comprimé sécable | GLENWOOD GMBH PHARMAZEUTISCHE ERZEUGNISSE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-clonidine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CATAPRESSAN 150 microgrammes/1 mL, solution injectable (code CIS 64256681), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Hypertension accompagnée d'une atteinte viscérale menaçant le pronostic vital à très court terme (urgence hypertensive) notamment lors de :
> · HTA maligne (avec rétinopathie hypertensive stade III),
> · encéphalopathie hypertensive,
> · dissection aortique,
> · décompensation ventriculaire gauche avec œdème pulmonaire,
> · certaines pré-éclampsies graves mettant en jeu le pronostic vital maternel, l'utilisation de la clonidine est réservée à la seconde intention dans cette indication.

Source : [CATAPRESSAN 150 microgrammes/1 mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64256681/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 64256681 ; date d'AMM : 1986-12-01 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-clonidine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, ne provenant pas de la notice) : hypotension, infarctus du myocarde et ischémie myocardique, arrêt cardiaque soudain, maladies de la conduction cardiaque, insuffisance hépatique, pancréatite, diabète de type 1 et 2 (dont acidocétose diabétique), lupus érythémateux systémique, troubles anxieux et névrotiques, trouble dysthymique, insuffisance respiratoire, anurie, goutte, troubles de la coagulation, troubles du métabolisme calcique et phosphoré, carence en potassium, hémoglobinopathies, dermatite.
- **Interactions médicamenteuses** : 100 interactions recensées, toutes de niveau modéré parmi les 20 présentées. Principales classes concernées : corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), antidiabétiques (insulines, sulfamides hypoglycémiants, inhibiteurs du SGLT2 tels que canagliflozine, dapagliflozine, empagliflozine), ainsi que bupropion, morphine et dronabinol.
- **Effets indésirables attendus dans les populations pédiatriques et psychiatriques** (d'après les données de la littérature compilées) : sédation, hypotension, bradycardie.

Veuillez consulter la notice pour les mises en garde officielles, car les données issues de la notice de l'ANSM ne sont pas disponibles.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Les lignes directrices européennes et une méta-analyse en réseau soutiennent l'usage de la clonidine dans les tics, notamment avec TDAH associé, mais les deux essais de phase 4 sont petits et aucun essai de phase 3 n'est fourni ; le niveau de preuve est donc plafonné à L3.

<!-- review:begin fr-lic-20261106-clonidine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les lignes directrices européennes et une méta-analyse en réseau soutiennent l'usage de la clonidine dans les tics, notamment avec TDAH associé, mais les deux essais de phase 4 sont petits et aucun essai de phase 3 n'est fourni ; le niveau de preuve est donc plafonné à L3. / Le statut réglementaire français est défavorable : la seule AMM, celle d'une forme injectable, est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-clonidine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications officielles), actuellement manquante et bloquante pour l'évaluation de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Confirmer la disponibilité d'une formulation adaptée en France (voie orale ou transdermique).
- Disposer d'au moins un essai randomisé de phase 3 de bonne qualité ou d'une méta-analyse centrée sur la clonidine.
- Établir un plan de surveillance (tension artérielle, fréquence cardiaque, sédation) et vérifier l'absence des contre-indications cardiovasculaires et métaboliques listées.

<!-- review:begin fr-lic-20261106-clonidine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Confirmer la disponibilité d'une formulation adaptée en France (voie orale ou transdermique), la seule AMM recensée étant une solution injectable annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-clonidine-2 -->

**Autres pistes prédites (à titre indicatif) :** l'obésité, la migraine et le trouble bipolaire maniaque (niveau L3, statut « question de recherche ») nécessitent des essais complémentaires ; le syndrome facio-digito-génital, le trouble spécifique du développement, le fibrome chondromyxoïde, la trichotillomanie, l'hypervitaminose et le syndrome de microdélétion 16p11.2 restent en « Hold » faute de preuves ou de lien mécanistique identifié.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Le statut réglementaire français est défavorable : la seule AMM, celle d'une forme injectable, est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « la seule AMM recensée étant une solution injectable annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Qlonilik (clonidine hydrochloride) prescribing information, CMP Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=826de1dc-378e-4c90-86d1-e33f7a4248cd) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CATAPRESSAN 150 microgrammes/1 mL, solution injectable est citée | Section sourcée ajoutée | [CATAPRESSAN 150 microgrammes/1 mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/64256681/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

