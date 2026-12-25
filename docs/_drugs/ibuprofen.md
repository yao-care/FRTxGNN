---
layout: default
title: Ibuprofen
parent: Prédiction du modèle uniquement (L5)
nav_order: 385
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "ibuprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
description: "Ibuprofen : nouvelle indication prédite, Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) (niveau de preuve L5). Indication d'origine : Non renseignée…"
---

# Ibuprofen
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

## Ibuprofen: Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## Résumé en Une Phrase

L'ibuprofène est un anti-inflammatoire non stéroïdien (AINS), initialement utilisé pour traiter la polyarthrite rhumatoïde, l'arthrose, les céphalées et d'autres atteintes articulaires.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **dysplasie acromésomélique de type Hunter-Thompson**, une maladie osseuse génétique rare.
**Aucun essai clinique et aucune publication** ne soutiennent actuellement cette prédiction : elle repose uniquement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) |
| Score de Prédiction TxGNN | 0.9974 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ibuprofen (traduction non officielle) : « L'ibuprofène possède des propriétés analgésiques, anti-inflammatoires et antipyrétiques. Le mécanisme d'action de CALDOLOR, comme celui des autres AINS, n'est pas complètement élucidé, mais implique une inhibition de la cyclooxygénase (COX-1 et COX-2). » Texte original en anglais : "Ibuprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of CALDOLOR, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684), version du 2026-01-29 ; consulté le 2026-11-19). Sur la base des informations connues, l'ibuprofène est un inhibiteur non sélectif des cyclooxygénases (COX) : il réduit la production de prostaglandines, ce qui explique ses effets anti-inflammatoire et antalgique dans les affections rhumatologiques.

Dans le cas présent, **aucun lien mécanistique n'est établi**. La dysplasie acromésomélique de type Hunter-Thompson est due à des variants entraînant une perte de fonction de *CDMP1/GDF5*, qui altèrent la signalisation de croissance du cartilage et de l'os. L'inhibition des COX n'a pas de rapport connu avec cette voie. Le score élevé (0,9974) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une justification biologique.

Au mieux, l'ibuprofène pourrait apporter un soulagement symptomatique de la douleur, ce qui ne constitue pas une modification de la maladie.

Autres candidats prédits (tous de niveau L5, sans essai ni publication, décision Hold) :
- Syndrome brachyolmie-amélogenèse imparfaite (0.9971)
- Myosclérose (0.9968)
- Brachyolmie (0.9967)
- Syndrome brachydactylie-syndactylie (0.9966), pour lequel l'exposition prénatale aux AMNS est plutôt un problème de sécurité
- Pseudoachondroplasie (0.9966), le candidat avec la justification symptomatique la plus plausible (douleurs articulaires précoces et arthrose), sans preuve directe
- Syndrome de microphtalmie colobomateuse-dysplasie rhizomélique (0.9960)

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Les AMM recensées figurent dans le tableau ci-dessous (le texte d'indication n'est pas renseigné dans les données compilées).

<!-- review:begin fr-lic-20261106-ibuprofen-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont annulées. Les 5 premières sont listées ci-dessous (le texte d'indication n'est pas renseigné dans les données compilées). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Le tableau des AMM de cette page est désormais généré à partir des données BDPM ; la mention du nombre d'AMM affichées dans l'ancien tableau et les nombres d'AMM écrits en dur sont retirés (voir l'Aperçu rapide et le tableau). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ibuprofen-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61138457 | IBUPROFENE TEVA CONSEIL 400 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 60830246 | NUROFENTABS 200 mg, comprimé orodispersible | Comprimé orodispersible | RECKITT BENCKISER HEALTHCARE FRANCE | Active |
| 60961886 | IBUPROFENE SANDOZ CONSEIL 200 mg, comprimé enrobé | Comprimé enrobé | SANDOZ | Active |
| 64019682 | IBUPROFENE ZENTIVA 400 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 69291896 | ANTARENE 200 mg, comprimé pelliculé | Comprimé pelliculé | ELERTE | Active |
| 68634000 | ADVIL 200 mg, comprimé enrobé | Comprimé enrobé | HALEON FRANCE | Active |
| 66303681 | ANTARENE 100 mg, comprimé pelliculé | Comprimé pelliculé | ELERTE | Active |
| 66281427 | SPIFEN 400 mg, comprimé pelliculé | Comprimé pelliculé | ZAMBON FRANCE | Active |
| 69932537 | IBUPROFENE ZENTIVA CONSEIL 200 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 68527443 | IBUPROFENE VIATRIS 200 mg, comprimé enrobé | Comprimé enrobé | VIATRIS SANTE | Active |
| 60569860 | IBUPROFENE CHEMINEAU 5 %, solution pour application cutanée | Solution pour application | CHEMINEAU | Active |
| 61022698 | SPIFEN 400 mg, granulés pour solution buvable en sachet-dose | Granulés pour solution buvable | ZAMBON FRANCE | Active |
| 61848560 | IBUPROFENE ARROW CONSEIL 400 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 63646874 | ADVIL 400 mg, comprimé enrobé | Comprimé enrobé | HALEON FRANCE | Active |
| 68774041 | IBUPROFENE EVOLUGEN 400 mg, comprimé pelliculé | Comprimé pelliculé | EVOLUPHARM | Active |
| 60776617 | SPEDIFEN 400 mg, granulés pour solution buvable en sachet-dose | Granulés pour solution buvable | ZAMBON FRANCE | Active |
| 60282846 | SPEDIFEN 200 mg, comprimé | Comprimé | ZAMBON FRANCE | Active |
| 61959735 | ADVILCAPS 400 mg, capsule molle | Capsule molle | HALEON FRANCE | Active |
| 61032190 | IBUPROFENE BIOGARAN CONSEIL 400 mg, capsule molle | Capsule molle | BIOGARAN | Active |
| 65573720 | BRUFEN 400 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS MEDICAL | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

Les autres AMM concernent notamment ANTARENE, ADVIL, SPIFEN, SPEDIFEN, ADVILCAPS ainsi que des génériques. Une présentation en solution pour application cutanée (IBUPROFENE CHEMINEAU 5 %) figure aussi parmi elles.

<!-- review:begin fr-lsmpc-20261225-ibuprofen-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SPEDIFEN 200 mg, comprimé (code CIS 60282846), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Ce médicament contient un anti-inflammatoire non stéroïdien : l'ibuprofène.
> Il est indiqué, chez l'adulte et l'enfant de plus de 20 kg (soit environ 6 ans), dans le traitement de courte durée de la fièvre et/ou des douleurs telles que maux de tête, états grippaux, douleurs dentaires, courbatures, règles douloureuses.

Source : [SPEDIFEN 200 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60282846/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60282846 ; date d'AMM : 2003-01-23 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ibuprofen-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hypertension, insuffisance hépatique, hépatopathies, maladie rénale, épilepsie, BPCO, ulcère peptique, maladie inflammatoire chronique de l'intestin, thrombopénie, troubles de la coagulation, accident vasculaire cérébral, infarctus du myocarde et du cerveau, lupus érythémateux systémique, hypothyroïdie, diabète et acidocétose diabétique, hypertrophie bénigne de la prostate, hypotension, carence en potassium, maladie de la vésicule biliaire, pyo-uretère, abus de substances.
- **Interactions médicamenteuses** : 687 interactions recensées. Parmi les principales :
  - **Majeure** : acide acétylsalicylique.
  - **Modérée** : corticoïdes (bétaméthasone, budésonide, dexaméthasone, hydrocortisone), sulfamides hypoglycémiants (acétohexamide, chlorpropamide, glimépiride, glipizide, glibenclamide), exénatide, aprépitant, balsalazide, fenfluramine et dexfenfluramine, kanamycine, lévofloxacine.
  - **Mineure** : famotidine, ranitidine, cimétidine.

Les mises en garde et contre-indications issues de la notice n'ont pas pu être obtenues ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication ni lien mécanistique plausible. Le bénéfice potentiel se limiterait à un soulagement symptomatique de la douleur.
- Les données de sécurité issues de la notice font défaut.

<!-- review:begin fr-lic-20261201s-ibuprofen-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le médicament est commercialisé en France (20 AMM valides), et les données » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-ibuprofen-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action, afin d'analyser un éventuel lien mécanistique
- Mises en garde et contre-indications de la notice (ANSM), préalable indispensable à l'évaluation de sécurité
- Éclaircissement du statut réglementaire (la plupart des AMM sont actives ; certaines sont abrogées ou archivées) et des textes d'indication
- Études précliniques ou observationnelles, en priorité pour la pseudoachondroplasie (soulagement symptomatique), avant toute évaluation clinique

<!-- review:begin fr-lic-20261115-ibuprofen-1 -->

> **Correction de vérification (2026-11-15)**: Texte initial : « Éclaircissement du statut réglementaire (AMM annulées) » D’après la BDPM complète (CIS_bdpm et CIS_COMPO_bdpm, 2026-11-15), les spécialités contenant IBUPROFÈNE comptent 104 AMM, dont 94 actives et 10 abrogées ou archivées. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt).

<!-- review:end fr-lic-20261115-ibuprofen-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 20 AMM recensées sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-15 | « Éclaircissement du statut réglementaire (AMM annul » → « Éclaircissement du statut réglementaire (la plupar » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684) |
| 2026-12-01 | « commercialisé, 20 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SPEDIFEN 200 mg, comprimé est citée | Section sourcée ajoutée | [SPEDIFEN 200 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60282846/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

