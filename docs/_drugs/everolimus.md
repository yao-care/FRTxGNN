---
layout: default
title: Everolimus
parent: Preuves élevées (L1-L2)
nav_order: 311
evidence_level: L2
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "everolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "dermatofibrosarcoma protuberans", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "prostate embryonal rhabdomyosarcoma"]
description: "Everolimus : nouvelle indication prédite, Liposarcome (liposarcoma) (niveau de preuve L2). En France, AMM dans la BDPM : au moins 20"
---

<!-- review:begin fr-lic-20261201s-everolimus-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « , et le médicament est commercialisé en France, avec 20 AMM valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-everolimus-1 -->

# Everolimus
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **8** 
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

## Everolimus: Liposarcome (liposarcoma)
{: .text-alpha }

## Résumé en Une Phrase

L'évérolimus est un inhibiteur de mTOR, initialement utilisé pour le traitement du carcinome rénal à cellules claires, du cancer du sein, de l'angiomyolipome rénal et de la sclérose tubéreuse de Bourneville.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **liposarcome**,
avec **1 essai clinique** (phase II, en association) et **4 publications** (dont une seule directement liée à l'évérolimus) soutenant actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Liposarcome (liposarcoma) |
| Score de Prédiction TxGNN | 0.9988 |
| Niveau de Preuve | L2 (à interpréter avec prudence : phase II en association, à bras unique) |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Everolimus (traduction non officielle) : « L'évérolimus inhibe l'activation et la prolifération des lymphocytes T et B stimulées par les antigènes et les interleukines (IL-2 et IL-15). Dans les cellules, l'évérolimus se lie à une protéine cytoplasmique, la FK506 Binding Protein-12 (FKBP-12), pour former un complexe immunosuppresseur (évérolimus : FKBP-12) qui se lie à la cible de la rapamycine chez les mammifères (mTOR), une kinase régulatrice clé, et l'inhibe. » Texte original en anglais : "Everolimus inhibits antigenic and interleukin (IL-2 and IL-15) stimulated activation and proliferation of T and B lymphocytes. In cells, everolimus binds to a cytoplasmic protein, the FK506 Binding Protein-12 (FKBP-12), to form an immunosuppressive complex (everolimus: FKBP-12) that binds to and inhibits the mammalian target of rapamycin (mTOR), a key regulatory kinase." ([DailyMed: Zortress (everolimus) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e082a024-7850-400b-a5c2-2a140612562a), version du 2026-09-16 ; consulté le 2026-11-19). Sur la base des informations connues, l'évérolimus est un inhibiteur de la voie mTOR (mTORC1). Son efficacité a été établie dans le carcinome rénal avancé et dans d'autres indications oncologiques (sein, angiomyolipome, sclérose tubéreuse).

Le liposarcome dédifférencié se caractérise par une amplification de MDM2/CDK4 et une activation fréquente de la voie PI3K/AKT/mTOR. Bloquer mTOR par l'évérolimus tout en inhibant CDK4/6 par le ribociclib constitue un double blocage rationnel du cycle cellulaire et de la signalisation de croissance et de survie.

Cette hypothèse reste toutefois à confirmer : le seul soutien clinique est un essai de phase II à bras unique, dont les résultats d'efficacité ne figurent pas dans les données fournies. La contribution propre de l'évérolimus ne peut pas être isolée de celle du ribociclib.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT03114527](https://clinicaltrials.gov/study/NCT03114527) | Phase 2 | Actif, hors recrutement | 48 | Ribociclib + évérolimus dans le liposarcome dédifférencié avancé et le léiomyosarcome après au moins une ligne systémique ; objectif : évaluer l'activité antitumorale. Résultats non confirmés dans les données fournies. |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [37967116](https://pubmed.ncbi.nlm.nih.gov/37967116/) | 2024 | Essai clinique de phase II | Clin Cancer Res | Rapport de l'essai ribociclib + évérolimus dans le liposarcome dédifférencié et le léiomyosarcome ; synergie d'inhibition de croissance observée dans des modèles tumoraux |
| [36003796](https://pubmed.ncbi.nlm.nih.gov/36003796/) | 2022 | Revue (préclinique) | Front Oncol | Modèles PDOX de sarcomes et combinaisons avec le palbociclib ; non spécifique à l'évérolimus |
| [41991999](https://pubmed.ncbi.nlm.nih.gov/41991999/) | 2026 | Préclinique | Oncogene | L'inhibiteur de XPO1 KPT-330 (sélinexor) compromet la viabilité des cellules de liposarcome dédifférencié ; non spécifique à l'évérolimus |
| [29848686](https://pubmed.ncbi.nlm.nih.gov/29848686/) | 2018 | Préclinique | Anticancer Res | Activité de l'éribuline en association avec d'autres anticancéreux ; non spécifique à l'évérolimus |

## Informations de Marché en France

Les textes d'indication approuvée ne sont pas renseignés.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64444441 | EVEROLIMUS SANDOZ 10 mg, comprimé | Comprimé | SANDOZ | Active |
| 65605189 | EVEROLIMUS ZENTIVA 5 mg, comprimé | Comprimé | ZENTIVA FRANCE | Active |
| 66163507 | EVEROLIMUS TEVA 10 mg comprimé | Comprimé | TEVA SANTE | Active |
| 66873927 | EVEROLIMUS VIATRIS 2,5 mg, comprimé | Comprimé | VIATRIS SANTE | Active |
| 65419708 | EVEROLIMUS ARROW 2,5 mg, comprimé | Comprimé | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 64945242 | VOTUBIA 3 mg, comprimé dispersible | Comprimé dispersible | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 64201368 | AFINITOR 10 mg, comprimé | Comprimé | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 60658711 | CERTICAN 0,5 mg, comprimé | Comprimé | NOVARTIS PHARMA | Active |
| 61063232 | VOTUBIA 2,5 mg, comprimé | Comprimé | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 66520037 | VOTUBIA 10 mg, comprimé | Comprimé | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 60298932 | CERTICAN 0,75 mg, comprimé | Comprimé | NOVARTIS PHARMA | Active |
| 64299095 | CERTICAN 0,25 mg, comprimé | Comprimé | NOVARTIS PHARMA | Active |
| 69772164 | EVEROLIMUS BIOGARAN 5 mg, comprimé | Comprimé | BIOGARAN | Active |
| 65218477 | EVEROLIMUS HCS 5 mg, comprimé | Comprimé | HCS (BELGIQUE) | Active |
| 63177804 | CERTICAN 0,1 mg, comprimé dipersible | Comprimé dispersible | NOVARTIS PHARMA | Active |
| 63445939 | EVEROLIMUS BIOGARAN 2,5 mg, comprimé | Comprimé | BIOGARAN | Active |
| 67489178 | EVEROLIMUS EG 10 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 63398304 | EVEROLIMUS VIATRIS 10 mg, comprimé | Comprimé | VIATRIS SANTE | Active |
| 60223417 | VOTUBIA 5 mg, comprimé | Comprimé | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 66603725 | EVEROLIMUS EG 2,5 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-everolimus-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VOTUBIA 5 mg, comprimé (code CIS 60223417), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Angiomyolipome rénal associé à une sclérose tubéreuse de Bourneville (STB)
> Votubia est indiqué chez les adultes ayant un angiomyolipome rénal associé à une STB qui présentent un risque de complications (sur la base de facteurs de risque tels que la taille de la tumeur ou la présence d'un anévrisme ou la présence de tumeurs multiples ou bilatérales) mais qui ne nécessitent pas d'intervention chirurgicale immédiate.

Source : [VOTUBIA 5 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/votubia-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60223417 ; date d'AMM : 2011-09-02 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-everolimus-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de mTOR) |
| Risque de Myélosuppression | Moyen : les données de graphe de connaissances signalent des contre-indications liées à la thrombopénie, la neutropénie, l'agranulocytose, la leucopénie et l'anémie |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | NFS, fonction hépatique et rénale, glycémie, bilan lipidique |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : insuffisance hépatique, maladie rénale, maladie hépatique, maladie de la vésicule biliaire, thrombopénie, hyperglycémie, diabète, acidocétose diabétique, neutropénie, agranulocytose, leucopénie, anémie, hypertriglycéridémie, hyperlipidémie, pneumopathie interstitielle, syndrome hémolytique et urémique, purpura thrombopénique, insuffisance cardiaque congestive, épanchement péricardique, stomatite, lymphome.
- **Interactions médicamenteuses** : 383 interactions recensées. Parmi les principales :
  - Majeures : amphotéricine B (y compris complexe lipidique), aprépitant, dexaméthasone, clarithromycine.
  - Modérées : antidiabétiques (metformine, acarbose, glimépiride, gliflozines, gliptines, albiglutide, dulaglutide), cimétidine, éliglustat, éluxadoline.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le seul soutien clinique est un essai de phase II à bras unique associant l'évérolimus au ribociclib, sans résultats d'efficacité confirmés, et la contribution de l'évérolimus ne peut être isolée.
- Les données de sécurité officielles sont manquantes (bloquant pour le criblage de sécurité).

**Pour avancer, les éléments suivants sont nécessaires :**
- Résultats publiés d'efficacité de l'essai NCT03114527 (taux de réponse, survie sans progression), idéalement avec une comparaison permettant d'isoler l'effet de l'évérolimus
- Mises en garde et contre-indications de la notice ANSM
- Données détaillées sur le mécanisme d'action (DrugBank)
- Plan de surveillance de sécurité (hématologique, métabolique, hépatique, rénal, pulmonaire) et gestion des interactions, notamment avec les inhibiteurs du CYP3A4

<!-- review:begin fr-lic-20261106-everolimus-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Données détaillées sur le mécanisme d'action (DrugBank) / Clarification de la disponibilité commerciale en France, compte tenu de l'annulation de toutes les AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-everolimus-1 -->

**Autres indications prédites (à titre informatif) :** le rhabdomyosarcome (rang 7) présente un niveau L2, avec deux essais pédiatriques précoces en population mixte, sans efficacité spécifique démontrée. Le dermatofibrosarcome protubérant relève du niveau L4 (littérature préclinique non spécifique à l'évérolimus). Les autres prédictions (sous-types rares de liposarcome et de rhabdomyosarcome, carcinomes rénaux rares) relèvent du niveau L5, sans essai ni publication, et sont à maintenir en Hold.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Clarification de la disponibilité commerciale en France, compte tenu de l'annulation de toutes les AMM » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zortress (everolimus) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e082a024-7850-400b-a5c2-2a140612562a) |
| 2026-12-01 | « commercialisé, 20 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VOTUBIA 5 mg, comprimé est citée | Section sourcée ajoutée | [VOTUBIA 5 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/votubia-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

