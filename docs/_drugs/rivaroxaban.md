---
layout: default
title: Rivaroxaban
parent: Prédiction du modèle uniquement (L5)
nav_order: 675
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Rivaroxaban : nouvelle indication prédite, Polyarthrite rhumatoïde (niveau de preuve L5). Indication d'origine : Non renseignée dans les données compilées"
monitor_inn: "RIVAROXABAN"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
---

# Rivaroxaban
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

## Rivaroxaban : De l'anticoagulation à la polyarthrite rhumatoïde
{: .text-alpha }

## Résumé en Une Phrase

Rivaroxaban est un anticoagulant oral inhibiteur direct du facteur Xa. Les données compilées pour ce rapport ne contiennent toutefois pas de texte d'indication officiel pour les AMM françaises.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **polyarthrite rhumatoïde**, mais **aucun essai clinique** ni **aucune publication** n'évalue réellement cet usage : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données compilées |
| Nouvelle Indication Prédite | Polyarthrite rhumatoïde |
| Score de Prédiction TxGNN | 0,9957 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Rivaroxaban (traduction non officielle) : « XARELTO est un inhibiteur sélectif du FXa. Il ne nécessite pas de cofacteur (tel que l'antithrombine III) pour son activité. Le rivaroxaban inhibe le FXa libre et l'activité de la prothrombinase. Le rivaroxaban n'a pas d'effet direct sur l'agrégation plaquettaire, mais inhibe indirectement l'agrégation plaquettaire induite par la thrombine. » Texte original en anglais : "XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610), version du 2026-09-10 ; consulté le 2026-11-19). D'après les connaissances générales, le rivaroxaban est un inhibiteur du facteur Xa, utilisé en prévention et traitement des événements thromboemboliques.

Une hypothèse indirecte existe : l'inflammation auto-immune est associée à un état d'hypercoagulabilité et à une génération accrue de thrombine, qui pourrait être une cible de l'inhibition du facteur Xa. Une revue française de 2021 sur le test de génération de thrombine dans les maladies auto-immunes va dans ce sens, mais sans évaluer le rivaroxaban.

Cette hypothèse ne suggère **aucune activité modificatrice de la maladie**. Le score élevé du modèle (0,9957) n'est pas corroboré par des données cliniques.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune de ces publications n'évalue le rivaroxaban comme traitement de la polyarthrite rhumatoïde.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Revue | JAMA | Diagnostic et traitement de la thromboembolie veineuse des membres inférieurs ; contexte thromboembolique, pas d'évaluation dans la polyarthrite |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Revue | La Revue de médecine interne | Le test de génération de thrombine évalue l'hypercoagulabilité dans les maladies auto-immunes |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohorte | PloS one | Observance du rivaroxaban versus apixaban dans la fibrillation atriale non valvulaire |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Rapport de cas | Cureus | Infarctus cérébral thromboembolique chez une patiente de 88 ans sous corticoïdes pour polyarthrite rhumatoïde et anticoagulée ; la polyarthrite est une comorbidité |

## Informations de Marché en France

Aucun texte d'indication n'est disponible.

<!-- review:begin fr-lic-20261106-rivaroxaban-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont toutes annulées ; aucun texte d'indication n'est disponible. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-rivaroxaban-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60474483 | RIVAROXABAN EVOLUGEN 20 mg, comprimé pelliculé | Comprimé pelliculé | EVOLUPHARM | Active |
| 68216702 | RIVAROXABAN ACCORD 15 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 61711184 | RIVAROXABAN VIATRIS 15 mg + 20 mg, comprimé pelliculé | Comprimé pelliculé et comprimé pelliculé | VIATRIS (IRLANDE) | Active |
| 64290203 | RIVAROXABAN VIATRIS 15 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS (IRLANDE) | Active |
| 67071218 | XARELTO 20 mg, comprimé pelliculé | Comprimé pelliculé | BAYER AG (ALLEMAGNE) | Active |
| 64206365 | RIVAROXABAN ACCORD 20 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 63456736 | RIVAROXABAN EVOLUGEN 15 mg, comprimé pelliculé | Comprimé pelliculé | EVOLUPHARM | Active |
| 60393661 | XARELTO 15 mg + 20 mg, comprimé pelliculé | Comprimé pelliculé et comprimé pelliculé | BAYER AG (ALLEMAGNE) | Active |
| 66482647 | RIVAROXABAN SANDOZ 15 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 66050790 | RIVAROXABAN ZYDUS 20 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 68316841 | RIVAROXABAN CRISTERS 15 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 60654442 | RIVAROXABAN EG 15 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67336111 | RIVAROXABAN ARROW 10 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 66371376 | RIVAROXABAN ARROW 15 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 64140958 | RIVAROXABAN TEVA 10 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (ALLEMAGNE) | Active |
| 63787298 | RIVAROXABAN TEVA 20 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (ALLEMAGNE) | Active |
| 68525086 | RIVAROXABAN KRKA 15 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 60378887 | RIVAROXABAN ZENTIVA 2,5 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 66086174 | RIVAROXABAN KRKA 20 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 62533076 | RIVAROXABAN VIATRIS 2,5 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-rivaroxaban-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RIVAROXABAN ZENTIVA 2,5 mg, comprimé pelliculé (code CIS 60378887), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> RIVAROXABAN ZENTIVA, co-administré avec de l’acide acétylsalicylique (AAS) seul ou avec de l’AAS plus du clopidogrel ou de la ticlopidine, est indiqué pour la prévention des événements athérothrombotiques chez les patients adultes suite à un syndrome coronarien aigu (SCA) avec élévation des biomarqueurs cardiaques (voir rubriques 4.3, 4.4 et 5.1).
> RIVAROXABAN ZENTIVA, co-administré avec de l’acide acétylsalicylique (AAS), est indiqué pour la prévention des événements athérothrombotiques chez les patients adultes présentant une maladie coronarienne (MC) ou une maladie artérielle périphérique (MAP) symptomatique à haut risque d’événements ischémiques.

Source : [RIVAROXABAN ZENTIVA 2,5 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60378887/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60378887 ; date d'AMM : 2020-01-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-rivaroxaban-1 -->

## Considérations de Sécurité

- **Maladies associées à une contre-indication (graphe de connaissances)** : insuffisance hépatique, maladie rénale, pyo-uretère, maladie hépatique, maladie de la vésicule biliaire, trouble de la coagulation sanguine. Ces éléments proviennent du graphe de connaissances et non du texte de la notice.
- **Interactions médicamenteuses** : 100 interactions recensées, dont les principales de niveau **majeur** :
  - Acide acétylsalicylique (risque hémorragique)
  - Cobicistat
  - Déférasirox
  - Ibritumomab tiuxétan
  - Tositumomab (I-131)

  Des interactions de niveau modéré existent aussi, notamment avec la clarithromycine, la cimétidine, la dexaméthasone, l'aprépitant et le miconazole.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le score TxGNN est très élevé (0,9957), mais il n'existe ni essai clinique ni publication évaluant l'efficacité du rivaroxaban dans la polyarthrite rhumatoïde (niveau L5). Les données de sécurité officielles sont absentes.

<!-- review:begin fr-lic-20261106-rivaroxaban-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les données de sécurité officielles sont absentes et le médicament n'a plus d'AMM valide en France. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-rivaroxaban-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde, contre-indications, indications) pour le dépistage de sécurité
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Mener des études précliniques ou observationnelles sur le lien entre génération de thrombine et activité de la polyarthrite
- Clarifier le statut réglementaire en France
- Évaluer le rapport bénéfice/risque hémorragique chez des patients souvent sous corticoïdes ou AINS

<!-- review:begin fr-lic-20261201s-rivaroxaban-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Clarifier le statut réglementaire en France, 20 AMM valides étant recensées et le médicament étant commercialisé » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-rivaroxaban-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 20 MM recensées sont toutes annulées ; a » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et le médicament n'a plus d'AMM valide en France » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610) |
| 2026-12-01 | prémisse « 20 AMM valides » retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RIVAROXABAN ZENTIVA 2,5 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [RIVAROXABAN ZENTIVA 2,5 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60378887/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

