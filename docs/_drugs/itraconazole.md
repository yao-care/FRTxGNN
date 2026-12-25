---
layout: default
title: Itraconazole
parent: Prédiction du modèle uniquement (L5)
nav_order: 418
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Itraconazole : nouvelle indication prédite, Pneumocystose (niveau de preuve L5). Indication d'origine : Mycoses systémiques (candidose œsophagienne, candidémie…"
monitor_inn: "ITRACONAZOLE"
predicted_indications: ["pneumocystosis"]
---

# Itraconazole
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Itraconazole : Des Mycoses Systémiques à la Pneumocystose
{: .text-alpha }

## Résumé en Une Phrase

L'itraconazole est un antifongique azolé, initialement utilisé pour traiter plusieurs mycoses (candidose œsophagienne, histoplasmose, aspergillose, blastomycose, sporotrichose, etc.).
Le modèle TxGNN le prédit comme potentiellement efficace pour la **pneumocystose**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** n'est enregistré et la littérature disponible ne documente pas d'efficacité de l'itraconazole contre *Pneumocystis*.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Mycoses systémiques (candidose œsophagienne, candidémie, histoplasmose, aspergillose, blastomycose, sporotrichose, etc.) |
| Nouvelle Indication Prédite | Pneumocystose |
| Score de Prédiction TxGNN | 0,9934 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Itraconazole (traduction non officielle) : « Des études in vitro ont démontré que l'itraconazole inhibe la synthèse de l'ergostérol dépendante du cytochrome P450, qui est un composant vital des membranes cellulaires fongiques. » Texte original en anglais : "In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes." ([DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0), version du 2026-07-13 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, l'itraconazole inhibe l'enzyme fongique CYP51 (lanostérol 14-alpha-déméthylase), bloquant ainsi la synthèse de l'ergostérol, composant essentiel de la membrane des champignons.

Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre la pneumocystose et d'autres infections fongiques opportunistes déjà traitées par l'itraconazole (histoplasmose, aspergillose). Il ne constitue pas une preuve biologique, ni un lien mécanistique démontré.

Le lien mécanistique direct est en réalité peu plausible : *Pneumocystis jirovecii* ne contient que peu ou pas d'ergostérol et utilise principalement du cholestérol dans sa membrane. Une cible de type azole n'est donc pas un bon ajustement. Cette prédiction doit être considérée avec une grande prudence.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Les publications recensées sont majoritairement des revues et des rapports de cas, sans étude démontrant l'efficacité de l'itraconazole dans la pneumocystose. Sélection des plus pertinentes :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | Essai randomisé, double aveugle (phase III) | HIV Medicine | Prophylaxie par itraconazole contre les infections fongiques profondes chez des patients VIH ; l'extrait ne mentionne pas la pneumocystose |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Revue | BMJ Clinical Evidence | Prophylaxie primaire et secondaire des infections opportunistes au cours du VIH |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revue | Drugs | Traitement et prophylaxie des infections protozoaires systémiques, dont *P. carinii* |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Revue | Clin Infect Dis | Prophylaxie antimicrobienne en neutropénie fébrile ; le cotrimoxazole est efficace contre *P. carinii* |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Revue | Curr Clin Top Infect Dis | Prophylaxie et traitement des infections chez les greffés de moelle osseuse |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Revue | Semin Respir Infect | Infections après transplantation pulmonaire |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Revue | Clin Pharmacokinet | Pénétration pulmonaire des antifongiques et autres anti-infectieux |
| [36891307](https://pubmed.ncbi.nlm.nih.gov/36891307/) | 2023 | Rapport de cas | Front Immunol | Co-infection *T. marneffei* et *P. jirovecii* chez un enfant porteur d'une mutation STAT1 |

Remarque : plusieurs références (histoplasmose chez des patients atteints de SIDA, par exemple) concernent d'autres infections que la pneumocystose. Les revues citées indiquent que le traitement de référence est le cotrimoxazole, et non un azolé.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60738303 | ITRACONAZOLE VIATRIS 100 mg, gélule | Gélule | VIATRIS SANTE | Active |
| 69662344 | ITRACONAZOLE TEVA 100 mg, gélule | Gélule | TEVA SANTE | Active |
| 69998156 | SPORANOX 10 mg/mL, solution buvable | Solution buvable | JANSSEN CILAG | Active |
| 62469613 | SPORANOX 100 mg, gélule | Gélule | JANSSEN CILAG | Active |
| 66188581 | ITRACONAZOLE SANDOZ 100 mg, gélule | Gélule | SANDOZ | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le texte des indications approuvées n'est pas disponible dans les données compilées.

<!-- review:begin fr-lsmpc-20261225-itraconazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ITRACONAZOLE VIATRIS 100 mg, gélule (code CIS 60738303), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Mycoses superficielles
> · Kératites fongiques notamment à Aspergillus.
> · Dermatomycoses : Pityriasis versicolor, dermatophyties cutanées incluant les zones fortement kératinisées telles que le pied d’athlète (tinea pedis) et le tinea manus palmaire : lorsque ces infections ne peuvent être traitées localement du fait de l'étendue des lésions ou de la résistance aux traitements antifongiques habituels.

Source : [ITRACONAZOLE VIATRIS 100 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60738303/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60738303 ; date d'AMM : 2006-10-02 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-itraconazole-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie, et non texte de la notice) : syndrome du QT long (y compris familial), torsades de pointes, insuffisance cardiaque congestive, cardiomyopathies, cardiopathie ischémique et maladie coronarienne, valvulopathies, insuffisance rénale, maladie hépatique et atteinte hépatique d'origine médicamenteuse, BPCO, neuropathie périphérique, hypokaliémie, hypercalcémie, trouble de la vue et surdité.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Majeures : lopéramide, triamcinolone, budésonide.
  - Modérées : famotidine, ranitidine, cimétidine, rabéprazole, oméprazole (réduction possible de l'absorption), hydrocortisone, dexaméthasone, bétaméthasone, alosétron, aprépitant.
  - Mineures : metformine, pioglitazone, chlorpropamide, amphotéricine B.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique, et le mécanisme d'action de l'itraconazole est peu compatible avec la biologie de *Pneumocystis*. Le traitement de référence reste le cotrimoxazole. Par ailleurs, le médicament est commercialisé en France, avec 5 AMM valides sur 5.

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications officielles de la notice de l'ANSM (lacune bloquante pour l'évaluation de sécurité).
- Les données curées sur le mécanisme d'action (DrugBank).
- Des données précliniques ou cliniques spécifiques montrant une activité de l'itraconazole contre *Pneumocystis*.
- Une clarification de la situation réglementaire en France et de la disponibilité des voies d'administration.

<!-- review:begin fr-lic-20261106-itraconazole-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une clarification de la situation réglementaire en France (AMM toutes annulées) et de la disponibilité des voies d'administration. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-itraconazole-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM toutes annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ITRACONAZOLE VIATRIS 100 mg, gélule est citée | Section sourcée ajoutée | [ITRACONAZOLE VIATRIS 100 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60738303/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

