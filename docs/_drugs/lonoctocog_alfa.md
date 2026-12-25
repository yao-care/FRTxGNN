---
layout: default
title: Lonoctocog Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 459
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "LONOCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome"]
description: "Lonoctocog Alfa : nouvelle indication prédite, Pseudo-maladie de von Willebrand (pseudo-von Willebrand disease) (niveau de preuve L5). En France, AMM dans la BDPM : 7 (valides : 7)"
---

# Lonoctocog Alfa
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Lonoctocog Alfa: Pseudo-maladie de von Willebrand (pseudo-von Willebrand disease)
{: .text-alpha }

## Résumé en Une Phrase

Lonoctocog alfa est un facteur VIII de coagulation recombinant à chaîne unique, initialement utilisé pour le traitement de l'hémophilie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **pseudo-maladie de von Willebrand** (de type plaquettaire).
Actuellement, **aucun essai clinique** et **aucune publication** ne soutiennent cette direction : il s'agit d'une prédiction issue du modèle uniquement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pseudo-maladie de von Willebrand (pseudo-von Willebrand disease) |
| Score de Prédiction TxGNN | 0.9985 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 7) |
| Nombre d'AMM | 7 (valides : 7) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Lonoctocog Alfa est (traduction non officielle) : « Protéine exogène facteur VIII de coagulation ». Texte original en anglais : "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL4594603 (lonoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594603), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations connues, lonoctocog alfa est un facteur VIII recombinant à chaîne unique (rVIII-SingleChain), dont l'affinité pour le facteur von Willebrand (VWF) est renforcée. Son efficacité a été établie dans l'hémophilie, où il remplace le facteur VIII déficient.

La pseudo-maladie de von Willebrand (forme plaquettaire) résulte de variants à gain de fonction de la GPIbα plaquettaire. Ceux-ci augmentent la fixation du VWF aux plaquettes, entraînant une perte des multimères de VWF de haut poids moléculaire, puis une baisse secondaire du VWF et du FVIII. Le lien théorique est qu'un apport de FVIII pourrait corriger ce déficit secondaire.

Cette hypothèse reste toutefois limitée : le FVIII ne corrige pas le défaut plaquettaire sous-jacent. Le score élevé du modèle reflète une proximité dans le réseau de connaissances entre maladies hémorragiques, et non une preuve mécanistique ou clinique.

**Autres prédictions du modèle (toutes de niveau L5, sans essai ni publication) :**

| Maladie prédite | Score TxGNN | Commentaire |
|------|------|------|
| Trouble primaire de la libération plaquettaire | 0,9984 | Le médicament agit sur la cascade de coagulation, pas sur la sécrétion plaquettaire ; aucun fondement mécanistique clair |
| Thrombasthénie de Glanzmann | 0,9976 | Déficit de l'intégrine αIIbβ3 ; le FVIII n'est pas déficient et ne corrige pas l'agrégation plaquettaire |
| Syndrome de Scott | 0,9944 | Lien ténu (le FVIII est un cofacteur du complexe ténase), mais le défaut primaire est l'absence de surface phospholipidique procoagulante |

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
| 61906519 | AFSTYLA 1000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | CSL BEHRING (ALLEMAGNE) | Active |
| 64477690 | AFSTYLA 2000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | CSL BEHRING (ALLEMAGNE) | Active |
| 67710662 | AFSTYLA 500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | CSL BEHRING (ALLEMAGNE) | Active |
| 60944716 | AFSTYLA 1500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | CSL BEHRING (ALLEMAGNE) | Active |
| 66216027 | AFSTYLA 250 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | CSL BEHRING (ALLEMAGNE) | Active |
| 61411315 | AFSTYLA 2500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | CSL BEHRING (ALLEMAGNE) | Active |
| 64280351 | AFSTYLA 3000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | CSL BEHRING (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM recensées figurent dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261106-lonoctocog_alfa-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 7 AMM (titulaire : CSL Behring, Allemagne) sont annulées ; seules les 5 premières sont listées ici. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Le tableau des AMM de cette page est désormais généré à partir des données BDPM ; la mention du nombre d'AMM affichées dans l'ancien tableau et les nombres d'AMM écrits en dur sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lonoctocog_alfa-1 -->

---

<!-- review:begin fr-lsmpc-20261225-lonoctocog_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de AFSTYLA 2500 UI, poudre et solvant pour solution injectable (code CIS 61411315), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement et prophylaxie des hémorragies chez les patients hémophiles A (déficit congénital en facteur VIII).
> AFSTYLA peut être utilisé dans toutes les tranches d'âge.

Source : [AFSTYLA 2500 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/afstyla-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61411315 ; date d'AMM : 2017-01-04 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-lonoctocog_alfa-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité. Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées pour ce rapport.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique ni publication. Le mécanisme est peu plausible, car le FVIII ne corrige pas le défaut plaquettaire sous-jacent.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications) pour pouvoir réaliser le premier criblage de sécurité (point bloquant)
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via l'API DrugBank)
- Rechercher activement des cas cliniques, études observationnelles ou données précliniques sur le FVIII dans la pseudo-maladie de von Willebrand
- Clarifier la situation réglementaire du produit
- Évaluer la compatibilité des voies d'administration, aujourd'hui non analysée

<!-- review:begin fr-lic-20261106-lonoctocog_alfa-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire du produit (raisons de l'annulation des AMM, disponibilité éventuelle sous un autre statut) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lonoctocog_alfa-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 7 AMM (titulaire : C L Behring, Allemagne) sont annulées ; s » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (raisons de l'annulation des AMM, disponibilité éventuelle sous un autre statut) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL4594603 (lonoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594603) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de AFSTYLA 2500 UI, poudre et solvant pour solution injectable est citée | Section sourcée ajoutée | [AFSTYLA 2500 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/afstyla-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

