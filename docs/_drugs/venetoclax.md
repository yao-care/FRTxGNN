---
layout: default
title: Venetoclax
parent: Prédiction du modèle uniquement (L5)
nav_order: 808
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "venetoclax"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
description: "Venetoclax : nouvelle indication prédite, Hodgkins lymphoma (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Venetoclax
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Venetoclax: Hodgkins lymphoma
{: .text-alpha }

## Résumé en Une Phrase

Le vénétoclax est un inhibiteur sélectif de BCL-2, initialement associé dans les données compilées à la leucémie lymphoblastique/lymphocytaire aiguë et au syndrome de Richter.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **leucémie lymphoïde chronique / lymphome lymphocytique à petites cellules avec hypermutation somatique d'IGHV**, mais **aucun essai clinique ni aucune publication** ne soutient spécifiquement cette entrée.
Cette prédiction reflète surtout une association déjà connue avec la LLC, et non un véritable signal de repositionnement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hodgkins lymphoma |
| Score de Prédiction TxGNN | 0.9951 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Venetoclax (traduction non officielle) : « Le vénétoclax est un inhibiteur sélectif de BCL-2, une protéine anti-apoptotique, de type petite molécule et biodisponible par voie orale. Une surexpression de BCL-2 a été mise en évidence dans les cellules de LLC et de LAM, où elle favorise la survie des cellules tumorales, et a été associée à une résistance aux agents de chimiothérapie. » Texte original en anglais : "Venetoclax is a selective and orally bioavailable small-molecule inhibitor of BCL-2, an anti-apoptotic protein. Overexpression of BCL-2 has been demonstrated in CLL and AML cells where it mediates tumor cell survival and has been associated with resistance to chemotherapeutics." ([DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018), version du 2026-05-20 ; consulté le 2026-11-19). Sur la base des informations connues, le vénétoclax inhibe la protéine anti-apoptotique BCL-2, qui est surexprimée dans la LLC/SLL. Il restaure ainsi la mort cellulaire programmée des cellules malignes.

Le sous-type prédit (IGHV muté) est biologiquement un sous-ensemble de la LLC, avec un pronostic généralement plus favorable. Une justification mécanistique est donc plausible. Toutefois, le vénétoclax est déjà établi dans la LLC en général : le score TxGNN élevé traduit l'association connue avec la LLC plutôt qu'une preuve nouvelle.

Le lien de similarité avec l'indication originale n'a pas été évalué dans les données disponibles.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement pour cette indication précise.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour cette indication précise.

*Remarque : pour le sous-type voisin « LLC/SLL pré-germinale », une seule publication est liée (PMID 35158929, 2022, revue *Cancers*), portant sur la structure et la fonction du récepteur B tumoral, sans donnée sur un traitement par vénétoclax.*

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64449755 | VENCLYXTO 50 mg, comprimé pelliculé | Comprimé pelliculé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 63696471 | VENCLYXTO 100 mg, comprimé pelliculé | Comprimé pelliculé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 62598280 | VENCLYXTO 10 mg, comprimé pelliculé | Comprimé pelliculé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-venetoclax-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VENCLYXTO 10 mg, comprimé pelliculé (code CIS 62598280), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Venclyxto est indiqué pour le traitement des patients adultes atteints d’une leucémie lymphoïde chronique (LLC) non précédemment traités :
> • en association avec l’acalabrutinib avec ou sans obinutuzumab
> • en association avec l’obinutuzumab (voir rubrique 5.1)
> • en association avec l’ibrutinib

Source : [VENCLYXTO 10 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/venclyxto-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62598280 ; date d'AMM : 2016-12-05 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-venetoclax-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de BCL-2) |
| Risque de Myélosuppression | Réel selon la littérature (neutropénie, thrombopénie) ; niveau exact non quantifié dans les données compilées |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | NFS, fonction hépatique et rénale, surveillance du syndrome de lyse tumorale (signalé dans la littérature) |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 299 interactions recensées. Parmi celles affichées, les interactions de niveau **majeur** concernent : aprépitant, dexaméthasone, clarithromycine, éliglustat, rolapitant, fidaxomicine, cobicistat, déféripone et lexidronam de samarium (153Sm). Des interactions de niveau modéré concernent notamment : alvimopan, lopéramide, cimétidine, naldémédine, métréleptine, miconazole, rifaximine, clotrimazole, troglitazone et déférasirox. Une interaction mineure concerne le naloxégol.
- La littérature signale en outre une interaction importante avec les inhibiteurs forts du CYP3A (par ex. posaconazole), nécessitant un ajustement de dose.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Aucune donnée clinique ou bibliographique spécifique à ce sous-type, et le score élevé reflète l'indication déjà connue dans la LLC plutôt qu'un repositionnement nouveau. Le statut français et l'absence de données de sécurité issues de la notice (lacune bloquante) empêchent aussi d'avancer.

<!-- review:begin fr-lic-20261106-venetoclax-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le statut français (AMM toutes annulées) et l'absence de données de sécurité issues de la notice (lacune bloquante) empêchent aussi d'avancer. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-venetoclax-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice officielle de l'ANSM (mises en garde et contre-indications) pour la revue de sécurité
- Données détaillées sur le mécanisme d'action
- Données cliniques spécifiques aux sous-types IGHV de la LLC/SLL
- Clarification du statut réglementaire actuel en France

<!-- review:begin fr-lic-20261106-venetoclax-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire actuel en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-venetoclax-2 -->

---

## Annexe : Autres Indications Prédites (pour information)

| Rang | Indication | Score TxGNN | Niveau de preuve | Recommandation |
|---|---|---|---|---|
| 3 | Lymphome de Hodgkin | 0,9951 | L5 | Question de recherche |
| 5 | LMC BCR-ABL1 positive | 0,9936 | L5 | Question de recherche |
| 6 | Sarcome d'Ewing | 0,9921 | L4 | Hold |
| 7 | Lymphome folliculaire | 0,9915 | L2 | Question de recherche |
| 8 | Néoplasme métastatique | 0,9914 | L5 | Question de recherche |
| 9 | Spiradénome malin | 0,9912 | L5 | Hold |

Il s'agit toutefois d'un usage déjà standard (vénétoclax + azacitidine chez les patients âgés ou inéligibles à la chimiothérapie intensive), donc non novateur. Les garde-fous seraient : interactions avec les inhibiteurs forts du CYP3A, surveillance du syndrome de lyse tumorale et de la myélosuppression, et vigilance face aux résistances.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM toutes annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VENCLYXTO 10 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [VENCLYXTO 10 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/venclyxto-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

