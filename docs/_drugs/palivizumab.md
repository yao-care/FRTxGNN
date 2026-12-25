---
layout: default
title: Palivizumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 573
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "PALIVIZUMAB"
predicted_indications: ["benign neoplasm of tongue", "epiglottis neoplasm", "cervical neuroblastoma", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "tumor of testis and paratestis", "cystic neoplasm", "schwannoma of jugular foramen", "mesenchymoma", "thyroglossal duct cyst"]
description: "Palivizumab : nouvelle indication prédite, Benign neoplasm of tongue (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Palivizumab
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

## Palivizumab: Benign neoplasm of tongue
{: .text-alpha }

## Résumé en Une Phrase

Palivizumab est un anticorps monoclonal humanisé, initialement utilisé dans le cadre de l'infection par le virus respiratoire syncytial (VRS).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **tumeur bénigne de la langue**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Benign neoplasm of tongue |
| Score de Prédiction TxGNN | 0.9994 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Palivizumab est (traduction non officielle) : « Inhibiteur de la glycoprotéine de fusion F0 ». Texte original en anglais : "Fusion glycoprotein F0 inhibitor" ([ChEMBL CHEMBL1201586 (palivizumab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201586), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances générales, palivizumab est un anticorps monoclonal humanisé qui se lie à la protéine F du VRS et neutralise le virus. Son efficacité a été établie dans la prévention de l'infection par le VRS.

**En l'état, la prédiction n'est pas étayée mécanistiquement.** Aucun lien plausible n'a été identifié entre la neutralisation de la protéine F virale et la biologie d'une tumeur bénigne de la langue. Le score élevé (0,9994) reflète uniquement une prédiction du modèle TxGNN (apprentissage profond), sans essai clinique ni publication à l'appui. La similarité avec l'indication d'origine n'a pas encore été évaluée.

Les autres prédictions les mieux classées présentent le même profil : néoplasme de l'épiglotte, neuroblastome cervical, néoplasme bénin de l'hypopharynx, néoplasme bénin du plancher buccal, tumeur du testicule et du paratesticule, néoplasme kystique, schwannome du foramen jugulaire, mésenchymome et kyste du tractus thyréoglosse. Toutes sont au niveau L5, sans mécanisme plausible et sans preuve clinique ni bibliographique. Cet ensemble suggère un artefact systématique du modèle plutôt qu'un signal biologique.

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
| 67810869 | SYNAGIS 100 mg/ml, solution injectable | Solution injectable | ASTRAZENECA AB | Active |
| 68932534 | SYNAGIS 50 mg/0,5 ml, solution injectable | Solution injectable | ASTRAZENECA AB | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM du tableau ci-dessus sont détenues par ASTRAZENECA AB. Le texte des indications approuvées n'est pas renseigné dans les données compilées.

<!-- review:begin fr-lic-20261201s-palivizumab-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les deux AMM sont détenues par ASTRAZENECA AB. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-palivizumab-1 -->

---

<!-- review:begin fr-lsmpc-20261225-palivizumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SYNAGIS 100 mg/ml, solution injectable (code CIS 67810869), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Synagis est indiqué pour la prévention des infections respiratoires basses graves, dues au virus respiratoire syncytial (VRS), nécessitant une hospitalisation chez les enfants à risque élevé d’infection à VRS :
> • Enfants nés à 35 semaines d’âge gestationnel ou moins et de moins de 6 mois au début de l’épidémie saisonnière à VRS,
> • Enfants de moins de 2 ans ayant nécessité un traitement pour dysplasie bronchopulmonaire au cours des 6 derniers mois,
> • Enfants de moins de 2 ans atteints d’une cardiopathie congénitale avec retentissement hémodynamique.

Source : [SYNAGIS 100 mg/ml, solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/synagis-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 67810869 ; date d'AMM : 2014-08-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-palivizumab-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible entre un anticorps anti-protéine F du VRS et une tumeur bénigne de la langue.

<!-- review:begin fr-lic-20261106-palivizumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible entre un anticorps anti-protéine F du VRS et une tumeur bénigne de la langue. De plus, les deux AMM françaises sont annulées et les informations de sécurité issues de la notice manquent. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-palivizumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde et contre-indications) auprès de l'ANSM, étape bloquante pour le criblage de sécurité
- Compléter les données sur le mécanisme d'action via DrugBank
- Mener une recherche bibliographique et d'essais ciblée sur palivizumab et les tumeurs de la tête et du cou
- Justifier biologiquement une cible ou un effet immunomodulateur pertinent avant tout travail préclinique
- Évaluer la compatibilité de la voie d'administration (injectable) avec la nouvelle indication

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, les deux AMM françaises sont annulées et les informations de sécurité issues de la notice manquent » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1201586 (palivizumab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201586) |
| 2026-12-01 | « les deux AMM » → les AMM du tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SYNAGIS 100 mg/ml, solution injectable est citée | Section sourcée ajoutée | [SYNAGIS 100 mg/ml, solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/synagis-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

