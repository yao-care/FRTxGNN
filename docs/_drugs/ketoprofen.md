---
layout: default
title: Ketoprofen
parent: Prédiction du modèle uniquement (L5)
nav_order: 424
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "ketoprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "WHIM syndrome", "juvenile arthritis due to defect in LACC1"]
description: "Ketoprofen : nouvelle indication prédite, Acromesomelic dysplasia, Hunter-Thompson type (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Ketoprofen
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

## Ketoprofen: Acromesomelic dysplasia, Hunter-Thompson type
{: .text-alpha }

## Résumé en Une Phrase

Le kétoprofène est un anti-inflammatoire non stéroïdien (AINS), initialement utilisé pour traiter la polyarthrite rhumatoïde, l'arthrose et les arthropathies.
Le modèle TxGNN prédit des scores très élevés pour plusieurs maladies rares. Parmi elles, la **spondylarthropathie (susceptibilité)** est la piste biologiquement la plus plausible.
Aucun essai clinique ni aucune publication ne soutient actuellement cette direction : il s'agit d'une **prédiction de modèle uniquement**.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Acromesomelic dysplasia, Hunter-Thompson type |
| Score de Prédiction TxGNN | 0.9998 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold (la spondylarthropathie est à considérer comme question de recherche) |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ketoprofen (traduction non officielle) : « Dans des modèles d'inflammation, il a été démontré que le kétoprofène exerce des effets inhibiteurs sur la synthèse des prostaglandines et des leucotriènes, possède une activité antibradykinine ainsi qu'une action stabilisatrice des membranes lysosomales. Cependant, son mode d'action, comme celui des autres anti-inflammatoires non stéroïdiens, n'est pas entièrement élucidé. » Texte original en anglais : "In anti-inflammatory models ketoprofen has been shown to have inhibitory effects on prostaglandin and leukotriene synthesis, to have antibradykinin activity, as well as to have lysosomal membrane-stabilizing action. However, its mode of action, like that of other non-steroidal anti-inflammatory drugs, is not fully understood." ([DailyMed: Orudis (ketoprofen) prescribing information, Allegis Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=47d0b808-7142-c7a9-e063-6394a90a6e0d), version du 2026-01-07 ; consulté le 2026-11-19). Sur la base des connaissances générales, le kétoprofène est un inhibiteur non sélectif des cyclooxygénases (COX), à l'origine d'une action anti-inflammatoire et antalgique. Son efficacité symptomatique dans les affections articulaires inflammatoires et dégénératives est établie.

**Prédiction classée première (dysplasie acromésomélique de type Hunter-Thompson, score 0.9998)** : cette maladie est un trouble du développement squelettique dû à une perte de fonction de CDMP1/GDF5. Aucun lien plausible entre l'inhibition des COX et la correction de ce défaut génétique n'est identifiable. Au mieux, un AINS pourrait soulager la douleur, sans modifier l'évolution de la maladie. Il en va de même pour la plupart des autres prédictions de tête (brachyolmie, syndrome brachyolmie-amélogenèse imparfaite, myosclérose, syndrome de microphtalmie colobomateuse avec dysplasie rhizomélique, syndrome brachydactylie-syndactylie), pour lesquelles le score, issu du modèle TxGNN (apprentissage profond), reflète probablement des similarités apprises par le modèle entre maladies apparentées (par exemple entre dysplasies squelettiques et arthropathies) plutôt que des preuves biologiques. Le syndrome WHIM (mutation gain de fonction de CXCR4) relève d'une voie que l'inhibition des COX n'adresse pas.

**Pistes les plus plausibles** :
- **Spondylarthropathie (susceptibilité)** : les AINS sont un traitement de première intention de la spondylarthrite axiale et de la spondylarthrite ankylosante. Cette piste est cohérente avec les indications inflammatoires d'origine du kétoprofène, mais reste une hypothèse fondée sur la connaissance de classe (AINS).
- **Arthrite juvénile par déficit en LACC1** : forme monogénique d'arthrite juvénile. Les AINS sont utilisés en traitement symptomatique de première ligne, mais ces formes nécessitent en général un traitement de fond ou une biothérapie ; l'AINS serait au mieux adjuvant.
- **Pseudoachondroplasie** : lien faible et indirect, via l'arthropathie précoce symptomatique (douleurs articulaires). Aucune modification de la maladie n'est attendue.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné pour ces AMM.

<!-- review:begin fr-lic-20261106-ketoprofen-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont toutes annulées. Le texte d'indication approuvée n'est pas renseigné pour ces AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ketoprofen-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64552068 | KETOPROFENE CRISTERS LP 100 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | CRISTERS | Active |
| 67899241 | PROFEMIGR 150 mg, comprimé sécable | Comprimé sécable | PHOENIX LABS (IRLANDE) | Active |
| 62473063 | KETOPROFENE SANDOZ LP 100 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | SANDOZ | Active |
| 69159834 | KETUM 100 mg, comprimé pelliculé | Comprimé pelliculé | MENARINI FRANCE | Active |
| 66771790 | PROFENID 100 mg, comprimé pelliculé | Comprimé pelliculé | PHOENIX LABS (IRLANDE) | Active |
| 68566033 | PROFENID 100 mg/2 ml, solution injectable (I.M.) | Solution injectable | SANOFI WINTHROP INDUSTRIE | Active |
| 65012445 | KETOPROFENE PHARMY II 100 mg/2 ml, solution injectable intramusculaire (I.M.) | Solution injectable | LABORATOIRES ETHYPHARM | Active |
| 65146412 | PROFENID 100 mg, suppositoire | Suppositoire | PHOENIX LABS (IRLANDE) | Active |
| 67834521 | KETOPROFENE MEDISOL 100 mg/4 ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | MEDISOL | Active |
| 61927417 | KETOPROFENE EG LP 100 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 60494614 | KETOPROFENE ZENTIVA LP 100 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | ZENTIVA FRANCE | Active |
| 61165486 | BI PROFENID LP 100 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | PHOENIX LABS (IRLANDE) | Active |
| 63736058 | KETUM 2,5 POUR CENT, gel | Gel | MENARINI FRANCE | Active |
| 68592067 | PROFENID L P 200 mg, gélule à libération prolongée | Gélule à libération prolongée | SANOFI WINTHROP INDUSTRIE | Active |
| 67225100 | PROFENID 50 mg, gélule | Gélule | PHOENIX LABS (IRLANDE) | Active |
| 62013467 | KETOPROFENE CRISTERS LP 200 mg, comprimé enrobé à libération prolongée | Comprimé enrobé à libération prolongée | CRISTERS | Active |
| 64768525 | TOPREC 25 mg, comprimé | Comprimé | SANOFI WINTHROP INDUSTRIE | Active |
| 60870244 | KETOPROFENE VIATRIS LP 100 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | VIATRIS SANTE | Active |
| 61381943 | KETOPROFENE BIOGARAN 2,5 %, gel | Gel | BIOGARAN | Active |
| 68267981 | KETOPROFENE ARROW LP 100 mg, comprimé sécable à libération prolongée | Comprimé sécable à libération prolongée | ARROW GENERIQUES | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

Le kétoprofène existe aussi sous forme injectable, suppositoire, gélule, solution pour perfusion et gel topique.

<!-- review:begin fr-lic-20261115-ketoprofen-1 -->

> **Correction de vérification (2026-11-15)**: Texte initial : « solution pour perfusion et gel topique (AMM annulées). » D’après la BDPM complète (CIS_bdpm et CIS_COMPO_bdpm, 2026-11-15), les spécialités contenant KÉTOPROFÈNE comptent 32 AMM, dont 29 actives et 3 abrogées ou archivées. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt).

<!-- review:end fr-lic-20261115-ketoprofen-1 -->

<!-- review:begin fr-lsmpc-20261225-ketoprofen-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de KETOPROFENE ZENTIVA LP 100 mg, comprimé sécable à libération prolongée (code CIS 60494614), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Elles procèdent de l'activité antalgique et anti-inflammatoire du kétoprofène, de l'importance des manifestations d'intolérance auxquelles le médicament donne lieu, et de sa place dans l'éventail des produits anti-inflammatoires actuellement disponibles.
> Elles sont limitées, chez l'adulte et l'enfant à partir de 15 ans, au :
> · Traitement symptomatique au long cours :
> o des rhumatismes inflammatoires chroniques, notamment polyarthrite rhumatoïde, spondylarthrite ankylosante (ou syndromes apparentés, tels que syndrome de Fiessinger-Leroy-Reiter et rhumatisme psoriasique),

Source : [KETOPROFENE ZENTIVA LP 100 mg, comprimé sécable à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60494614/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60494614 ; date d'AMM : 2010-02-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ketoprofen-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hypertension et troubles hypertensifs, insuffisance hépatique, maladie rénale, ulcère gastroduodénal (y compris actif), troubles de la coagulation, infarctus du myocarde, thrombose coronaire, maladie cardiovasculaire et cardiopathie, hémoglobinopathie, pyouretère.
- **Interactions médicamenteuses** : 226 interactions recensées. Parmi les exemples relevés :
  - Niveau modéré : acide acétylsalicylique, corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide), metformine, glimépiride, chlorpropamide, mésalazine, balsalazide, naltrexone, citrate et bicarbonate de potassium, acide picosulfurique, polyéthylène glycol.
  - Niveau mineur : famotidine, ranitidine, cimétidine, linaclotide.

Les mises en garde et contre-indications issues de la notice n'ont pas pu être récupérées : veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Toutes les prédictions reposent uniquement sur le modèle (niveau L5), sans essai ni publication. Pour la plupart d'entre elles, aucun mécanisme plausible n'est identifié.
- La spondylarthropathie et l'arthrite juvénile liée à LACC1 sont à traiter comme des questions de recherche.

<!-- review:begin fr-lic-20261106-ketoprofen-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées, ce qui limite la pertinence pratique. La spondylarthropathie et l'arthrite juvénile liée à LACC1 sont à traiter comme des questions de recherche. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ketoprofen-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Recherche ciblée d'essais et de publications sur le kétoprofène dans la spondylarthrite (et l'arthrite juvénile) pouvant faire évoluer le niveau de preuve
- Données détaillées sur le mécanisme d'action
- Mises en garde et contre-indications issues de la notice (étape bloquante pour le criblage de sécurité)
- Clarification du statut réglementaire et de la voie d'administration requise

<!-- review:begin fr-lic-20261201s-ketoprofen-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Clarification du statut réglementaire, le médicament étant commercialisé avec 20 AMM valides, et de la voie » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-ketoprofen-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 20 AMM recensées sont toutes annulées » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Les AMM françaises sont toutes annulées, ce qui limite la pertinence pratique » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-15 | « solution pour perfusion et gel topique (AMM annulé » → « solution pour perfusion et gel topique. » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Orudis (ketoprofen) prescribing information, Allegis Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=47d0b808-7142-c7a9-e063-6394a90a6e0d) |
| 2026-12-01 | prémisse « 20 AMM valides » retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de KETOPROFENE ZENTIVA LP 100 mg, comprimé sécable à libération prolongée est citée | Section sourcée ajoutée | [KETOPROFENE ZENTIVA LP 100 mg, comprimé sécable à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60494614/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

