---
layout: default
title: Propafenone
parent: Prédiction du modèle uniquement (L5)
nav_order: 635
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "propafenone"
predicted_indications: ["manic bipolar affective disorder", "periodic paralysis with transient compartment-like syndrome", "Prinzmetal angina", "arrhythmogenic right ventricular cardiomyopathy", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania"]
description: "Propafenone : nouvelle indication prédite, Manic bipolar affective disorder (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Propafenone
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Propafenone: Manic bipolar affective disorder
{: .text-alpha }

## Résumé en Une Phrase

La propafénone est un antiarythmique de classe IC, initialement utilisé pour le traitement de la fibrillation auriculaire et de la tachycardie ventriculaire.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **tachycardie ventriculaire polymorphe catécholergique (TVPC)**, avec **10 publications** (études précliniques, cohortes et rapports de cas) et **aucun essai clinique enregistré** à ce jour.

> Remarque : la prédiction au rang 1 du modèle est la « manie (trouble bipolaire) ». Elle n'est pas retenue comme indication principale, car la littérature disponible décrit la propafénone comme une cause possible de manie, et non comme un traitement. La TVPC (rang 2, score quasi identique) est la piste la mieux étayée et est présentée ici.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Manic bipolar affective disorder |
| Score de Prédiction TxGNN | 0.9980 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Propafenone (traduction non officielle) : « La propafénone est un médicament antiarythmique de classe 1C doté d'effets anesthésiques locaux et d'une action stabilisatrice directe sur les membranes myocardiques. L'effet électrophysiologique de la propafénone se manifeste par une réduction de la vitesse de montée (phase 0) du potentiel d'action monophasique. » Texte original en anglais : "Propafenone is a Class 1C antiarrhythmic drug with local anesthetic effects, and a direct stabilizing action on myocardial membranes. The electrophysiological effect of propafenone manifests itself in a reduction of upstroke velocity (Phase 0) of the monophasic action potential." ([DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42), version du 2026-06-04 ; consulté le 2026-11-19). Sur la base des informations connues, la propafénone fait partie des antiarythmiques de classe IC (bloqueurs des canaux sodiques) et son efficacité dans les arythmies supraventriculaires et ventriculaires est établie. Elle possède aussi une activité bêtabloquante légère.

La TVPC est une canalopathie cardiaque héréditaire rare, liée le plus souvent à des mutations du récepteur de la ryanodine de type 2 (RyR2) ou de la calséquestrine, qui provoquent des fuites de calcium et des arythmies ventriculaires lors d'un stress adrénergique. Des études précliniques (PMID 21270101, 21798265, 26121139) montrent que la propafénone, comme la flécaïnide, inhibe les canaux RyR2 et supprime les ondes calciques arythmogènes. Cette inhibition de RyR2 contribuerait à l'efficacité des antiarythmiques de classe I dans la TVPC. Un rapport de cas décrit en outre 35 ans de traitement efficace par propafénone (PMID 30820400).

Le lien mécanistique est donc plausible, mais la flécaïnide reste le comparateur établi. Les preuves se limitent à des études mécanistiques, des rapports de cas et des cohortes observationnelles.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [30820400](https://pubmed.ncbi.nlm.nih.gov/30820400/) | 2019 | Rapport de cas | HeartRhythm Case Reports | Traitement efficace de la TVPC par propafénone pendant 35 ans |
| [21270101](https://pubmed.ncbi.nlm.nih.gov/21270101/) | 2011 | Préclinique/mécanistique | Circ Arrhythm Electrophysiol | L'inhibition de RyR2 détermine l'efficacité des antiarythmiques de classe I dans la TVPC |
| [26121139](https://pubmed.ncbi.nlm.nih.gov/26121139/) | 2015 | Préclinique/mécanistique | PLoS One | L'activité de RyR2 détermine la puissance de la flécaïnide et de la R-propafénone contre les ondes calciques |
| [21798265](https://pubmed.ncbi.nlm.nih.gov/21798265/) | 2011 | Préclinique/mécanistique | J Mol Cell Cardiol | Criblage des antiarythmiques de classe I contre les ondes Ca2+ dans des myocytes sans calséquestrine |
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | Revue systématique (cohortes) | Life (Basel) | Caractéristiques cliniques, génétiques et évolution des patients chinois atteints de TVPC |
| [39564160](https://pubmed.ncbi.nlm.nih.gov/39564160/) | 2024 | Cohorte | Ann Pediatr Cardiol | Évolution à long terme (plus de 10 ans) des patients atteints de TVPC |
| [23965883](https://pubmed.ncbi.nlm.nih.gov/23965883/) | 2013 | Cohorte | Zhongguo Dang Dai Er Ke Za Zhi | Facteurs prédictifs d'arythmie ventriculaire, effet des médicaments et pronostic à long terme dans la TVPC |
| [36082968](https://pubmed.ncbi.nlm.nih.gov/36082968/) | 2023 | Préclinique/mécanistique | Clin Exp Pharmacol Physiol | Mutation R1760W-RyR2 à gain de fonction dans la TVPC |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Rapport de cas | Medicine | Diagnostic tardif de TVPC avec mutation RYR2 chez un enfant |
| [42558477](https://pubmed.ncbi.nlm.nih.gov/42558477/) | 2026 | Rapport de cas | Front Pediatr | Chevauchement syndrome du QT long/TVPC dans la calmodulinopathie CALM2 |

Seules quelques-unes de ces publications portent directement sur la propafénone ; les autres décrivent la maladie ou le contexte mécanistique.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66843923 | RYTHMOL 300 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | VIATRIS MEDICAL | Active |
| 65033756 | PROPAFENONE VIATRIS 300 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | VIATRIS SANTE | Active |
| 67377300 | PROPAFENONE ACCORD 300 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ACCORD HEALTHCARE FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-propafenone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RYTHMOL 300 mg, comprimé pelliculé sécable (code CIS 66843923), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement et prévention des récidives des troubles du rythme ventriculaire documentés, symptomatiques et invalidants, en l'absence confirmée d'altération de la fonction ventriculaire gauche et/ou de coronaropathie avérée. Il convient d'initier le traitement avec des posologies faibles et de pratiquer des contrôles ECG.

Source : [RYTHMOL 300 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66843923/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66843923 ; date d'AMM : 1983-06-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-propafenone-1 -->

## Considérations de Sécurité

Les données de la notice (mises en garde, contre-indications) ne sont pas disponibles. Les éléments ci-dessous proviennent du graphe de connaissances et ne reflètent pas le texte officiel de la notice.

- **Contre-indications issues du graphe de connaissances** :
  - Cardiaques : syndrome du QT long (y compris familial), torsades de pointes, infarctus du myocarde, maladie coronarienne, athérosclérose, hypotension.
  - Hématologiques : agranulocytose, neutropénies (dont formes congénitales), hémoglobinopathie.
  - Métaboliques, hépatiques et rénaux : insuffisance rénale, atteinte hépatique, maladie de la vésicule biliaire, déficit en potassium.
  - Neuromusculaires : myasthénie grave.
- **Interactions médicamenteuses** : 190 interactions recensées. Parmi celles listées :
  - **Majeures** : dolasétron, éliglustat.
  - **Modérées** : famotidine, cimétidine, clarithromycine, lévofloxacine, ondansétron, palonosétron, bupropion, aprépitant, alosétron, lopéramide, lorcasérine, lactulose, lactitol, bisacodyl, picosulfate, macrogol et sulfate de sodium.
  - **Mineure** : métronidazole.
- **Signaux de sécurité dans la littérature** : élargissement du QRS et tachycardie ventriculaire incessante induits par la propafénone en cas de cardiomyopathie arythmogène du ventricule droit (PMID 33194879, 8316922). Cas de manie et d'interactions psychiatriques (PMID 2579063, 11949740).

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- La TVPC est la prédiction la mieux soutenue : mécanisme plausible via l'inhibition de RyR2, études précliniques concordantes et un cas de traitement prolongé efficace. Le niveau de preuve reste toutefois L3, sans essai enregistré, et la flécaïnide demeure la référence.
- Les données de sécurité officielles sont absentes. Cela justifie de n'avancer que dans un cadre strictement encadré, au stade de question de recherche.

<!-- review:begin fr-lic-20261106-propafenone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La propafénone n'est plus commercialisée en France (AMM annulée), et les données de sécurité officielles sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-propafenone-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde, contre-indications) auprès de l'ANSM, car l'étape de criblage de sécurité ne peut être franchie sans elle.
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank).
- Comparer à la flécaïnide (efficacité et tolérance) et rechercher ou concevoir des études cliniques prospectives dans la TVPC.
- Évaluer le risque proarythmique.

<!-- review:begin fr-lic-20261106-propafenone-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Évaluer le risque proarythmique et les contre-indications cardiaques (QT long, cardiopathie structurelle, cardiopathie ischémique), ainsi que la faisabilité d'un accès au médicament malgré l'AMM annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-propafenone-2 -->

## Autres prédictions du modèle (non retenues)

| Rang | Indication prédite | Score TxGNN | Niveau de preuve | Recommandation |
|------|------|------|------|------|
| 1 | Manie (trouble bipolaire) | 0,9980 | L5 | Hold : la littérature décrit la propafénone comme cause de manie, donc un risque et non un bénéfice |
| 3 | Paralysie périodique avec syndrome compartimental transitoire | 0,9967 | L5 | Hold : aucune donnée |
| 4 | Angor de Prinzmetal | 0,9945 | L5 | Hold : aucun bénéfice établi, prudence en cardiopathie ischémique |
| 6 | Cardiomyopathie arythmogène du ventricule droit | 0,9942 | L4 | Hold : signaux de sécurité (proarythmie) |
| 7 | Syndrome néphrogénique d'antidiurèse inappropriée | 0,9923 | L5 | Hold : aucune donnée |
| 8 | Trichotillomanie | 0,9917 | L5 | Hold : aucune donnée |

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « a propafénone n'est plus commercialisée en France (AMM annulée), et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et les contre-indications cardiaques (QT long, cardiopathie structurelle, cardiopathie ischémique), ainsi que la faisabilité d'un accès au m » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 66843923 (RYTHMOL 300 mg) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RYTHMOL 300 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [RYTHMOL 300 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66843923/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

