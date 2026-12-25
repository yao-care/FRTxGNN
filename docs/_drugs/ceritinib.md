---
layout: default
title: Ceritinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 154
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "ceritinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "junctional epidermolysis bullosa"]
description: "Ceritinib : nouvelle indication prédite, Fibromatose gingivale (fibromatosis, gingival) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Ceritinib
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

## Ceritinib: Fibromatose gingivale (fibromatosis, gingival)
{: .text-alpha }

## Résumé en Une Phrase

Ceritinib est un inhibiteur de la kinase ALK, initialement utilisé pour le traitement du cancer bronchique non à petites cellules (CBNPC) ALK-positif.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **fibromatose gingivale**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **aucune publication** ne la soutiennent actuellement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Fibromatose gingivale (fibromatosis, gingival) |
| Score de Prédiction TxGNN | 0.9986 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ceritinib (traduction non officielle) : « Le céritinib est un inhibiteur de kinases. Les cibles de l'inhibition par le céritinib identifiées dans des essais biochimiques ou cellulaires à des concentrations cliniquement pertinentes comprennent ALK, le récepteur du facteur de croissance analogue à l'insuline de type 1 (IGF-1R), le récepteur de l'insuline (InsR) et ROS1. » Texte original en anglais : "Ceritinib is a kinase inhibitor. Targets of ceritinib inhibition identified in either biochemical or cellular assays at clinically relevant concentrations include ALK, insulin-like growth factor 1 receptor (IGF-1R), insulin receptor (InsR), and ROS1." ([DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e), version du 2026-10-28 ; consulté le 2026-11-19). Sur la base des informations connues, ceritinib est un inhibiteur de tyrosine kinase ciblant ALK (et, selon la littérature, également IGF-1R, FAK et ROS1). Son efficacité a été démontrée dans le CBNPC avec réarrangement ALK, notamment dans l'essai de phase 3 ASCEND-4.

Pour la fibromatose gingivale, **aucun lien mécanistique n'est étayé par les données compilées**. Le score élevé du modèle (0,9986) est une prédiction seule. La voie ALK n'a pas de rôle documenté dans cette maladie, qui est une affection gingivale héréditaire. La similarité avec l'indication d'origine n'a pas été évaluée.

À titre de comparaison, parmi les dix prédictions les mieux classées, plusieurs concernent des tumeurs pulmonaires (carcinome du hile pulmonaire, tumeur du sillon pulmonaire). Elles recoupent l'indication existante du CBNPC et ne constituent pas de véritables signaux de repositionnement. Une seule piste présente un soutien indirect : la tumeur germinale pulmonaire (niveau L4, « question de recherche »), pour laquelle la littérature montre l'activité de ceritinib sur des tumeurs ALK-altérées hors CBNPC (glioblastome, neuroblastome). Ce soutien ne concerne pas les tumeurs germinales elles-mêmes.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la fibromatose gingivale.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66958808 | ZYKADIA 150 mg, gélule | Gélule | NOVARTIS EUROPHARM (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-ceritinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZYKADIA 150 mg, gélule (code CIS 66958808), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Zykadia en monothérapie est indiqué en première ligne de traitement du cancer bronchique non à petites cellules (CBNPC) avancé avec réarrangement du gène anaplastic lymphoma kinase (ALK- positif) chez les patients adultes.
> Zykadia en monothérapie est indiqué dans le traitement du cancer bronchique non à petites cellules (CBNPC) avancé avec réarrangement du gène anaplastic lymphoma kinase (ALK-positif) chez les patients adultes préalablement traités par crizotinib.

Source : [ZYKADIA 150 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zykadia-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 66958808 ; date d'AMM : 2015-05-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ceritinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de tyrosine kinase ALK) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Fonction hépatique et ECG (intervalle QT), d'après la littérature récupérée ; autres paramètres : voir la notice |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 629 interactions sont recensées. Parmi celles listées dans les données compilées, deux sont de niveau **majeur** : la **triamcinolone** et le **budésonide**. Les autres sont de niveau modéré, notamment les antiacides et inhibiteurs de la sécrétion gastrique (famotidine, ranitidine, oméprazole, rabéprazole), des corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone), des antidiabétiques (metformine, pioglitazone, alogliptine, acarbose, canagliflozine, albiglutide), le lopéramide, l'aprépitant et le bisacodyl.
- **Signaux de sécurité issus de la littérature** : allongement de l'intervalle QT, hypersensibilité (cas rapporté de pneumopathie infiltrante diffuse avec péricardite et épanchement pleural) et toxicités cardiaques des inhibiteurs de tyrosine kinase.

Les mises en garde et contre-indications officielles n'ont pas pu être récupérées. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la fibromatose gingivale repose uniquement sur le modèle (L5), sans essai clinique, sans littérature et sans lien mécanistique documenté.

<!-- review:begin fr-lic-20261106-ceritinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour la fibromatose gingivale repose uniquement sur le modèle (L5), sans essai clinique, sans littérature et sans lien mécanistique documenté. De plus, l'AMM française est annulée et le profil d'interactions est lourd, ce qui rend difficile de justifier un traitement systémique par inhibiteur de kinase sans données à l'appui. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ceritinib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action de ceritinib (DrugBank) et analyse du lien éventuel entre la voie ALK et la fibromatose gingivale
- Mises en garde et contre-indications officielles (notice de l'ANSM), indispensables avant tout examen de sécurité
- Recherche ciblée d'études précliniques ou de cas cliniques dans cette indication
- Évaluation de la faisabilité de la voie d'administration et de la situation réglementaire
- Piste alternative à explorer en priorité : vérifier si certaines tumeurs germinales pulmonaires portent des altérations d'ALK

<!-- review:begin fr-lic-20261106-ceritinib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Évaluation de la faisabilité de la voie d'administration et de la situation réglementaire (AMM annulée) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ceritinib-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et le profil d'interactions est lourd, ce qui rend difficile de justifier un traitement systémique par  » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZYKADIA 150 mg, gélule est citée | Section sourcée ajoutée | [ZYKADIA 150 mg, gélule — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zykadia-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

