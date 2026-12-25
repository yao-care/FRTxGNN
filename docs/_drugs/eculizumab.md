---
layout: default
title: Eculizumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 269
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "eculizumab"
predicted_indications: ["cyclic hematopoiesis", "autosomal recessive severe congenital neutropenia due to JAGN1 deficiency", "X-linked severe congenital neutropenia", "congenital neutropenia-myelofibrosis-nephromegaly syndrome", "adult idiopathic neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "autosomal recessive severe congenital neutropenia due to CSF3R deficiency", "severe congenital neutropenia", "primary release disorder of platelets"]
description: "Eculizumab : nouvelle indication prédite, Cyclic hematopoiesis (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Eculizumab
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

## Eculizumab: Cyclic hematopoiesis
{: .text-alpha }

## Resume en Une Phrase

Eculizumab est un inhibiteur du complement (C5), initialement utilise pour le traitement de l'hemoglobinurie paroxystique nocturne et de la neuromyelite optique.
Le modele TxGNN predit qu'il pourrait etre efficace pour l'**hematopoiese cyclique** (neutropenie cyclique), avec un score eleve mais **aucun essai clinique** et **aucune publication** directement en faveur de cette indication.
Il s'agit d'une prediction purement computationnelle (niveau de preuve L5).

---

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Predite | Cyclic hematopoiesis |
| Score de Prediction TxGNN | 0.9997 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Decision Recommandee | Hold |

---

## Pourquoi Cette Prediction est-elle Raisonnable ?

Actuellement, les donnees detaillees sur le mecanisme d'action ne sont pas disponibles dans les donnees compilees pour ce rapport. Sur la base des informations connues, eculizumab est un anticorps monoclonal inhibiteur de la proteine C5 du complement. Son efficacite dans l'hemoglobinurie paroxystique nocturne, maladie ou l'activation incontrôlee du complement provoque une hemolyse, est etablie.

La relation avec la nouvelle indication est **faible**. L'hematopoiese cyclique (neutropenie cyclique, liee a ELANE) est un trouble de la production des neutrophiles, et non une maladie mediee par le complement. Aucun lien mecanistique n'est etabli dans les donnees disponibles : le score eleve (0.9997) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les autres predictions du meme classement (neutropenies congenitales severes, neutropenie idiopathique de l'adulte, deficit en p14, etc.) presentent la meme limite : aucun role connu du complement terminal dans ces pathologies.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associe enregistre actuellement.

---

## Preuves de la Litterature

Aucune litterature associee disponible actuellement pour l'hematopoiese cyclique.

Remarque : des publications ont ete retrouvees pour d'autres predictions du modele (par exemple le syndrome neutropenie congenitale-myelofibrose-nephromegalie), mais elles portent surtout sur les indications deja etablies d'eculizumab (hemoglobinurie paroxystique nocturne, microangiopathies thrombotiques, syndrome hemolytique et uremique atypique, myasthenie, deficit en CD59) et ne documentent pas un traitement de ces maladies par eculizumab.

---

## Informations de Marche en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61969188 | SOLIRIS 300 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | ALEXION EUROPE | Active |
| 67665594 | EPYSQLI 300 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | SAMSUNG BIOEPIS NL (PAYS-BAS) | Active |
| 63275561 | BEKEMV 300 mg, solution à diluer pour perfusion | Solution à diluer pour perfusion | AMGEN TECHNOLOGY (IRELAND) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-eculizumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SOLIRIS 300 mg, solution à diluer pour perfusion (code CIS 61969188), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Soliris est indiqué chez l’adulte et l’enfant pour le traitement de :
> - Hémoglobinurie paroxystique nocturne (HPN).
> Les preuves du bénéfice clinique ont été démontrées chez les patients qui présentent une hémolyse avec un ou des symptôme(s) clinique(s) indiquant une forte activité de la maladie, indépendamment des antécédents transfusionnels (voir rubrique 5.1).
> - Syndrome hémolytique et urémique atypique (SHU atypique) (voir rubrique 5.1).
> - Myasthénie acquise généralisée (MAg) réfractaire chez les patients âgés de 6 ans et plus présentant des anticorps anti-récepteurs de l’acétylcholine (aRach) (voir rubrique 5.1).

Source : [SOLIRIS 300 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/soliris-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61969188 ; date d'AMM : 2007-06-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-eculizumab-1 -->

## Considerations de Securite

- **Interactions Medicamenteuses** : 4 interactions de niveau mineur ont ete identifiees, toutes avec des immunoglobulines G humaines (voies intraveineuse, sous-cutanee, intramusculaire, et intraveineuse/sous-cutanee).

Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Etapes

**Decision : Hold**

**Justification :**
- La prediction repose uniquement sur le modele (L5), sans essai ni publication, et sans lien mecanistique plausible avec une inhibition de C5.

<!-- review:begin fr-lic-20261106-eculizumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prediction repose uniquement sur le modele (L5), sans essai ni publication, et sans lien mecanistique plausible avec une inhibition de C5. De plus, les trois AMM francaises sont annulees. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-eculizumab-1 -->

**Pour avancer, les elements suivants sont necessaires :**
- Donnees detaillees sur le mecanisme d'action (MOA)
- Informations de securite issues de la notice (mises en garde et contre-indications) : lacune bloquante pour tout depistage de securite
- Hypothese physiopathologique demontrant un role du complement dans l'hematopoiese cyclique
- Etudes precliniques ou series de cas soutenant l'usage d'eculizumab dans cette indication
- Clarification du statut reglementaire actuel en France et des textes d'indication

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, les trois AMM francaises sont annulees » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SOLIRIS 300 mg, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [SOLIRIS 300 mg, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/soliris-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

