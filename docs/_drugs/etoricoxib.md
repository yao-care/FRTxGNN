---
layout: default
title: Etoricoxib
parent: Prédiction du modèle uniquement (L5)
nav_order: 309
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "etoricoxib"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease", "headache disorder", "trigeminal autonomic cephalalgia"]
description: "Etoricoxib : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L5). En France, AMM dans la BDPM : 14 (valides : 14)"
---

# Etoricoxib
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

## Etoricoxib: Migraine (migraine disorder)
{: .text-alpha }

## Résumé en Une Phrase

L'étoricoxib est un inhibiteur sélectif de la COX-2, utilisé dans le traitement de pathologies douloureuses et inflammatoires (arthrose, polyarthrite rhumatoïde, spondylarthrite ankylosante, goutte, douleur aiguë).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **migraine**, mais aucun essai clinique n'est enregistré et une seule publication indirecte (une revue de portée sur les céphalées liées au jeûne) est associée à cette prédiction.
Le niveau de preuve est donc faible : la prédiction repose essentiellement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Migraine (migraine disorder) |
| Score de Prédiction TxGNN | 0.9990 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 14 sur 14) |
| Nombre d'AMM | 14 (valides : 14) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Etoricoxib est (traduction non officielle) : « Inhibiteur de la cyclo-oxygénase-2 ». Texte original en anglais : "Cyclooxygenase-2 inhibitor" ([ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations pharmacologiques connues, l'étoricoxib cible la COX-2 (gène PTGS2) et réduit la synthèse des prostaglandines, notamment la PGE2.

La PGE2 intervient dans l'inflammation neurogène et la sensibilisation trigémino-vasculaire de la migraine. Un lien mécanistique plausible existe donc entre l'indication d'origine (douleur inflammatoire) et la migraine. Une étude préclinique chez le rat (PMID 29209105) a examiné l'effet d'AINS, dont l'étoricoxib, sur la libération de CGRP et de PGE2 par les ganglions trigéminés, ce qui soutient indirectement cette hypothèse.

Il faut toutefois rester prudent : la seule publication liée à la prédiction « migraine » est une revue de portée sur les céphalées de jeûne pendant le Ramadan, qui ne teste pas l'étoricoxib dans la migraine. Le score très élevé du modèle n'est pas confirmé par des données cliniques.

**Autres prédictions du modèle (à titre d'information) :**
- **Céphalées (headache disorder)** : le signal le plus étayé, avec des cas rapportés de réponse à l'étoricoxib (céphalée poignardante primaire, céphalée de toux secondaire, céphalées sensibles à l'indométacine). Niveau L4, uniquement des cas cliniques.
- **Céphalalgies trigémino-autonomiques** : une seule série observationnelle (PMID 35277974). Niveau L4.
- **Hypertension pulmonaire** : probable faux positif. L'inhibition de la COX-2 réduit la prostacycline vasodilatatrice, ce qui serait défavorable, et le seul article est un cas d'hyperkaliémie et d'insuffisance rénale aiguë.
- **Cardiopathie cyphoscoliotique** : aucun lien plausible, et le risque cardiovasculaire des coxibs plaide contre cet usage.
- **Atrophodermie vermiculée, ulérythème ophryogène, hypertrophie bénigne de la prostate** : aucune donnée, prédiction uniquement (L5).

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune publication ne teste directement l'étoricoxib dans la migraine. Les publications ci-dessous sont celles liées aux prédictions les plus proches (migraine et céphalées).

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [42841395](https://pubmed.ncbi.nlm.nih.gov/42841395/) | 2026 | Revue de portée | Pain management | Synthèse sur les céphalées liées au jeûne pendant le Ramadan ; preuve indirecte, sans test de l'étoricoxib dans la migraine |
| [29209105](https://pubmed.ncbi.nlm.nih.gov/29209105/) | 2017 | Préclinique (rat) | Mediators of inflammation | Effets de l'étoricoxib, du nimésulide et du kétoprofène sur la libération de CGRP et de PGE2 par les ganglions trigéminés du rat |
| [35277974](https://pubmed.ncbi.nlm.nih.gov/35277974/) | 2022 | Série de cas | Headache | Céphalées sensibles à l'indométacine répondant à l'étoricoxib et au célécoxib |
| [36893522](https://pubmed.ncbi.nlm.nih.gov/36893522/) | 2023 | Cas clinique | Clinical neurology and neurosurgery | Deux patients atteints de céphalée de toux secondaire ayant répondu à l'étoricoxib |
| [17883876](https://pubmed.ncbi.nlm.nih.gov/17883876/) | 2007 | Cas clinique | Journal of medical case reports | Utilisation de l'étoricoxib dans une céphalée poignardante idiopathique |
| [18171381](https://pubmed.ncbi.nlm.nih.gov/18171381/) | 2008 | Cas clinique / série | European journal of neurology | La céphalée poignardante primaire peut répondre à l'étoricoxib |
| [25229174](https://pubmed.ncbi.nlm.nih.gov/25229174/) | 2014 | Cas clinique (événement indésirable) | Clinical neuropharmacology | Syndrome de vasoconstriction cérébrale réversible possiblement induit par l'étoricoxib (signal de sécurité) |
| [21373319](https://pubmed.ncbi.nlm.nih.gov/21373319/) | 2010 | Cas clinique (événement indésirable) | International journal of emergency medicine | Hyperkaliémie menaçante et insuffisance rénale aiguë induites par l'étoricoxib, avec le telmisartan (signal de sécurité) |

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné pour ces AMM.

<!-- review:begin fr-lic-20261106-etoricoxib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 14 AMM recensées sont annulées. Le texte d'indication approuvée n'est pas renseigné pour ces AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-etoricoxib-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66514714 | ETORICOXIB BIOGARAN 30 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 65716563 | ETORICOXIB VIATRIS 30 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 65646086 | ARCOXIA 30 mg, comprimé pelliculé | Comprimé pelliculé | ORGANON (HOLLANDE) | Active |
| 61350702 | ETORICOXIB KRKA 60 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 65612340 | ETORICOXIB BIOGARAN 60 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 62175533 | ETORICOXIB SANDOZ 60 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 60661561 | ETORICOXIB ARROW 30 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 62496336 | ETORICOXIB ZYDUS FRANCE 60 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 63964446 | ARCOXIA 60 mg, comprimé pelliculé | Comprimé pelliculé | ORGANON (HOLLANDE) | Active |
| 64549684 | ETORICOXIB KRKA 30 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 67630127 | ETORICOXIB ZYDUS FRANCE 30 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 64722467 | ETORICOXIB ARROW 60 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 65726187 | ETORICOXIB VIATRIS 60 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 62718662 | ETORICOXIB SANDOZ 30 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-etoricoxib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ETORICOXIB ARROW 30 mg, comprimé pelliculé (code CIS 60661561), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ETORICOXIB ARROW est indiqué, chez les adultes et adolescents âgés de 16 ans et plus, dans le traitement symptomatique de l’arthrose.
> La décision de prescrire un inhibiteur sélectif de la COX‑2 doit être basée sur l’évaluation de l’ensemble des risques spécifiques à chaque patient (voir rubriques 4.3 et 4.4).

Source : [ETORICOXIB ARROW 30 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60661561/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60661561 ; date d'AMM : 2017-07-10 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-etoricoxib-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : une seule entrée, de nature pharmacologique, correspondant à la cible COX-2 (PTGS2) de l'étoricoxib ; aucun niveau de gravité n'est précisé.
- **Signaux issus de la littérature** :
  - syndrome de vasoconstriction cérébrale réversible possiblement induit par l'étoricoxib (cas clinique) ;
  - hyperkaliémie menaçante et insuffisance rénale aiguë, dans un contexte de traitement par telmisartan et de régime pauvre en sodium (cas clinique) ;
  - les inhibiteurs de la COX-2 sont associés à un risque cardiovasculaire accru, qui doit être pris en compte pour toute nouvelle indication.

Les mises en garde et contre-indications officielles ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Aucun essai clinique ne soutient la migraine, la preuve se limite à une prédiction du modèle, à des données précliniques et à une revue indirecte (niveau L4). Les données de sécurité officielles sont absentes, ce qui bloque le passage à l'évaluation de sécurité.
- Le signal le plus solide concerne des phénotypes de céphalées spécifiques (céphalée poignardante, céphalée de toux, céphalées sensibles à l'indométacine), mais uniquement sous forme de cas cliniques.

<!-- review:begin fr-lic-20261106-etoricoxib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les produits n'ont plus d'AMM valide en France, et les données de sécurité officielles sont absentes, ce qui bloque le passage à l'évaluation de sécurité. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-etoricoxib-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications), ce qui constitue un point bloquant.
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank).
- Vérifier si l'étoricoxib reste disponible par un autre circuit.
- Mener une revue systématique ou un essai randomisé ciblant la migraine ou les céphalées sensibles aux AINS.
- Établir un plan d'évaluation du risque cardiovasculaire, rénal (hyperkaliémie) et cérébrovasculaire avant toute évaluation clinique.

<!-- review:begin fr-lic-20261106-etoricoxib-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Élucider les raisons de l'annulation des 14 AMM, et vérifier si l'étoricoxib reste disponible par un autre circuit. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-etoricoxib-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 14 AMM recensées sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « es produits n'ont plus d'AMM valide en France, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Élucider les raisons de l'annulation des 14 AMM, et v » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ETORICOXIB ARROW 30 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [ETORICOXIB ARROW 30 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60661561/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

