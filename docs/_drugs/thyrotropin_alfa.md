---
layout: default
title: Thyrotropin Alfa
parent: Prédiction du modèle uniquement (L5)
nav_order: 757
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Thyrotropin Alfa : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM disponibles"
monitor_inn: "thyrotropin alfa"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Raynaud disease", "atrophoderma vermiculata", "ulerythema ophryogenesis", "pulmonary hypertension", "kyphoscoliotic heart disease", "postural orthostatic tachycardia syndrome", "hyperthyroidism"]
---

# Thyrotropin Alfa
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

## Thyrotropine alfa : Du Diagnostic du Cancer Thyroïdien à la Migraine (prédiction non étayée)
{: .text-alpha }

## Résumé en Une Phrase

La thyrotropine alfa (THYROGEN) est une forme recombinante de la TSH (hormone thyréotrope). Les données compilées pour ce rapport ne précisent pas son indication d'origine dans l'AMM française.
Le modèle TxGNN la prédit comme potentiellement efficace pour la **migraine** (score de 0,9998), mais **aucun essai clinique ni aucune publication** ne soutient cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM disponibles |
| Nouvelle Indication Prédite | Migraine (*migraine disorder*) |
| Score de Prédiction TxGNN | 0,9998 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Thyrotropin Alfa (traduction non officielle) : « La thyréotropine (TSH) est une hormone hypophysaire qui stimule la glande thyroïde pour qu'elle produise l'hormone thyroïdienne. La liaison de la thyrotropine alfa aux récepteurs de la TSH sur les cellules épithéliales thyroïdiennes normales ou sur le tissu de cancer thyroïdien bien différencié stimule la captation et l'organification de l'iode, ainsi que la synthèse et la sécrétion de thyroglobuline (Tg), de triiodothyronine (T3) et de thyroxine (T4). » Texte original en anglais : "Thyrotropin (TSH) is a pituitary hormone that stimulates the thyroid gland to produce thyroid hormone. Binding of thyrotropin alfa to TSH receptors on normal thyroid epithelial cells or on well-differentiated thyroid cancer tissue stimulates iodine uptake and organification, and synthesis and secretion of thyroglobulin (Tg), triiodothyronine (T3) and thyroxine (T4)." ([DailyMed: Thyrogen (thyrotropin alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b52dfa36-f90b-4e19-9b5e-26db9d04df2b), version du 2023-02-24 ; consulté le 2026-11-19). Sur la base des informations connues, la thyrotropine alfa est une TSH recombinante qui agit sur le récepteur de la TSH (TSHR) du tissu thyroïdien. Elle est utilisée comme agent de stimulation en contexte de diagnostic et de suivi thyroïdien.

**En l'état, la prédiction n'est pas plausible sur le plan biologique.** Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. L'indication d'origine et le mécanisme n'étant pas documentés, la prédiction ne peut pas être vérifiée mécanistiquement.

Les autres prédictions du modèle présentent le même problème :
- **Sous-types de migraine** (migraine avec aura du tronc cérébral, susceptibilité génétique à la migraine) : prédictions corrélées à l'entrée principale, sans valeur de preuve indépendante.
- **Maladie de Raynaud, hypertension pulmonaire, cardiopathie cyphoscoliotique** : pas de lien direct. Les associations avec les maladies thyroïdiennes sont épidémiologiques et n'impliquent pas d'effet thérapeutique.
- **Atrophodermie vermiculée, ulérythème ophryogène** : aucun mécanisme identifiable ; le score du modèle TxGNN (apprentissage profond) peut refléter des similarités apprises entre maladies apparentées, et non une preuve biologique.
- **Syndrome de tachycardie orthostatique posturale** : la stimulation thyroïdienne pourrait aggraver la tachycardie.
- **Hyperthyroïdie** : biologiquement contradictoire, car la thyrotropine alfa augmente la production d'hormones thyroïdiennes et pourrait aggraver la maladie.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68937442 | THYROGEN 0,9 mg, poudre pour solution injectable | Poudre pour solution injectable | SANOFI WINTHROP INDUSTRIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Titulaire : SANOFI WINTHROP INDUSTRIE.

<!-- review:begin fr-lsmpc-20261225-thyrotropin_alfa-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de THYROGEN 0,9 mg, poudre pour solution injectable (code CIS 68937442), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Thyrogen est indiqué pour la préparation à la réalisation du dosage de la thyroglobuline (Tg) sérique associé ou non à la scintigraphie à l’iode radioactif pour la détection de tissu thyroïdien résiduel et de cancer bien différencié de la thyroïde, chez des patients thyroïdectomisés, maintenus sous traitement freinateur par les hormones thyroïdiennes (TFHT).

Source : [THYROGEN 0,9 mg, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/thyrogen-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 68937442 ; date d'AMM : 2000-03-09 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-thyrotropin_alfa-1 -->

## Considérations de Sécurité

**Interactions médicamenteuses** : 45 interactions ont été identifiées, toutes de niveau modéré dans les données compilées. Les 20 premières concernent les médicaments antidiabétiques :
- **Biguanides** : metformine
- **Sulfamides hypoglycémiants** : chlorpropamide, acétohexamide, glimépiride, glipizide, glibenclamide
- **Inhibiteurs de l'α-glucosidase** : acarbose
- **Inhibiteurs de la DPP-4** : alogliptine, saxagliptine
- **Inhibiteurs du SGLT2** : canagliflozine, dapagliflozine, empagliflozine, ertugliflozine
- **Agonistes du GLP-1** : albiglutide, dulaglutide, sémaglutide, exénatide
- **Insulines** : insuline humaine, insuline asparte (et asparte protamine)

Les 25 autres interactions ne figurent pas dans les données détaillées disponibles.

**Point d'attention propre aux prédictions** : la stimulation thyroïdienne par la TSH pourrait être préjudiciable en cas d'hyperthyroïdie, de tachycardie ou de pathologie cardiopulmonaire.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Toutes les prédictions reposent uniquement sur le modèle (niveau L5), sans essai clinique ni publication, et sans lien mécanistique plausible. Certaines (hyperthyroïdie, tachycardie orthostatique, hypertension pulmonaire) soulèvent des inquiétudes de sécurité.

<!-- review:begin fr-lic-20261106-thyrotropin_alfa-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Certaines (hyperthyroïdie, tachycardie orthostatique, hypertension pulmonaire) soulèvent des inquiétudes de sécurité. De plus, la seule AMM française est annulée et les données de sécurité de la notice manquent, ce qui bloque le criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-thyrotropin_alfa-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications, indication approuvée)
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Établir une hypothèse biologique crédible reliant la signalisation TSH/TSHR à la migraine, avant toute étude
- Réaliser une revue de la littérature et des registres d'essais cliniques ciblée
- Évaluer la compatibilité de la voie d'administration (injectable) avec toute indication envisagée

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la seule AMM française est annulée et les données de sécurité de la notice manquent, ce qui bloque le criblage de sécurité » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 68937442 (THYROGEN 0) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Thyrogen (thyrotropin alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b52dfa36-f90b-4e19-9b5e-26db9d04df2b) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de THYROGEN 0,9 mg, poudre pour solution injectable est citée | Section sourcée ajoutée | [THYROGEN 0,9 mg, poudre pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/thyrogen-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

