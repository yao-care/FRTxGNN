---
layout: default
title: Efmoroctocog Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 271
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Efmoroctocog Alfa : nouvelle indication prédite, Pseudo-maladie de von Willebrand (niveau de preuve L5). Indication d'origine : Hémophilie (forme symptomatique de l'hémophilie chez les porteuses)"
monitor_inn: "EFMOROCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Efmoroctocog Alfa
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

## Efmoroctocog alfa : De l'hémophilie à la pseudo-maladie de von Willebrand
{: .text-alpha }

## Résumé en Une Phrase

Efmoroctocog alfa est un facteur VIII de coagulation recombinant fusionné à un fragment Fc (rFVIII-Fc), initialement utilisé pour le traitement de l'hémophilie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **pseudo-maladie de von Willebrand** (de type plaquettaire), mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction.
La prédiction repose uniquement sur le modèle, et le lien mécanistique est jugé faible.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Hémophilie (forme symptomatique de l'hémophilie chez les porteuses) |
| Nouvelle Indication Prédite | Pseudo-maladie de von Willebrand |
| Score de Prédiction TxGNN | 1,0000 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 8 sur 8) |
| Nombre d'AMM | 8 (valides : 8) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Efmoroctocog Alfa est (traduction non officielle) : « Protéine exogène facteur VIII de coagulation ». Texte original en anglais : "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, efmoroctocog alfa est un facteur VIII recombinant fusionné à un fragment Fc, qui remplace le facteur VIII déficient dans l'hémophilie. Le fragment Fc prolonge sa demi-vie dans la circulation.

La pseudo-maladie de von Willebrand (de type plaquettaire) est causée par un gain de fonction du récepteur plaquettaire GPIbα, qui entraîne la perte des multimères de haut poids moléculaire du facteur von Willebrand (VWF). Le remplacement du facteur VIII ne corrige pas ce défaut du récepteur plaquettaire : le lien mécanistique est donc **faible**.

Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, telles que les troubles hémorragiques liés au VWF et au FVIII, et non une preuve biologique.

### Autres indications prédites (pour information)

| Rang | Maladie | Score | Plausibilité mécanistique | Recommandation |
|---|---|---|---|---|
| 2 | Trouble de la libération plaquettaire primaire | 1,0000 | Absente (défaut de sécrétion des granules) | Hold |
| 3 | Thrombasthénie de Glanzmann | 1,0000 | Absente (défaut de l'intégrine αIIbβ3) | Hold |
| 4 | Syndrome de Scott | 0,9997 | Spéculative (défaut TMEM16F/ANO6) | Hold |
| 5 | Déficit acquis en facteur de coagulation | 0,9995 | La plus plausible (ex. hémophilie acquise), limitée par les inhibiteurs | Research Question |
| 6 | Diathèse hémorragique par défaut de récepteur du collagène | 0,9992 | Absente | Hold |
| 7 | Trouble hémorragique par thrombopénie constitutionnelle | 0,9992 | Absente | Hold |
| 8 | Thrombopénie alloimmune fœtale et néonatale | 0,9984 | Absente | Hold |
| 10 | Purpura thrombotique thrombocytopénique | 0,9972 | Absente, risque théorique d'aggravation prothrombotique | Hold |

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

Les autorisations du tableau ci-dessous sont détenues par Swedish Orphan Biovitrum International (Suède) ; leur statut à jour figure dans l'Aperçu rapide et dans ce tableau. Le texte des indications approuvées n'est pas renseigné.

<!-- review:begin fr-lic-20261106-efmoroctocog_alfa-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « *Trois autres AMM (500, 3000 et 4000 UI) sont également annulées.* » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-efmoroctocog_alfa-1 -->

<!-- review:begin fr-lic-20261201s-efmoroctocog_alfa-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 8 autorisations, toutes détenues par Swedish Orphan Biovitrum International (Suède), sont **valides**. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-efmoroctocog_alfa-2 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69349794 | ELOCTA 1500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |
| 60602449 | ELOCTA 750 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |
| 68853909 | ELOCTA 2000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |
| 69009069 | ELOCTA 1000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |
| 64440763 | ELOCTA 250 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |
| 63964656 | ELOCTA 500 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |
| 66735584 | ELOCTA 3000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |
| 63314092 | ELOCTA 4000 UI, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | SWEDISH ORPHAN BIOVITRUM INTERNATIONAL (SUEDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-efmoroctocog_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ELOCTA 750 UI, poudre et solvant pour solution injectable (code CIS 60602449), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement et prophylaxie des épisodes hémorragiques chez les patients atteints d’hémophilie A (déficit congénital en facteur VIII).
> ELOCTA est indiqué dans toutes les tranches d’âge.

Source : [ELOCTA 750 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/elocta-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60602449 ; date d'AMM : 2015-11-19 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-efmoroctocog_alfa-1 -->

## Considérations de Sécurité

Veuillez consulter la notice pour les informations de sécurité.

Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées. Dans le cas du purpura thrombotique thrombocytopénique, un risque théorique d'aggravation de l'état prothrombotique est signalé.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la pseudo-maladie de von Willebrand repose uniquement sur le modèle (niveau L5), sans essai ni publication, et le mécanisme du facteur VIII ne répond pas au défaut plaquettaire en cause.

<!-- review:begin fr-lic-20261201s-efmoroctocog_alfa-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 8 AMM françaises sont valides et le médicament est commercialisé. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-efmoroctocog_alfa-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le dépistage de sécurité)
- Les données détaillées sur le mécanisme d'action (via DrugBank)
- Une revue de la littérature et des registres d'essais pour les indications les plus plausibles (déficit acquis en facteur de coagulation, hémophilie A avec anomalie vasculaire)
- Une clarification de la situation réglementaire

<!-- review:begin fr-lic-20261106-efmoroctocog_alfa-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une clarification de la situation réglementaire (raisons de l'annulation des AMM, disponibilité éventuelle du produit) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-efmoroctocog_alfa-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « *Trois autres AMM (500, 3000 et 4000 UI) sont également annulées.* » | Corrigé (révisé le 2026-12-01 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (raisons de l'annulation des AMM, disponibilité éventuelle du produit) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL4297945 (efmoroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4297945) |
| 2026-12-01 | puce « 8 AMM valides, commercialisé » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « 8 autorisations valides » → titulaire conservé, renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ELOCTA 750 UI, poudre et solvant pour solution injectable est citée | Section sourcée ajoutée | [ELOCTA 750 UI, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/elocta-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

