---
layout: default
title: Scopolamine
parent: Prédiction du modèle uniquement (L5)
nav_order: 693
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "SCOPOLAMINE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "papillary conjunctivitis", "atopic conjunctivitis", "rosacea conjunctivitis", "vernal conjunctivitis"]
description: "Scopolamine : nouvelle indication prédite, Syndrome de la queue de cheval (cauda equina syndrome) (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 2)"
---

# Scopolamine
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

## Scopolamine: Syndrome de la queue de cheval (cauda equina syndrome)
{: .text-alpha }

## Résumé en Une Phrase

La scopolamine est un anticholinergique (antagoniste muscarinique) utilisé à l'origine, entre autres, dans la maladie ulcéreuse gastroduodénale, le mal des transports et le syndrome de l'intestin irritable.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **syndrome de la queue de cheval**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome de la queue de cheval (cauda equina syndrome) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 3) |
| Nombre d'AMM | 3 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Scopolamine (traduction non officielle) : « La scopolamine, un alcaloïde de la belladone, est un anticholinergique. La scopolamine agit : i) comme inhibiteur compétitif au niveau des sites récepteurs muscariniques postganglionnaires du système nerveux parasympathique, et ii) sur les muscles lisses qui répondent à l’acétylcholine mais sont dépourvus d’innervation cholinergique. » Texte original en anglais : "Scopolamine, a belladonna alkaloid, is an anticholinergic. Scopolamine acts: i) as a competitive inhibitor at postganglionic muscarinic receptor sites of the parasympathetic nervous system, and ii) on smooth muscles that respond to acetylcholine but lack cholinergic innervation." ([DailyMed: Transderm Scop (scopolamine) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b877a694-a1d0-4280-937a-a06820b12a88), version du 2025-06-10 ; consulté le 2026-11-19). Sur la base des informations connues, la scopolamine est un antagoniste muscarinique aux effets antispasmodiques et anticholinergiques sur les muscles lisses. Son efficacité est reconnue dans plusieurs indications (mal des transports, troubles digestifs spastiques, uvéite, cycloplégie).

Le lien plausible avec le syndrome de la queue de cheval concerne uniquement la prise en charge du dysfonctionnement vésical secondaire, par réduction de l'hyperactivité du détrusor. La scopolamine ne traiterait en aucun cas la cause sous-jacente (la compression nerveuse), qui nécessite une décompression chirurgicale.

Le score TxGNN est très élevé (0,9999). Il provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Aucune donnée clinique ou bibliographique ne le confirme.

### Autres indications prédites (à titre indicatif)

| Rang | Indication prédite | Score TxGNN | Niveau de preuve | Commentaire |
|------|------|------|------|------|
| 2 | Vessie neurogène (entrée obsolète dans l'ontologie) | 0,9998 | L5 | Mécanisme plausible (antimuscarinique), mais effets centraux de la scopolamine ; des agents plus sélectifs existent |
| 3 | Conjonctivite papillaire | 0,9998 | L5 | Pas de mécanisme clair contre les facteurs allergiques ou mécaniques |
| 4 | Conjonctivite atopique | 0,9980 | L5 | Bénéfice probablement faible, risque d'aggravation de la sécheresse oculaire |
| 5 | Conjonctivite de la rosacée | 0,9940 | L5 | Lien faible, potentiellement contre-productif (réduction de la sécrétion lacrymale) |
| 6 | Conjonctivite vernale | 0,9908 | L5 | La seule utilité concevable serait un confort par cycloplégie |

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63958849 | SCOPODERM TTS 1 mg/72 heures, dispositif transdermique | Dispositif | BAXTER | Active |
| 68731823 | SCOPODERM TTS 1 mg/72 heures, dispositif transdermique | Dispositif | DIFARMED (ESPAGNE) | Active |
| 63034382 | SCOPODERM TTS 1 mg/72 heures, dispositif transdermique | Dispositif | BB FARMA (ITALIE) | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-scopolamine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SCOPODERM TTS 1 mg/72 heures, dispositif transdermique (code CIS 63958849), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Prévention des symptômes du mal des transports.
> · Traitement en soins palliatifs, des râles agoniques liés à l’encombrement des voies aériennes supérieures par excès de sécrétions salivaires.

Source : [SCOPODERM TTS 1 mg/72 heures, dispositif transdermique — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63958849/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63958849 ; date d'AMM : 1985-06-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-scopolamine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : hypertension, insuffisance hépatique et maladie du foie, épilepsie, bronchopneumopathie chronique obstructive, ulcère gastrique, troubles anxieux et névrotiques, porphyries, maladie rénale, pancréatite, maladie de la vésicule biliaire, thrombocytopénie, glaucome à angle ouvert, troubles psychotiques et schizophréniformes, diabète et acidocétose diabétique, hypertrophie bénigne de la prostate, neutropénie et agranulocytose, coma hépatique.
- **Interactions médicamenteuses** : 100 interactions recensées. Parmi les principales, de niveau modéré : toxine botulique de type A, fentanyl, phényléphrine, acébutolol, codéine, dihydrocodéine, tramadol, alfentanil, éthanol, amitriptyline, amantadine, hyoscyamine, lopéramide, chlorphéniramine, acrivastine, aclidinium, acétylcholine et phényltoloxamine. Deux interactions mineures : paracétamol et hydrochlorothiazide. Beaucoup relèvent d'effets anticholinergiques ou sédatifs additifs.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai ni publication. Le mécanisme ne couvrirait au mieux qu'un traitement symptomatique des troubles vésicaux, pas la maladie elle-même.
- Les données de sécurité issues de la notice manquent, ce qui bloque l'évaluation de sécurité.

<!-- review:begin fr-lic-20261106-scopolamine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées, et les données de sécurité issues de la notice manquent, ce qui bloque l'évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-scopolamine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice officielle (ANSM) pour les mises en garde et contre-indications
- Données détaillées sur le mécanisme d'action (DrugBank)
- Revue de la littérature sur les antimuscariniques dans la dysfonction vésicale neurogène, et comparaison avec des agents périphériquement sélectifs
- Évaluation de la compatibilité de la voie d'administration (seule la forme transdermique a été commercialisée en France)
- Évaluation du profil bénéfice/risque, notamment les effets centraux (sédation, confusion) chez les patients concernés

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es AMM françaises sont toutes annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Transderm Scop (scopolamine) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b877a694-a1d0-4280-937a-a06820b12a88) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SCOPODERM TTS 1 mg/72 heures, dispositif transdermique est citée | Section sourcée ajoutée | [SCOPODERM TTS 1 mg/72 heures, dispositif transdermique — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63958849/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

