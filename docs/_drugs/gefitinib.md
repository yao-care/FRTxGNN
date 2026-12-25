---
layout: default
title: Gefitinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 357
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "gefitinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
description: "Gefitinib : nouvelle indication prédite, Fibromatose gingivale (fibromatosis, gingival) (niveau de preuve L5). En France, AMM dans la BDPM : 10 (valides : 6)"
---

# Gefitinib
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

## Gefitinib: Fibromatose gingivale (fibromatosis, gingival)
{: .text-alpha }

## Résumé en Une Phrase

Le géfitinib est un inhibiteur de la tyrosine kinase de l'EGFR, initialement utilisé pour traiter le cancer bronchique non à petites cellules (CBNPC) et le cancer du poumon.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **fibromatose gingivale**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Fibromatose gingivale (fibromatosis, gingival) |
| Score de Prédiction TxGNN | 0.9989 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 6 sur 10) |
| Nombre d'AMM | 10 (valides : 6) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Gefitinib (traduction non officielle) : « Le récepteur du facteur de croissance épidermique (EGFR) est exprimé à la surface des cellules normales comme des cellules cancéreuses et joue un rôle dans les processus de croissance et de prolifération cellulaires. Certaines mutations activatrices de l'EGFR (délétion de l'exon 19 ou mutation ponctuelle L858R de l'exon 21) au sein des cellules de CPNPC ont été identifiées comme contribuant à favoriser la croissance des cellules tumorales, à bloquer l'apoptose, à augmenter la production de facteurs angiogéniques et à faciliter les processus de métastase. […] Le géfitinib inhibe de façon réversible l'activité kinase de l'EGFR de type sauvage et de certaines formes porteuses de mutations activatrices, empêchant l'autophosphorylation des résidus tyrosine associés au récepteur, inhibant ainsi la signalisation en aval et bloquant la prolifération dépendante de l'EGFR. » Texte original en anglais : "The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation." ([DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41), version du 2023-02-28 ; consulté le 2026-11-19). Sur la base des informations connues, le géfitinib est un inhibiteur sélectif de la tyrosine kinase du récepteur du facteur de croissance épidermique (EGFR). Son efficacité dans le CBNPC porteur de mutations activatrices de l'EGFR est établie.

Un lien hypothétique pourrait passer par la signalisation EGFR/ErbB dans la prolifération des fibroblastes, qui intervient dans la fibromatose gingivale. Ce lien reste toutefois **spéculatif** : aucune donnée ne l'étaye, et la parenté avec l'indication d'origine (une tumeur maligne du poumon) est faible.

Le score élevé (0,9989) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre des maladies apparentées, et non une preuve biologique ou clinique. Il doit être interprété avec prudence.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné dans les données compilées.

<!-- review:begin fr-lic-20261106-gefitinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 8 AMM suivantes sont toutes annulées ; le texte d'indication approuvée n'est pas renseigné dans les données compilées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-gefitinib-1 -->

<!-- review:begin fr-lic-20261106-gefitinib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Trois autres AMM annulées existent (IRESSA 250 mg, GEFITINIB BIOGARAN 250 mg, GEFITINIB ARROW 250 mg). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-gefitinib-2 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65070509 | GEFITINIB EG 250 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66530743 | GEFITINIB SANDOZ 250 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 61571533 | GEFITINIB TEVA 250 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (PAYS-BAS) | Active |
| 67522920 | GEFITINIB ZENTIVA 250 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 60457263 | IRESSA 250 mg, comprimé pelliculé | Comprimé pelliculé | ASTRAZENECA AB | Active |
| 69135922 | GEFITINIB BIOGARAN 250 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 68862107 | GEFITINIB ACCORD 250 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Archivée |
| 67725963 | GEFITINIB ARROW 250 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Archivée |
| 62649604 | GEFITINIB KRKA 250 mg, comprimés pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Abrogée |
| 65648219 | GEFITINIB MYLAN 250 mg, comprimé pelliculé | Comprimé pelliculé | MYLAN PHARMACEUTICALS (IRLANDE) | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-gefitinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de GEFITINIB TEVA 250 mg, comprimé pelliculé (code CIS 61571533), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> GEFITINIB TEVA est indiqué en monothérapie chez les adultes dans le traitement du cancer bronchique non à petites cellules (CBNPC) localement avancé ou métastatique avec mutations activatrices de l’EGFR-TK (voir rubrique 4.4).

Source : [GEFITINIB TEVA 250 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61571533/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61571533 ; date d'AMM : 2018-10-18 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-gefitinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de tyrosine kinase de l'EGFR) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Fonction hépatique ; surveillance respiratoire (risque de pneumopathie interstitielle) |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie hépatique, maladie de la vésicule biliaire, pneumopathie interstitielle, fibrose pulmonaire, fibrose pulmonaire post-inflammatoire.
- **Interactions médicamenteuses** : 349 interactions recensées. Parmi les principales, de niveau modéré : antiacides et inhibiteurs de la sécrétion gastrique (famotidine, ranitidine, cimétidine, nizatidine, oméprazole, ésoméprazole, lansoprazole, dexlansoprazole, pantoprazole, rabéprazole), clarithromycine, aprépitant, dexaméthasone, naltrexone, miconazole, clotrimazole, troglitazone. Le calcitriol et le glimépiride sont signalés avec un niveau inconnu.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice, le texte réglementaire n'ayant pas pu être obtenu.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication.
- Le profil de toxicité cutanée et pulmonaire connu du géfitinib, ainsi que l'absence d'AMM valide en France, renforcent la prudence.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (MOA), à interroger via DrugBank
- Notice ANSM (mises en garde et contre-indications), bloquante pour le criblage de sécurité
- Données précliniques montrant un rôle de l'EGFR dans la fibromatose gingivale
- Revue systématique de la littérature et des registres d'essais pour confirmer l'absence de données
- Évaluation de la voie d'administration et de la formulation adaptées à cette indication

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es 8 AMM suivantes sont toutes annulées ; l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Trois autres AMM annulées existent (IRESSA 250 mg, GEFITINIB BIOGARAN 250 mg, GEFITINIB ARROW 250 mg) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de GEFITINIB TEVA 250 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [GEFITINIB TEVA 250 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61571533/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

