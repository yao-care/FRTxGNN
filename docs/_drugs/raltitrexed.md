---
layout: default
title: Raltitrexed
parent: Prédiction du modèle uniquement (L5)
nav_order: 648
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Raltitrexed : nouvelle indication prédite, Cholangite sclérosante (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées (usage clinique connu…"
monitor_inn: "RALTITREXED"
predicted_indications: ["sclerosing cholangitis", "myelodysplastic syndrome", "sickle cell-hemoglobin d disease syndrome", "sickle cell-hemoglobin c disease syndrome", "sickle cell-hemoglobin E disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "unclassified myelodysplastic syndrome", "refractory cytopenia of childhood", "partial deletion of the long arm of chromosome 5"]
---

# Raltitrexed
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

## Raltitrexed : Du Cancer Colorectal au Cholangite Sclérosante
{: .text-alpha }

## Résumé en Une Phrase

Le raltitrexed est un inhibiteur de la thymidylate synthase (antifolate), utilisé en oncologie pour le traitement du cancer colorectal et du mésothéliome pleural malin.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **cholangite sclérosante**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées (usage clinique connu : cancer colorectal et mésothéliome malin) |
| Nouvelle Indication Prédite | Cholangite sclérosante |
| Score de Prédiction TxGNN | 0,9997 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Raltitrexed est (traduction non officielle) : « Inhibiteur de la thymidylate synthase ». Texte original en anglais : "Thymidylate synthase inhibitor" ([ChEMBL CHEMBL225071 (raltitrexed): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL225071), CC BY-SA 3.0 ; consulté le 2026-11-19). Les données de pharmacologie compilées indiquent que le raltitrexed cible la thymidylate synthase (gène TYMS), enzyme clé de la synthèse de l'ADN. Son efficacité a été établie dans le cancer colorectal et le mésothéliome malin, des tumeurs à prolifération rapide.

Pour la cholangite sclérosante, **aucun lien mécanistique clair** n'est étayé par les données. Cette maladie est une atteinte cholestatique et fibro-inflammatoire des voies biliaires, très éloignée de l'action anti-prolifératrice d'un antifolate. Le score élevé (0,9997) résulte uniquement d'une prédiction du modèle, sans essai ni publication à l'appui. Cette prédiction doit donc être considérée comme une hypothèse très préliminaire.

## Autres Indications Prédites

| Rang | Maladie prédite | Score TxGNN | Niveau de preuve | Commentaire |
|------|------|------|------|------|
| 2 | Syndrome myélodysplasique | 0,9997 | L5 | Hypothèse ciblant les cellules clonales prolifératives ; la myélosuppression connue des antifolates est préoccupante chez des patients déjà cytopéniques |
| 3 à 7 | Syndromes drépanocytaires (variantes Hb D, Hb C, Hb E, bêta-thalassémie, persistance héréditaire de l'hémoglobine fœtale) | 0,9996 | L5 | Hypothèse d'induction de l'hémoglobine fœtale, non étayée ; scores identiques, ce qui suggère que le score du modèle TxGNN (deep learning) peut refléter des similarités apprises entre maladies apparentées, et non une preuve biologique ; justification particulièrement faible en cas de persistance de l'HbF |
| 8 | Syndrome myélodysplasique non classé | 0,9996 | L5 | Même rationnel spéculatif et même préoccupation de myélosuppression |
| 9 | Cytopénie réfractaire de l'enfant | 0,9996 | L5 | Plausibilité biologique faible : un antifolate myélosuppresseur risque d'aggraver les cytopénies |
| 10 | Délétion partielle du bras long du chromosome 5 | 0,9995 | L5 | Aucun lien établi avec l'inhibition de la thymidylate synthase |

Toutes ces prédictions sont classées « Hold », sans essai clinique ni publication.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60985360 | TOMUDEX 2 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PFIZER HOLDING FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-raltitrexed-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TOMUDEX 2 mg, poudre pour solution pour perfusion (code CIS 60985360), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de la progression métastatique des cancers colorectaux chez des malades n’ayant pas reçu de fluoropyrimidine dans cette situation.

Source : [TOMUDEX 2 mg, poudre pour solution pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60985360/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60985360 ; date d'AMM : 1996-02-23 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-raltitrexed-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (antimétabolite, antifolate inhibiteur de la thymidylate synthase) |
| Risque de Myélosuppression | Élevé (toxicité connue de la classe des antifolates ; préoccupation particulière dans les syndromes myélodysplasiques et les cytopénies) |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | NFS avec formule, fonction hépatique et rénale |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : la seule entrée disponible est une relation pharmacologique avec sa cible, la thymidylate synthase (TYMS). Aucune interaction médicamenteuse cliniquement classée n'a été identifiée dans les données compilées.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la cholangite sclérosante repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication ni lien mécanistique démontré.

<!-- review:begin fr-lic-20261106-raltitrexed-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour la cholangite sclérosante repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication ni lien mécanistique démontré. De plus, l'AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque toute évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-raltitrexed-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice officielle (ANSM) pour les mises en garde et contre-indications
- Données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Études précliniques ou de mécanisme reliant l'inhibition de la thymidylate synthase à la physiopathologie de la cholangite sclérosante
- Revue de la littérature et recherche d'essais cliniques ciblés
- Évaluation de la compatibilité des voies d'administration et du rapport bénéfice/risque, compte tenu de la myélosuppression

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque toute évaluation de sécurité » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL225071 (raltitrexed): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL225071) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TOMUDEX 2 mg, poudre pour solution pour perfusion est citée | Section sourcée ajoutée | [TOMUDEX 2 mg, poudre pour solution pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60985360/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

