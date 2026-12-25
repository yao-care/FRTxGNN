---
layout: default
title: Siltuximab
parent: Prédiction du modèle uniquement (L5)
nav_order: 704
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Siltuximab : nouvelle indication prédite, Mastocytome extracutané (niveau de preuve L5). Indication d'origine : Maladie de Castleman (source : base de connaissances TxGNN…"
monitor_inn: "SILTUXIMAB"
predicted_indications: ["extracutaneous mastocytoma", "hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "Kaposi's sarcoma (disease)", "autosomal recessive familial Mediterranean fever", "aggressive systemic mastocytosis", "autosomal dominant familial periodic fever"]
---

# Siltuximab
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Siltuximab : De la maladie de Castleman au mastocytome extracutané
{: .text-alpha }

## Résumé en Une Phrase

Siltuximab est un anticorps monoclonal chimérique anti-IL-6, initialement utilisé pour le traitement de la maladie de Castleman (et de la maladie de Kimura selon la base de connaissances du modèle).
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **mastocytome extracutané**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement informatique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Maladie de Castleman (source : base de connaissances TxGNN, le texte d'indication des AMM n'est pas renseigné) |
| Nouvelle Indication Prédite | Mastocytome extracutané |
| Score de Prédiction TxGNN | 0,9964 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Siltuximab (traduction non officielle) : « Le siltuximab se lie à l'IL-6 humaine et empêche la liaison de l'IL-6 aux récepteurs de l'IL-6 solubles et membranaires. Il a été démontré que l'IL-6 intervient dans divers processus physiologiques normaux tels que l'induction de la sécrétion d'immunoglobulines. » Texte original en anglais : "Siltuximab binds human IL-6 and prevents the binding of IL-6 to both soluble and membrane-bound IL-6 receptors. IL-6 has been shown to be involved in diverse normal physiologic processes such as induction of immunoglobulin secretion." ([DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b), version du 2024-08-27 ; consulté le 2026-11-19). Sur la base des informations connues, siltuximab est un anticorps monoclonal dirigé contre l'interleukine-6 (IL-6). Son efficacité dans la maladie de Castleman, caractérisée par une forte production d'IL-6, est le fondement de son usage d'origine.

Pour le mastocytome extracutané, aucun lien direct avec la biologie des mastocytes n'est établi dans les données compilées. L'IL-6 pourrait contribuer à la prolifération mastocytaire ou à la signalisation inflammatoire, mais cette hypothèse reste spéculative. Le score élevé de TxGNN est une prédiction du modèle TxGNN (apprentissage profond) ; il peut refléter des similitudes apprises par le modèle entre maladies apparentées, et non une preuve biologique, sans corroboration clinique.

**Autres indications prédites (toutes sans essai clinique) :**

| Rang | Maladie | Score TxGNN | Niveau | Commentaire |
|------|------|------|------|------|
| 2 | Infarctus hépatique | 0,9944 | L5 | Aucune justification pour une nécrose ischémique d'origine vasculaire |
| 3 | Maladie veino-occlusive hépatique | 0,9940 | L5 | Lien hypothétique via l'inflammation endothéliale médiée par l'IL-6 |
| 4 | Péliose hépatique | 0,9929 | L5 | Lien indirect plausible via la maladie de Castleman |
| 5 | Sarcome de Kaposi | 0,9928 | L4 | Lien plausible via KSHV/HHV-8 et l'IL-6 (virale et humaine) ; une revue générale seulement |
| 6 | Fièvre méditerranéenne familiale (récessive) | 0,9922 | L5 | Plausible via l'IL-6, mais les inhibiteurs de l'IL-1 sont l'alternative établie |
| 7 | Mastocytose systémique agressive | 0,9916 | L5 | Maladie dominée par les mutations KIT ; rôle de l'IL-6 non établi |
| 8 | Fièvre périodique familiale (dominante) | 0,9905 | L5 | Plausible (ex. TRAPS), sans donnée propre au siltuximab |

Parmi elles, le sarcome de Kaposi est la piste la plus étayée sur le plan biologique (niveau L4, « question de recherche »).

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune publication ne concerne directement le mastocytome extracutané. La seule publication identifiée dans l'ensemble des prédictions concerne le sarcome de Kaposi (rang 5) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39970477](https://pubmed.ncbi.nlm.nih.gov/39970477/) | 2024 | Revue | AIDS Reviews | Revue générale des étiologies de la maladie de Castleman (formes associées à des infections virales, dont KSHV) ; ne constitue pas une preuve directe chez les patients atteints de sarcome de Kaposi |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60622302 | SYLVANT 100 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | RECORDATI NETHERLANDS (NETHERLANDS) | Active |
| 63846800 | SYLVANT 400 mg, poudre pour solution à diluer pour perfusion | Poudre à diluer pour solution pour perfusion | RECORDATI NETHERLANDS (NETHERLANDS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM du tableau ci-dessus sont détenues par Recordati Netherlands ; leur statut à jour figure dans l'Aperçu rapide et dans ce tableau.

<!-- review:begin fr-lic-20261201s-siltuximab-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les deux AMM, détenues par Recordati Netherlands, sont valides ; le médicament est actuellement commercialisé en France. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-siltuximab-1 -->

<!-- review:begin fr-lsmpc-20261225-siltuximab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SYLVANT 400 mg, poudre pour solution à diluer pour perfusion (code CIS 63846800), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> SYLVANT est indiqué pour le traitement des patients adultes atteints de la maladie de Castleman (MC) multicentrique, non infectés par le virus de l'immunodéficience humaine (VIH) et l'herpès-virus humain 8 (HHV-8).

Source : [SYLVANT 400 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/sylvant-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 63846800 ; date d'AMM : 2014-05-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-siltuximab-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 100 interactions répertoriées au total ; les principales parmi celles affichées :
  - **Majeure** : déférasirox non, mais **défériprone** (niveau Majeur).
  - **Modérée** : anticoagulants (warfarine, apixaban, rivaroxaban, dicoumarol), simvastatine, tacrolimus, fentanyl, hydrocodone, lidocaïne, nifédipine, théophylline et dérivés (aminophylline, oxtriphylline), roflumilast, anatoxine tétanique.
  - **Mineure** : sels de zinc (sulfate, acétate, gluconate, chlorure).

  Une partie de ces interactions modérées concerne des médicaments à marge thérapeutique étroite métabolisés par le CYP450 (warfarine, théophylline, tacrolimus), cohérent avec la normalisation de l'activité des enzymes hépatiques lors du blocage de l'IL-6.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour le mastocytome extracutané repose uniquement sur le modèle (niveau L5), sans essai ni publication, et le lien mécanistique avec l'IL-6 est spéculatif.

<!-- review:begin fr-lic-20261106-siltuximab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour le mastocytome extracutané repose uniquement sur le modèle (niveau L5), sans essai ni publication, et le lien mécanistique avec l'IL-6 est spéculatif. De plus, les AMM françaises sont toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-siltuximab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération de la notice ANSM (mises en garde et contre-indications), actuellement bloquante pour le criblage de sécurité
- Données détaillées sur le mécanisme d'action (DrugBank)
- Revue de la littérature sur le rôle de l'IL-6 dans les néoplasmes mastocytaires
- Exploration prioritaire de la piste du sarcome de Kaposi / syndrome inflammatoire à cytokines associé à KSHV, biologiquement plus plausible
- Clarification du statut réglementaire et de la disponibilité du produit

<!-- review:begin fr-lic-20261106-siltuximab-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire (annulation des AMM) et de la disponibilité du produit » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-siltuximab-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, les AMM françaises sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (annulation des AMM) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b) |
| 2026-12-01 | « les deux AMM valides » → titulaire conservé, renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SYLVANT 400 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [SYLVANT 400 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/sylvant-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

