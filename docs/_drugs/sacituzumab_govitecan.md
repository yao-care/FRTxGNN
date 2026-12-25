---
layout: default
title: Sacituzumab Govitecan
parent: Prédiction du modèle uniquement (L5)
nav_order: 688
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Sacituzumab Govitecan : nouvelle indication prédite, Ostéoporose médicamenteuse (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM"
monitor_inn: "SACITUZUMAB GOVITECAN"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract"]
---

# Sacituzumab Govitecan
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

## Sacituzumab govitecan : De l'indication d'origine non documentée à l'ostéoporose médicamenteuse
{: .text-alpha }

## Résumé en Une Phrase

Sacituzumab govitecan est un conjugué anticorps-médicament (ciblant Trop-2 et porteur de l'inhibiteur de la topoisomérase I SN-38), de nature cytotoxique ; le texte de son indication française n'est pas renseigné dans les données compilées pour ce rapport.
Le modèle TxGNN le prédit comme potentiellement efficace pour l'**ostéoporose médicamenteuse**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM |
| Nouvelle Indication Prédite | Ostéoporose médicamenteuse |
| Score de Prédiction TxGNN | 0,9978 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Sacituzumab Govitecan (traduction non officielle) : « Le sacituzumab govitécan-hziy est un conjugué anticorps-médicament dirigé contre Trop-2. Le sacituzumab est un anticorps humanisé qui reconnaît Trop-2. La petite molécule, le SN-38, est un inhibiteur de la topoisomérase I, qui est lié de manière covalente à l'anticorps par un lieur. » Texte original en anglais : "Sacituzumab govitecan-hziy is a Trop-2-directed antibody-drug conjugate. Sacituzumab is a humanized antibody that recognizes Trop-2. The small molecule, SN-38, is a topoisomerase I inhibitor, which is covalently attached to the antibody by a linker." ([DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d), version du 2026-06-24 ; consulté le 2026-11-19). Sur la base des informations connues, sacituzumab govitecan est un conjugué anticorps-médicament dirigé contre Trop-2 qui libère SN-38, un inhibiteur de la topoisomérase I à effet cytotoxique.

Les données compilées ne permettent d'établir **aucun lien mécanistique** avec l'ostéoporose médicamenteuse. Un agent cytotoxique de ce type n'a pas de mécanisme protecteur ou anabolique osseux connu. Au contraire, la myélosuppression et l'exposition aux corticoïdes de soutien pourraient plutôt aggraver la santé osseuse.

Le score élevé (0,9978) provient d'une prédiction du modèle TxGNN (apprentissage profond) et n'est étayé par aucune justification biologique dans les données fournies. Cette prédiction doit donc être considérée avec une grande prudence.

Les trois autres indications prédites sont la rétinopathie diabétique non proliférante sévère (0,9969), la rétinopathie diabétique (0,9960) et la cataracte diabétique (0,9912). Elles regroupent des complications du diabète : ces scores proviennent du modèle TxGNN (apprentissage profond) et peuvent refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Aucune n'est soutenue par des essais cliniques ou des publications, et toutes sont de niveau L5 avec une recommandation Hold.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67719704 | TRODELVY 200 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-sacituzumab_govitecan-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TRODELVY 200 mg, poudre pour solution à diluer pour perfusion (code CIS 67719704), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Cancer du sein triple négatif
> Trodelvy est indiqué :
> • en association au pembrolizumab, pour le traitement des adultes atteints de cancer du sein triple négatif (TNBC) non résécable, localement avancé ou métastatique, n’ayant pas reçu de traitement systémique antérieur pour la maladie métastatique et dont les tumeurs expriment PD-L1 avec un score positif combiné (CPS, Combined Positive Score) ≥ 10 (voir rubriques 4.2 et 5.1).
> • en monothérapie pour le traitement des adultes atteints de cancer du sein triple négatif (TNBC) non résécable, localement avancé ou métastatique, n’ayant pas reçu de traitement systémique antérieur pour la maladie métastatique et non éligibles à un traitement par inhibiteur de PD-1 ou de PD-L1 (voir rubrique 5.1).
> • en monothérapie pour le traitement des adultes atteints de TNBC non résécable ou métastatique ayant déjà reçu au moins deux traitements systémiques, dont au moins un pour une forme avancée de la maladie (voir rubrique 5.1).

Source : [TRODELVY 200 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/trodelvy-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 67719704 ; date d'AMM : 2021-11-23 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sacituzumab_govitecan-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Conjugué anticorps-médicament à charge cytotoxique (inhibiteur de la topoisomérase I, SN-38) |
| Risque de Myélosuppression | Élevé (neutropénie attendue avec ce type d'agent) |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | NFS avec formule, fonction hépatique et rénale ; surveillance de la diarrhée et des réactions d'hypersensibilité |
| Protection de Manipulation | À manipuler selon les réglementations applicables aux médicaments cytotoxiques |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 40 interactions ont été identifiées. Parmi celles listées, les interactions de niveau **majeur** concernent notamment : déférisprone, fostamatinib, adalimumab, apalutamide, certolizumab pégol, cladribine, dacomitinib, irinotécan, léflunomide, natalizumab, nilotinib et ozanimod.
- Des interactions de niveau **modéré** sont rapportées avec : alefacept, alemtuzumab, anakinra, canakinumab, diméthyl fumarate, lorlatinib, ocrélizumab et omacétaxine mépésuccinate.

Les mises en garde et contre-indications de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication, et sans lien mécanistique plausible. Le profil bénéfice-risque d'un agent cytotoxique systémique est défavorable pour une affection non maligne.
- Les données de sécurité de la notice sont absentes, ce qui bloque l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-sacituzumab_govitecan-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sacituzumab_govitecan-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice officielle (mises en garde, contre-indications) auprès de l'ANSM
- Données détaillées sur le mécanisme d'action (via DrugBank)
- Données précliniques ou mécanistiques justifiant un rôle dans l'ostéoporose médicamenteuse
- Évaluation de la compatibilité des voies d'administration et de la similarité avec l'indication d'origine

<!-- review:begin fr-lic-20261106-sacituzumab_govitecan-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Données précliniques ou mécanistiques justifiant un rôle dans l'ostéoporose médicamenteuse / Clarification de l'indication d'origine et des raisons de l'annulation de l'AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sacituzumab_govitecan-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarification de l'indication d'origine et des raisons de l'annulation de l'AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TRODELVY 200 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [TRODELVY 200 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/trodelvy-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

