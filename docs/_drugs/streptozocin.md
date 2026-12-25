---
layout: default
title: Streptozocin
parent: Prédiction du modèle uniquement (L5)
nav_order: 715
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Streptozocin : nouvelle indication prédite, Sclérose en plaques récurrente-rémittente (niveau de preuve L5). Indication d'origine : Non renseignée dans l'AMM disponible"
monitor_inn: "streptozocin"
predicted_indications: ["relapsing-remitting multiple sclerosis", "small cell lung carcinoma", "pulmonary blastoma", "well-differentiated fetal adenocarcinoma of the lung", "hereditary breast ovarian cancer syndrome", "primary pulmonary lymphoma", "lymphosarcoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma"]
---

# Streptozocin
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

## Streptozocine : De l'indication originale non renseignée à la sclérose en plaques récurrente-rémittente
{: .text-alpha }

## Résumé en Une Phrase

La streptozocine est un agent alkylant de la famille des nitrosourées. Elle figure dans la BDPM sous le nom ZANOSAR. Le texte de l'indication approuvée n'est pas disponible dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **sclérose en plaques récurrente-rémittente**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

<!-- review:begin fr-lic-20261106-streptozocin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Elle est commercialisée en France sous le nom ZANOSAR, et son autorisation de mise sur le marché (AMM) y est aujourd'hui annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Mis à jour le 2026-12-01 : nombres et statuts d'AMM écrits en dur retirés ; l'état à jour figure dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-streptozocin-1 -->

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans l'AMM disponible |
| Nouvelle Indication Prédite | Sclérose en plaques récurrente-rémittente |
| Score de Prédiction TxGNN | 0,9997 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Streptozocin est (traduction non officielle) : « Inhibiteur de l'ADN ». Texte original en anglais : "DNA inhibitor" ([ChEMBL CHEMBL1977579 (streptozocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1977579), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, la streptozocine est un agent alkylant de la famille des nitrosourées. Elle est captée de façon sélective par les cellules bêta du pancréas via le transporteur GLUT2 et est cytotoxique. Son usage classique concerne les tumeurs neuroendocrines du pancréas.

Un argument théorique pourrait être une action immunosuppressive ou une déplétion lymphocytaire, comme pour d'autres agents cytotoxiques utilisés dans la sclérose en plaques. Cependant, aucun lien mécanistique direct n'est étayé par les données compilées. Le profil de toxicité de la streptozocine (néphrotoxicité, effet diabétogène) rend cette piste peu plausible.

Le score TxGNN élevé reflète donc une prédiction du modèle, sans soutien clinique ni bibliographique.

### Autres indications prédites (pour information)

| Rang | Maladie prédite | Score TxGNN | Niveau de preuve | Remarque |
|------|------|------|------|------|
| 2 | Carcinome pulmonaire à petites cellules | 0,9997 | L5 | Lien indirect via la différenciation neuroendocrine ; 2 publications non spécifiques au CPPC |
| 3 | Blastome pulmonaire | 0,9997 | L5 | Prédiction informatique seule |
| 4 | Adénocarcinome fœtal bien différencié du poumon | 0,9996 | L5 | Variant très rare, aucune donnée |
| 5 | Syndrome héréditaire de cancer du sein et de l'ovaire | 0,9996 | L5 | Syndrome de prédisposition, pas un type tumoral |
| 6 | Lymphome pulmonaire primitif | 0,9996 | L5 | Rationnel de classe seulement |
| 7 | Lymphosarcome | 0,9995 | L5 | Terme ancien pour lymphome non hodgkinien |
| 8 | Rhabdomyosarcome | 0,9995 | L5 | Rationnel de classe (agents alkylants) |
| 9 | Rhabdomyosarcome embryonnaire paraméningé | 0,9995 | L5 | Sous-type du rang 8 |
| 10 | Rhabdomyosarcome embryonnaire des voies biliaires extrahépatiques | 0,9994 | L5 | Forme extrêmement rare |

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la sclérose en plaques récurrente-rémittente.

À titre indicatif, deux publications concernent la deuxième indication prédite (carcinome pulmonaire à petites cellules). Elles ne portent pas spécifiquement sur cette maladie :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [25841679](https://pubmed.ncbi.nlm.nih.gov/25841679/) | 2013 | Revue | Chinese Clinical Oncology | Panorama des traitements émergents des tumeurs neuroendocrines du pancréas |
| [12115345](https://pubmed.ncbi.nlm.nih.gov/12115345/) | 2002 | Préclinique/Expérimental | Cancer | La 7-hydroxytryptophane, agent cytotoxique pour les carcinoïdes et tumeurs sécrétant de la sérotonine ; les chimiothérapies conventionnelles, dont la streptozocine, ont donné des résultats décevants |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63371175 | ZANOSAR 1 g, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ESTEVE PHARMACEUTICALS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-streptozocin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZANOSAR 1 g, poudre pour solution à diluer pour perfusion (code CIS 63371175), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ZANOSAR est indiqué dans le traitement systémique des patients adultes atteints de tumeurs neuroendocrines bien différenciées G1 ou G2, avancées ou métastatiques, évolutives et/ou symptomatiques, inopérables, d'origine pancréatique, en association avec le 5-Fluorouracile (voir rubrique 5.1).

Source : [ZANOSAR 1 g, poudre pour solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63371175/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63371175 ; date d'AMM : 2018-06-07 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-streptozocin-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (agent alkylant, nitrosourée) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Fonction rénale, fonction hépatique, glycémie, numération formule sanguine (NFS) : à confirmer selon la notice |
| Protection de Manipulation | Suivre les réglementations de manipulation des médicaments cytotoxiques |

---

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : maladie rénale, maladie hépatique, maladie de la vésicule biliaire, thrombopénie, leucopénie, anémie (dont anémie macrocytaire), maladie de la coagulation, diabète et acidocétose diabétique, maladies infectieuses (dont infections fongiques et dermatophytose), pyourétère.
- **Interactions médicamenteuses** : 162 interactions recensées. Parmi les principales :
  - **Majeures** : produits de contraste iodés (iothalamique, diatrizoate, iopromide, iopamidol, iohexol, iodipamide, iodixanol, ioversol, ioxilan), déférisone, samarium (153Sm) lexidronam.
  - **Modérées** : palifermine, chlorure de strontium-89, mercaptopurine, roflumilast, chloramphénicol, zidovudine, anatoxine tétanique.
  - **Mineure** : lévofloxacine.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication. Le mécanisme est peu plausible et le profil de toxicité (néphrotoxicité, effet diabétogène, nombreuses contre-indications) est défavorable.
- Le blocage sur les données de sécurité de la notice empêche de passer au criblage de sécurité.

<!-- review:begin fr-lic-20261106-streptozocin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le blocage sur les données de sécurité de la notice empêche de passer au criblage de sécurité. L'AMM française est de plus annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-streptozocin-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications issues de la notice (ANSM)
- Les données détaillées sur le mécanisme d'action (DrugBank)
- Des données précliniques ou de mécanisme pour la sclérose en plaques
- Une comparaison avec les traitements de référence, ainsi qu'une réévaluation des indications oncologiques mieux étayées (tumeurs neuroendocrines)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-01 | Supprimé : « et son autorisation de mise sur le marché (AMM) y est aujourd'hui annulée » | Corrigé (révisé le 2026-12-01 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « L'AMM française est de plus annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1977579 (streptozocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1977579) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZANOSAR 1 g, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [ZANOSAR 1 g, poudre pour solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63371175/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

