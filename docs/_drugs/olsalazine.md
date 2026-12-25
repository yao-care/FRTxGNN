---
layout: default
title: Olsalazine
parent: Prédiction du modèle uniquement (L5)
nav_order: 558
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Olsalazine : nouvelle indication prédite, Syndrome myélodysplasique (niveau de preuve L5). Indication d'origine : Non précisée dans les AMM (texte d'indication vide)"
monitor_inn: "olsalazine"
predicted_indications: ["myelodysplastic syndrome", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "partial deletion of the long arm of chromosome 5", "unclassified myelodysplastic syndrome", "refractory cytopenia of childhood", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts"]
---

# Olsalazine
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

## Olsalazine : De la rectocolite hémorragique au syndrome myélodysplasique
{: .text-alpha }

## Résumé en une phrase

Olsalazine est un dimère prodrogue de l'acide 5-aminosalicylique (5-ASA, mésalazine), connu pour son usage dans la rectocolite hémorragique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome myélodysplasique**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **aucune publication** ne la soutiennent actuellement.

---

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non précisée dans les AMM (texte d'indication vide) ; usage connu : rectocolite hémorragique |
| Nouvelle indication prédite | Syndrome myélodysplasique |
| Score de prédiction TxGNN | 0,9991 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision recommandée | Hold |

---

## Pourquoi cette prédiction est-elle raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Olsalazine (traduction non officielle) : « Une fois dans le côlon, les bactéries coliques convertissent l'olsalazine en acide 5‑aminosalicylique (5-ASA ou mésalazine). Le mécanisme d'action du 5-ASA (mésalamine) n'est pas entièrement élucidé, mais il semble s'agir d'un effet anti-inflammatoire local sur les cellules épithéliales coliques. » Texte original en anglais : "Upon reaching the colon, colonic bacteria convert olsalazine into 5‑aminosalicylic acid (5-ASA or mesalazine). The mechanism of action of 5-ASA (mesalamine) is not fully understood, but appears to be a topical anti-inflammatory effect on colonic epithelial cells." ([DailyMed: Dipentum (olsalazine sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8512d0c6-db4e-4673-b3b4-28975c18413f), version du 2026-05-15 ; consulté le 2026-11-19). Sur la base des informations connues, l'olsalazine est un dimère de 5-ASA, majoritairement retenu dans le côlon avec une faible exposition systémique. Le 5-ASA a une activité anti-inflammatoire (modulation de NF-kB et de PPAR-gamma, notamment).

Le lien avec une maladie clonale de la moelle osseuse comme le syndrome myélodysplasique reste **spéculatif**. Le score élevé (0,9991) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les autres prédictions du classement posent les mêmes limites : syndrome myélodysplasique non classé, cytopénie réfractaire de l'enfant, délétion partielle du bras long du chromosome 5 (anomalie cytogénétique plutôt qu'indication thérapeutique) et anémies rares sont fortement corrélés au premier résultat et ne constituent pas des preuves indépendantes. Les prédictions pour l'hypotrichose, l'alopécie et l'alopécie areata sont également sans données à l'appui. Pour l'anémie arégénérative, une mise en garde s'impose : les médicaments de la classe sulfasalazine/5-ASA ont de rares signalements de suppression médullaire ou d'anémie aplasique, ce qui plaide contre un bénéfice.

---

## Preuves d'essais cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la littérature

Aucune littérature associée disponible actuellement.

---

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64457645 | DIPENTUM 500 mg, comprimé | Comprimé | ATNAHS PHARMA NETHERLANDS (PAYS-BAS) | Active |
| 63634128 | DIPENTUM 250 mg, gélule | Gélule | ATNAHS PHARMA NETHERLANDS (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Titulaire : ATNAHS PHARMA NETHERLANDS (Pays-Bas).

---

<!-- review:begin fr-lsmpc-20261225-olsalazine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DIPENTUM 250 mg, gélule (code CIS 63634128), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement d’attaque et d’entretien de la rectocolite hémorragique, particulièrement en cas d’allergie ou d’intolérance à la salazopyrine.

Source : [DIPENTUM 250 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63634128/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63634128 ; date d'AMM : 1990-09-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-olsalazine-1 -->

## Considérations de sécurité

- **Interactions médicamenteuses** : 105 interactions recensées. Parmi les principales :
  - **Majeures** : immunoglobuline G humaine (intraveineuse), immunoglobuline humaine anti-neurotoxine botulique A/B, cidofovir, acide iothalamique.
  - **Modérées** : kétorolac, ibuprofène, diclofénac, célécoxib, aciclovir, amphotéricine B (y compris complexe lipidique), amikacine, azathioprine, bacitracine, ibandronate, capréomycine, chlorpropamide, cisplatine, clofarabine, colistiméthate.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations de sécurité.

---

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, avec un lien mécanistique spéculatif et une exposition systémique faible de l'olsalazine.

<!-- review:begin fr-lic-20261106-olsalazine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, avec un lien mécanistique spéculatif et une exposition systémique faible de l'olsalazine. De plus, les deux AMM françaises sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-olsalazine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications de la notice (ANSM), actuellement manquantes et bloquantes pour le criblage de sécurité
- Les données détaillées sur le mécanisme d'action (DrugBank)
- Une revue de la littérature précise et des registres d'essais pour le syndrome myélodysplasique
- Des données précliniques montrant un effet du 5-ASA sur les cellules hématopoïétiques
- Une évaluation de la compatibilité de la voie d'administration et de l'exposition systémique pour l'indication visée
- Une analyse du risque hématologique (myélosuppression rapportée avec les médicaments de cette classe)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, les deux AMM françaises sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Dipentum (olsalazine sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8512d0c6-db4e-4673-b3b4-28975c18413f) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DIPENTUM 250 mg, gélule est citée | Section sourcée ajoutée | [DIPENTUM 250 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63634128/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

