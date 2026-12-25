---
layout: default
title: Primaquine
parent: Prédiction du modèle uniquement (L5)
nav_order: 630
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Primaquine : nouvelle indication prédite, Myiase (niveau de preuve L5). Indication d'origine : Paludisme à Plasmodium vivax"
monitor_inn: "primaquine"
predicted_indications: ["myiasis", "furuncular myiasis", "wound myiasis", "creeping myiasis", "toxoplasmosis", "nocardiosis", "pneumocystosis"]
---

# Primaquine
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

## Primaquine : Du paludisme à *Plasmodium vivax* à la myiase
{: .text-alpha }

## Résumé en Une Phrase

La primaquine est un antipaludique de la famille des 8-aminoquinoléines, initialement utilisé dans le traitement du paludisme à *Plasmodium vivax*.
Le modèle TxGNN prédit qu'elle pourrait être efficace contre la **myiase** (infestation par des larves de mouches), avec un score très élevé.
Cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **aucune publication** ne la soutiennent actuellement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Paludisme à *Plasmodium vivax* |
| Nouvelle Indication Prédite | Myiase |
| Score de Prédiction TxGNN | 0,9976 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Primaquine (traduction non officielle) : « Le phosphate de primaquine est un médicament antipaludique de la classe des 8-aminoquinoléines. Le mécanisme d'action n'a pas été entièrement établi. Les principales hypothèses sont une inhibition du système mitochondrial des parasites dormants et un stress oxydatif généré par des métabolites réactifs dans les cellules infectées. » Texte original en anglais : "Primaquine phosphate is an 8-aminoquinoline antimalarial drug. The mechanism of action has not been fully established. The major assumptions are an inhibition of the mitochondrial system of dormant parasites, and an oxidative stress generated through reactive metabolites in infected cells." ([DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59), version du 2026-02-11 ; consulté le 2026-11-19). D'après les informations connues, la primaquine appartient à la classe des 8-aminoquinoléines. Son efficacité est établie dans le paludisme à *P. vivax*, notamment contre les formes hépatiques dormantes (hypnozoïtes), et elle bloque aussi la transmission en agissant sur les gamétocytes. Rien dans les données disponibles n'indique qu'un mécanisme similaire s'applique à la myiase.

La myiase est une infestation par des larves de diptères, c'est-à-dire un ectoparasitisme. Elle est très éloignée du paludisme, qui est une infection à protozoaire. Aucune activité de la primaquine contre ces larves n'est étayée par les données compilées pour ce rapport.

Le score élevé attribué par le modèle TxGNN (deep learning) (0,9976) peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ou clinique indépendante. Les sous-types de myiase (furonculeuse, des plaies, rampante) ont des scores quasi identiques (0,9973). Cela suggère une propagation à partir du terme parent plutôt que des signaux distincts. Cette prédiction doit être considérée comme une hypothèse purement computationnelle.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62907143 | PRIMAQUINE SANOFI 15 mg, comprimé pelliculé | Comprimé | SANOFI WINTHROP INDUSTRIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-primaquine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PRIMAQUINE SANOFI 15 mg, comprimé pelliculé (code CIS 62907143), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> PRIMAQUINE SANOFI est indiqué chez l’adulte et l’enfant pesant 50 kg ou plus dans le traitement radical (prévention des rechutes) du paludisme à Plasmodium vivax et Plasmodium ovale à la suite d’un traitement schizonticide érythrocytaire (voir rubrique 4.2).
> Il est nécessaire, lors de la prescription d'antipaludiques en général, de prendre en compte les recommandations des autorités sanitaires nationales et internationales concernant l'évolution des chimiorésistances.

Source : [PRIMAQUINE SANOFI 15 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62907143/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62907143 ; date d'AMM : 2024-05-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-primaquine-1 -->

## Considérations de Sécurité

- **Contre-indications (issues du graphe de connaissances, et non du texte de la notice)** : neutropénie, agranulocytose, déficit en G6PD, anémie hémolytique, méthémoglobinémie par déficit en méthémoglobine réductase, galactosémie, cystinurie, glycogénose, déficit en pyruvate déshydrogénase E3. Le déficit en G6PD et le risque hémolytique sont les points les plus critiques pour cette molécule.
- **Interactions médicamenteuses** : 278 interactions sont recensées, ce qui représente une charge élevée.
  - Interaction **majeure** : dolasétron.
  - Interactions **modérées**, parmi les principales : clarithromycine, lévofloxacine, ondansétron, granisétron, palonosétron, alosétron, famotidine, lopéramide, ainsi que plusieurs laxatifs (bisacodyl, picosulfate, lactulose, lactitol, polyéthylène glycol, citrate de magnésium, sulfate de sodium, glycérine, huile de ricin).
  - Interaction **mineure** : métronidazole.

Les mises en garde et contre-indications issues de la notice de l'ANSM n'ont pas pu être obtenues. Veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la myiase est de niveau L5 : aucun essai clinique, aucune publication, aucun mécanisme plausible, et un score vraisemblablement hérité de l'ontologie. De plus, la primaquine (AMM 62907143 ; statut des AMM en France : voir l'Aperçu rapide), présente un profil de sécurité exigeant (hémolyse, G6PD).

<!-- review:begin fr-lic-20261112-primaquine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « la primaquine n'a actuellement plus d'AMM valide en France et présente » D'après la BDPM (données du 2026-11-09), la primaquine dispose d'une AMM active (62907143, phosphate de primaquine). Mis à jour le 2026-12-01 : nombres et statuts d'AMM écrits en dur retirés ; l'état à jour figure dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261112-primaquine-1 -->

**Autres prédictions du modèle, à titre d'information :**
- **Pneumocystose** : l'association clindamycine/primaquine est une option de seconde ligne dans la pneumonie à *Pneumocystis jirovecii* légère à modérée. Elle s'appuie sur un essai de phase 3 (NCT00000640, 290 patients) et sur des revues et recommandations. Elle serait de niveau L1 avec la mention « Proceed with Guardrails » (dépistage G6PD obligatoire, usage en association, seconde ligne uniquement). Un essai de phase 4 (NCT07357103) n'a pas encore commencé à recruter.
- **Toxoplasmose** : niveau L4. Il existe une plausibilité biologique, mais seulement des revues générales et aucun essai.
- **Nocardiose** : niveau L5, sans fondement mécanistique.
- **Paludisme** : il s'agit de l'indication d'origine, confirmée par de nombreux essais, et non d'un repositionnement.

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir la notice de l'ANSM (mises en garde et contre-indications), dont l'absence bloque le criblage de sécurité.
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank) pour analyser un éventuel lien mécanistique.
- Pour la myiase, disposer d'au moins des données précliniques ou de séries de cas avant d'envisager une évaluation. Il serait plus pertinent de prioriser la pneumocystose.
- Vérifier la disponibilité réelle du produit en France.

<!-- review:begin fr-lic-20261106-primaquine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier la disponibilité réelle du produit en France, l'AMM étant abrogée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-primaquine-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « l'AMM étant abrogée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | La primaquine a une AMM active en France | Corrigé (révisé le 2026-12-01 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PRIMAQUINE SANOFI 15 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [PRIMAQUINE SANOFI 15 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62907143/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

