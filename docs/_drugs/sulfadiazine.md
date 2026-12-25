---
layout: default
title: Sulfadiazine
parent: Prédiction du modèle uniquement (L5)
nav_order: 719
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "SULFADIAZINE"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis"]
description: "Sulfadiazine : nouvelle indication prédite, Pneumocystose (pneumocystosis) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Sulfadiazine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **2** 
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

## Sulfadiazine: Pneumocystose (pneumocystosis)
{: .text-alpha }

## Résumé en Une Phrase

La sulfadiazine est un sulfamide antibactérien et antiparasitaire, utilisé à l'origine principalement pour traiter la toxoplasmose (y compris ses formes oculaires et congénitales).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **pneumocystose**, mais **aucun essai clinique** n'est enregistré et les **20 publications** identifiées sont presque toutes des revues générales ou des cas cliniques, sans preuve directe pour la sulfadiazine dans cette indication.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pneumocystose (pneumocystosis) |
| Score de Prédiction TxGNN | 0.9939 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Sulfadiazine (traduction non officielle) : « Les sulfamides systémiques sont des agents bactériostatiques ayant un spectre d’activité similaire. Les sulfamides inhibent de manière compétitive la synthèse bactérienne de l’acide folique (acide ptéroylglutamique) à partir de l’acide aminobenzoïque. Les souches résistantes sont capables d’utiliser des précurseurs de l’acide folique ou de l’acide folique préformé. » Texte original en anglais : "The systemic sulfonamides are bacteriostatic agents having a similar spectrum of activity. Sulfonamides competitively inhibit bacterial synthesis of folic acid (pteroylglutamic acid) from aminobenzoic acid. Resistant strains are capable of utilizing folic acid precursors or preformed folic acid." ([DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91), version du 2024-09-24 ; consulté le 2026-11-19). Sur la base des connaissances générales, la sulfadiazine fait partie de la classe des sulfamides, qui inhibent la dihydroptéroate synthase, une enzyme de la voie de synthèse des folates. Son efficacité dans la toxoplasmose est établie, généralement en association avec la pyriméthamine.

*Pneumocystis jirovecii* dépend de la même voie métabolique. Les sulfamides, notamment l'association triméthoprime-sulfaméthoxazole, constituent un traitement établi de la pneumocystose. Le lien biologique est donc plausible. Le score de 0.9939 provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Cette plausibilité reste toutefois indirecte. Les données disponibles concernent essentiellement le sulfaméthoxazole, un autre sulfamide, et non la sulfadiazine. Une publication de 1989 évoque l'association pyriméthamine-sulfadiazine dans la pneumonie à *P. carinii* et la toxoplasmose au cours du sida, mais son résumé n'est pas disponible.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Les publications ci-dessous sont les plus pertinentes parmi celles compilées (revues, puis séries et cas cliniques). Aucune n'est un essai randomisé.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revue | American Family Physician | Médicaments antiparasitaires de choix : quinine-pyriméthamine-sulfadiazine pour le paludisme résistant, triméthoprime-sulfaméthoxazole pour la pneumocystose |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revue | Drugs | Traitement et prophylaxie des infections protozoaires systémiques (*Pneumocystis*, *Toxoplasma*, etc.) |
| [2011633](https://pubmed.ncbi.nlm.nih.gov/2011633/) | 1991 | Revue | Primary Care | Infections protozoaires associées au sida, dont la pneumocystose et la toxoplasmose cérébrale |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revue | Clinical Pharmacy | Traitement des complications infectieuses du sida ; la pneumocystose est la plus fréquente |
| [7909657](https://pubmed.ncbi.nlm.nih.gov/7909657/) | 1994 | Revue | Annals of Internal Medicine | Avancées dans la prise en charge des infections opportunistes liées au sida |
| [9097375](https://pubmed.ncbi.nlm.nih.gov/9097375/) | 1997 | Revue | Seminars in Respiratory Infections | Pneumonie à *Toxoplasma* chez les patients immunodéprimés |
| [29604970](https://pubmed.ncbi.nlm.nih.gov/29604970/) | 2018 | Revue | Handbook of Clinical Neurology | Infection du système nerveux central par *Toxoplasma gondii* chez les patients VIH |
| [9562233](https://pubmed.ncbi.nlm.nih.gov/9562233/) | 1998 | Revue | Int J Clin Pharmacol Ther | Néphrotoxicité des anti-infectieux, dont la précipitation tubulaire des sulfamides |
| [2645082](https://pubmed.ncbi.nlm.nih.gov/2645082/) | 1989 | Non classé | Clinical Pharmacy | Pyriméthamine-sulfadiazine dans la pneumocystose et la toxoplasmose au cours du sida (résumé non disponible) |
| [15673759](https://pubmed.ncbi.nlm.nih.gov/15673759/) | 2005 | Étude de mécanisme | Antimicrob Agents Chemother | Des mutations du gène DHPS de *P. jirovecii* confèrent une résistance croisée aux sulfamides |
| [2060528](https://pubmed.ncbi.nlm.nih.gov/2060528/) | 1991 | Observationnelle | Eur J Clin Microbiol Infect Dis | Suivi de 35 patients sous traitement d'entretien de la toxoplasmose : rechutes de toxoplasmose et de pneumocystose |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66265330 | ADIAZINE 500 mg, comprimé | Comprimé | BOUCHARA-RECORDATI | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-sulfadiazine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ADIAZINE 500 mg, comprimé (code CIS 66265330), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Réservé à l’adulte et l’enfant de plus de 10 kg (soit environ 1 an).
> Elles procèdent de l'activité antibactérienne et antiparasitaire de la sulfadiazine et de ses caractéristiques pharmacocinétiques. Elles tiennent compte à la fois des études cliniques auxquelles a donné lieu ce médicament et de sa place dans l'éventail des produits anti-infectieux actuellement disponibles.

Source : [ADIAZINE 500 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66265330/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66265330 ; date d'AMM : 1998-03-12 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sulfadiazine-1 -->

## Cytotoxicité

Cette section est omise : la sulfadiazine n'est pas un médicament antinéoplasique.

---

## Considérations de Sécurité

**Contre-indications issues du graphe de connaissances** (et non du texte de la notice) :
- Maladies hématologiques : anémie (dont macrocytaire et par carence en folates), anémie aplasique, agranulocytose, neutropénie, leucopénie, thrombopénie
- Déficit en G6PD
- Porphyries
- Atteintes rénales et hépatiques, maladie de la vésicule biliaire, obstruction des voies urinaires, pyourètre
- Asthme (intrinsèque et allergique)
- Statut d'acétyleur lent
- Autres : cystinurie, galactosémie, glycogénose

**Interactions médicamenteuses** : 82 interactions sont recensées, dont celles de niveau modéré suivantes :
- Antidiabétiques : sulfonylurées (chlorpropamide, glimépiride, glipizide, glibenclamide, tolazamide), glinides (répaglinide, natéglinide) et nombreuses insulines (asparte, dégludec, détémir, glargine, glulisine, lispro, humaine) ; risque d'hypoglycémie
- Balsalazide, acide picosulfurique, naltrexone

Les mises en garde détaillées de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le lien mécanistique est plausible, mais aucune preuve directe n'existe pour la sulfadiazine dans la pneumocystose : la littérature est composée de revues générales, et les données portent surtout sur le sulfaméthoxazole. Le traitement de référence (triméthoprime-sulfaméthoxazole) est déjà établi.
- La deuxième prédiction (kératoconjonctivite ponctuée épithéliale, score 0,9936) ne repose sur aucun essai ni publication (niveau L5). Elle est également en attente (Hold), sans lien antimicrobien plausible, car cette affection est souvent virale.

<!-- review:begin fr-lic-20261106-sulfadiazine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le traitement de référence (triméthoprime-sulfaméthoxazole) est déjà établi. / L'unique AMM française est annulée, ce qui limite le développement pratique. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sulfadiazine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications issues de la notice ANSM (lacune bloquante pour le dépistage de sécurité)
- Les données détaillées sur le mécanisme d'action (DrugBank)
- Des données comparatives sulfadiazine versus triméthoprime-sulfaméthoxazole dans la pneumocystose, ou un essai clinique dédié
- Une analyse de faisabilité tenant compte de la disponibilité du produit en France

<!-- review:begin fr-lic-20261201s-sulfadiazine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Une analyse de faisabilité tenant compte de l'absence de produit commercialisé en France » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-sulfadiazine-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « L'unique AMM française est annulée, ce qui limite le développement pratique » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 66265330 (ADIAZINE 500 mg) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91) |
| 2026-12-01 | « absence de produit commercialisé » → disponibilité du produit | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ADIAZINE 500 mg, comprimé est citée | Section sourcée ajoutée | [ADIAZINE 500 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66265330/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

