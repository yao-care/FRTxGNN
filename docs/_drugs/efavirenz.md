---
layout: default
title: Efavirenz
parent: Prédiction du modèle uniquement (L5)
nav_order: 270
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "efavirenz"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Efavirenz : nouvelle indication prédite, Syndrome d'immunodéficience acquise féline (feline acquired immunodeficiency syndrome) (niveau de preuve L5). Indication d'origine : Non renseignée dans les d…"
---

# Efavirenz
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Efavirenz: Syndrome d'immunodéficience acquise féline (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Résumé en Une Phrase

Efavirenz est un inhibiteur non nucléosidique de la transcriptase inverse, initialement utilisé pour le traitement de l'infection par le VIH et du SIDA.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome d'immunodéficience acquise féline**, mais aucun essai clinique n'est enregistré et une seule publication préclinique (étude biochimique et structurale in vitro) soutient actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome d'immunodéficience acquise féline (feline acquired immunodeficiency syndrome) |
| Score de Prédiction TxGNN | 0.9980 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 12 sur 19) |
| Nombre d'AMM | 19 (valides : 12) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Efavirenz (traduction non officielle) : « L'éfavirenz est un médicament antiviral. […] L'éfavirenz est un INNTI du VIH-1. L'activité de l'éfavirenz est principalement médiée par une inhibition non compétitive de la transcriptase inverse du VIH-1. La transcriptase inverse du VIH-2 et les ADN polymérases cellulaires humaines α, β, γ et δ ne sont pas inhibées par l'éfavirenz. » Texte original en anglais : "Efavirenz is an antiviral drug. […] Efavirenz is an NNRTI of HIV-1. Efavirenz activity is mediated predominantly by noncompetitive inhibition of HIV-1 reverse transcriptase. HIV-2 reverse transcriptase and human cellular DNA polymerases α,β, γ, and δ are not inhibited by efavirenz." ([DailyMed: efavirenz prescribing information, Macleods Pharmaceuticals Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=13ca3456-e5bf-4bb1-af95-b1378658a358), version du 2024-06-28 ; consulté le 2026-11-19). Sur la base des informations connues, l'efavirenz fait partie de la classe des inhibiteurs non nucléosidiques de la transcriptase inverse (INNTI), actifs contre la transcriptase inverse du VIH-1. Son efficacité dans l'infection par le VIH est établie.

Le virus de l'immunodéficience féline (FIV) est un lentivirus apparenté au VIH, ce qui explique le score élevé du modèle. Toutefois, sa transcriptase inverse diffère structurellement de celle du VIH-1. Les INNTI sont généralement peu actifs contre les transcriptases inverses de lentivirus autres que le VIH-1, et l'efavirenz ne devrait donc pas être un inhibiteur puissant du FIV. La seule étude disponible (2023) compare des INNTI (névirapine, efavirenz, rilpivirine) sur les plans biochimique et structural contre le FIV et le VIH : il s'agit d'une preuve préclinique indirecte.

Cette indication est en outre vétérinaire, ce qui limite sa pertinence pour le repositionnement chez l'humain.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [38031646](https://pubmed.ncbi.nlm.nih.gov/38031646/) | 2023 | Étude biochimique/structurale in vitro | Journal of Veterinary Science | Comparaison de la névirapine, de l'efavirenz et de la rilpivirine contre les transcriptases inverses du FIV et du VIH, afin d'évaluer le potentiel des INNTI contre le FIV. Aucun traitement efficace n'existe actuellement pour les chats infectés. |

### Note sur la deuxième prédiction (infection par le virus de l'immunodéficience simienne)

Une deuxième prédiction (score identique, 0,9980) concerne l'infection par le virus de l'immunodéficience simienne, avec 14 publications, essentiellement des études sur le macaque. Ces travaux utilisent le virus chimérique RT-SHIV, qui porte la transcriptase inverse du VIH-1, car le SIV sauvage est naturellement résistant aux INNTI. Il s'agit donc de preuves animales relevant de l'indication VIH d'origine, et non d'une indication nouvelle indépendante. Cette prédiction relève aussi du niveau L4 et de la décision Hold.

### Note sur la troisième prédiction

Un trouble neurodéveloppemental (ataxie, absence de parole, diminution de la substance blanche corticale) est prédit avec un score de 0,9977, sans essai clinique ni littérature (niveau L5, Hold). Aucun lien mécanistique n'est établi dans les données compilées. Les effets indésirables neuropsychiatriques connus de l'efavirenz constituent une préoccupation supplémentaire en population pédiatrique.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68039999 | EFAVIRENZ VIATRIS 600 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 65716353 | EFAVIRENZ ARROW 600 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 62728717 | EFAVIRENZ SANDOZ 600 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 62130958 | EFAVIRENZ TEVA 600 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (PAYS-BAS) | Active |
| 61004700 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL KRKA 600 mg/200 mg/245 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 69244131 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL TEVA 600 mg/200 mg/245 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 63775716 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL ARROW 600 mg/200 mg/245 mg, comprimé pellicu… | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 65999410 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL ZENTIVA 600 mg/200 mg/245 mg, comprimé pelli… | Comprimé pelliculé | ZENTIVA (REPUBLIQUE TCHEQUE) | Active |
| 60382686 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL BGR 600 mg/200 mg/245 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 62474215 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL MYLAN 600 mg/200 mg/245 mg, comprimé pellicu… | Comprimé pelliculé | MYLAN PHARMACEUTICALS (IRLANDE) | Active |
| 65620892 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL EG LABO 600 mg/200 mg/245 mg, comprimé pelli… | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 68752269 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL ZENTIVA K.S 600 mg/200 mg/245 mg, comprimé p… | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 65198334 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL EG 600 mg/200 mg/245 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Suspendue |
| 67491478 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL BIOGARAN 600 mg/200 mg/245 mg, comprimé pell… | Comprimé pelliculé | BIOGARAN | Suspendue |
| 61814540 | EFAVIRENZ/EMTRICITABINE/TENOFOVIR DISOPROXIL SANDOZ 600 mg/200 mg/245 mg, comprimé pellic… | Comprimé pelliculé | SANDOZ | Suspendue |
| 60396426 | SUSTIVA 100 mg, gélule | Gélule | BRISTOL-MYERS SQUIBB PHARMA (IRLANDE) | Abrogée |
| 60798510 | SUSTIVA 50 mg, gélule | Gélule | BRISTOL-MYERS SQUIBB PHARMA (IRLANDE) | Abrogée |
| 64702347 | SUSTIVA 200 mg, gélule | Gélule | BRISTOL-MYERS SQUIBB PHARMA (IRLANDE) | Abrogée |
| 64005832 | ATRIPLA 600 mg/200 mg/245 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-efavirenz-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de EFAVIRENZ TEVA 600 mg, comprimé pelliculé (code CIS 62130958), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> L'éfavirenz est indiqué en association avec d’autres antirétroviraux dans le traitement de l'infection par le virus-1 de l'immunodéficience humaine (VIH-1) chez l'adulte, l'adolescent et l'enfant de 3 ans et plus.
> L'éfavirenz n’a pas été suffisamment étudié chez les patients à un stade avancé de la maladie VIH, notamment chez les patients dont les taux de CD4 sont &lt; 50 cellules/mm3 ou dont les traitements antérieurs à base d’inhibiteurs de protéases (IP) ont échoué.

Source : [EFAVIRENZ TEVA 600 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/efavirenz-teva-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62130958 ; date d'AMM : 2012-01-09 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-efavirenz-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : insuffisance hépatique, maladie hépatique, stéatose hépatique et stéatohépatite non alcoolique, hépatites virales B et C chroniques, épilepsie, troubles anxieux, troubles névrotiques, trouble dysthymique, trouble délirant, schizophrénie paranoïde, maladie rénale, syndrome de Fanconi, acidose lactique, hypertriglycéridémie, obésité, hypophosphatémie, ostéomalacie, rachitisme, maladie de la vésicule biliaire.
- **Interactions médicamenteuses** : 330 interactions recensées. Parmi les exemples : dolasétron (majeure) ; acarbose, famotidine, rabéprazole, hydrocortisone, pioglitazone, lopéramide, bupropion, aprépitant, dexaméthasone, clarithromycine, saxagliptine, dronabinol, minocycline (modérées).

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves se limitent à une étude préclinique in vitro pour une indication vétérinaire, sans essai clinique. Le score TxGNN élevé reflète probablement la proximité avec le mécanisme anti-VIH plutôt qu'une efficacité réelle contre le FIV, et le médicament reste commercialisé en France (statut des AMM : voir l'Aperçu rapide).

<!-- review:begin fr-lic-20261124-efavirenz-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « , et le médicament ne dispose plus d'AMM valide en France. » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-efavirenz-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (MOA) et analyse du lien mécanistique avec le FIV
- Mises en garde et contre-indications officielles issues de la notice (ANSM)
- Études in vivo chez le chat et évaluation de la pertinence vétérinaire par rapport à l'objectif de repositionnement
- Clarification du statut réglementaire (AMM annulées)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-13 | Supprimé : « (AMM annulées) » | Vérification retirée (2026-11-24 : d'après la BDPM (données du 2026-11-23 ; fiche produit consultée le 2026-11-24), 3 des 13 AMM d'éfavirenz sont suspendues (67491478, 65198334, 61814540) ; le texte d'origine est donc exact et la correction est retirée ; auparavant : Corrigé) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: efavirenz prescribing information, Macleods Pharmaceuticals Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=13ca3456-e5bf-4bb1-af95-b1378658a358) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de EFAVIRENZ TEVA 600 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [EFAVIRENZ TEVA 600 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/efavirenz-teva-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

