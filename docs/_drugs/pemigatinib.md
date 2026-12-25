---
layout: default
title: Pemigatinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 586
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Pemigatinib : nouvelle indication prédite, Néoplasie endocrinienne multiple (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM disponibles"
monitor_inn: "pemigatinib"
predicted_indications: ["multiple endocrine neoplasia", "amenorrhea (disease)", "HER2 positive breast carcinoma", "cytomegalovirus infection", "infectious bovine rhinotracheitis", "malignant catarrh", "amyotrophic lateral sclerosis", "amyotrohpic lateral sclerosis type 22", "axial spondylometaphyseal dysplasia"]
---

# Pemigatinib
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

## Pémigatinib : D'une indication d'origine non renseignée à l'Néoplasie endocrinienne multiple
{: .text-alpha }

## Résumé en Une Phrase

Le modèle TxGNN prédit qu'il pourrait être efficace pour la **néoplasie endocrinienne multiple**, mais il s'agit d'une prédiction pure du modèle.
Aucun essai clinique et aucune publication ne soutiennent cette direction (**0 essai clinique**, **0 publication**).

<!-- review:begin fr-lic-20261106-pemigatinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le pémigatinib est un inhibiteur sélectif des récepteurs FGFR1 à 3, dont les autorisations de mise sur le marché françaises (AMM) sont aujourd'hui toutes annulées et dont l'indication d'origine n'est pas renseignée dans les données compilées pour ce rapport. / Le modèle TxGNN prédit qu'il pourrait être efficace pour la **néoplasie endocrinienne multiple**, mais il s'agit d'une prédiction pure du modèle. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pemigatinib-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM disponibles |
| Nouvelle Indication Prédite | Néoplasie endocrinienne multiple |
| Score de Prédiction TxGNN | 0,9971 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Pemigatinib (traduction non officielle) : « Le pémigatinib est un inhibiteur de kinase de petite taille moléculaire qui cible FGFR1, 2 et 3 avec des valeurs de CI 50 inférieures à 2 nM. Le pémigatinib a également inhibé FGFR4 in vitro à une concentration environ 100 fois supérieure à celles qui inhibent FGFR1, 2 et 3. » Texte original en anglais : "Pemigatinib is a small molecule kinase inhibitor that targets FGFR1, 2 and 3 with IC 50 values of less than 2 nM. Pemigatinib also inhibited FGFR4 in vitro at a concentration approximately 100 times higher than those that inhibit FGFR1, 2, and 3." ([DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4), version du 2026-06-09 ; consulté le 2026-11-19). D'après les informations connues, le pémigatinib est un inhibiteur sélectif des récepteurs FGFR1, FGFR2 et FGFR3, une classe de thérapies ciblées en oncologie.

Les syndromes de néoplasie endocrinienne multiple (NEM) sont principalement liés à des altérations de *MEN1* et de *RET*. Aucun mécanisme dépendant de FGFR n'est établi pour ces syndromes. Le score élevé (0,9971) provient du modèle TxGNN (apprentissage profond) et peut refléter des similitudes apprises par le modèle entre maladies apparentées, et non une preuve biologique.

La prédiction doit être considérée comme une simple hypothèse, sans soutien mécanistique ni clinique à ce stade.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67695203 | PEMAZYRE 13,5 mg, comprimé | Comprimé | INCYTE BIOSCIENCES DISTRIBUTION (PAYS-BAS) | Active |
| 66412702 | PEMAZYRE 4,5 mg, comprimé | Comprimé | INCYTE BIOSCIENCES DISTRIBUTION (PAYS-BAS) | Active |
| 61156252 | PEMAZYRE 9 mg, comprimé | Comprimé | INCYTE BIOSCIENCES DISTRIBUTION (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM du tableau ci-dessus sont détenues par Incyte Biosciences Distribution (Pays-Bas).

<!-- review:begin fr-lic-20261201s-pemigatinib-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les trois AMM sont détenues par Incyte Biosciences Distribution (Pays-Bas). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-pemigatinib-2 -->

<!-- review:begin fr-lsmpc-20261225-pemigatinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PEMAZYRE 9 mg, comprimé (code CIS 61156252), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Pemazyre est indiqué en monothérapie pour le traitement des adultes atteints d’un cholangiocarcinome localement avancé ou métastatique avec fusion ou réarrangement du gène du récepteur 2 du facteur de croissance des fibroblastes (FGFR2), dont la maladie a progressé après au moins une ligne de traitement systémique antérieure.

Source : [PEMAZYRE 9 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/pemazyre-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61156252 ; date d'AMM : 2021-03-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pemigatinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de tyrosine kinase FGFR) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Veuillez consulter la notice |
| Protection de Manipulation | Veuillez consulter la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 50 interactions ont été identifiées dans les données compilées. Parmi les principales :
  - **Majeures** : aprépitant, dexaméthasone, clarithromycine, cobicistat, lumacaftor, chloramphénicol, érythromycine, kétoconazole, fluconazole.
  - **Modérées** : cimétidine, métréleptine, clotrimazole, phénylbutyrate de glycérol, troglitazone, déférasirox, ivacaftor, zafirlukast, griséofulvine, elagolix, osilodrostat.

  Plusieurs de ces interactions concernent des inhibiteurs ou inducteurs enzymatiques (antifongiques azolés, macrolides, cobicistat), ce qui suggère une vigilance particulière sur le métabolisme. Seules 20 interactions sont détaillées ici.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations de sécurité.

## Autres Prédictions Évaluées

Les autres indications prédites présentent toutes un niveau de preuve L5 et une recommandation Hold :

| Rang | Indication prédite | Score TxGNN | Commentaire |
|------|------|------|------|
| 2 | Aménorrhée | 0,9954 | Symptôme multifactoriel, aucun mécanisme plausible |
| 3 | Carcinome du sein HER2 positif | 0,9949 | Rationnel biologique faible (FGFR et résistance aux thérapies anti-HER2) ; une seule revue générale sur les inhibiteurs de kinases (PMID 33513356, 2021), non spécifique |
| 4 | Infection à cytomégalovirus | 0,9946 | Aucun lien connu |
| 5 | Rhinotrachéite infectieuse bovine | 0,9943 | Maladie vétérinaire |
| 6 | Catarrhe malin | 0,9943 | Maladie vétérinaire |
| 7 | Sclérose latérale amyotrophique | 0,9941 | Rôle de FGF/FGFR incertain, effet potentiellement délétère |
| 8 | SLA de type 22 | 0,9927 | Redondant avec la SLA |
| 9 | SLA, susceptibilité | 0,9925 | Redondant avec la SLA |
| 10 | Dysplasie spondylométaphysaire axiale | 0,9925 | Aucun lien FGFR établi |

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai clinique ni publication, et sans mécanisme FGFR plausible pour la néoplasie endocrinienne multiple.
- Les données de sécurité de la notice manquent, ce qui bloque le criblage de sécurité.

<!-- review:begin fr-lic-20261201s-pemigatinib-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 3 AMM françaises sur 3 sont valides et le médicament est commercialisé, mais les données de sécurité de la notice manquent, ce qui bloque le criblage de sécurité. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-pemigatinib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice auprès de l'ANSM (point bloquant).
- Obtenir les données détaillées sur le mécanisme d'action depuis DrugBank.
- Clarifier l'indication d'origine.
- Rechercher des preuves précliniques ou cliniques spécifiques reliant la signalisation FGFR à la néoplasie endocrinienne multiple, ou réorienter l'évaluation vers des indications oncologiques à rationnel biologique plus solide.

<!-- review:begin fr-lic-20261106-pemigatinib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier l'indication d'origine et les raisons de l'annulation des AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pemigatinib-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Le pémigatinib est un inhibiteur sélectif des récepteurs FGFR1 à 3, dont les autorisations de mise sur le marché françaises (AMM) sont aujou » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et les raisons de l'annulation des AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4) |
| 2026-12-01 | « 3 AMM sur 3 valides, commercialisé » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « les trois AMM » → les AMM du tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PEMAZYRE 9 mg, comprimé est citée | Section sourcée ajoutée | [PEMAZYRE 9 mg, comprimé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/pemazyre-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

