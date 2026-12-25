---
layout: default
title: Isotretinoin
parent: Prédiction du modèle uniquement (L5)
nav_order: 417
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "isotretinoin"
predicted_indications: ["malignant hypertensive renal disease"]
description: "Isotretinoin : nouvelle indication prédite, Malignant hypertensive renal disease (niveau de preuve L5). En France, AMM dans la BDPM : 17 (valides : 17)"
---

# Isotretinoin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Isotretinoin: Malignant hypertensive renal disease
{: .text-alpha }

## Résumé en Une Phrase

En pratique, elle est connue en France sous des marques comme Procuta, Curacne ou Contracne.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**hypertension rénovasculaire maligne**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Malignant hypertensive renal disease |
| Score de Prédiction TxGNN | 0.9901 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 17 sur 17) |
| Nombre d'AMM | 17 (valides : 17) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Isotretinoin (traduction non officielle) : « Le mécanisme d'action exact de Zenatane dans le traitement de l'acné nodulaire sévère et rebelle chez les patients non enceintes âgés de 12 ans et plus présentant de multiples nodules inflammatoires d'un diamètre de 5 mm ou plus, ne répondant pas au traitement conventionnel, y compris aux antibiotiques systémiques, est inconnu. L'isotrétinoïne, un rétinoïde, inhibe la fonction des glandes sébacées et la kératinisation. » Texte original en anglais : "The exact mechanism of action of Zenatane in the treatment of severe recalcitrant nodular acne in nonpregnant patients 12 years of age and older with multiple inflammatory nodules with a diameter of 5 mm or greater who are unresponsive to conventional therapy, including systemic antibiotics is unknown. Isotretinoin, a retinoid, inhibits sebaceous gland function and keratinization." ([DailyMed: Zenatane (isotretinoin) prescribing information, Dr. Reddy's Laboratories Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=27b3cf26-f22e-5b70-1c24-009933b7c6ee), version du 2026-09-20 ; consulté le 2026-11-19). Le seul élément de soutien est le score élevé du modèle (0,9901). Aucune voie biologique plausible reliant l'isotrétinoïne au contrôle de la pression artérielle dans l'hypertension rénovasculaire n'a été établie.

La signalisation des rétinoïdes a été explorée dans des modèles expérimentaux de régulation de la rénine et de remodelage vasculaire, mais cette piste reste spéculative et sans données cliniques. De plus, l'indication d'origine retenue par le graphe (hypertension) ne correspond pas à l'usage connu du médicament en France, qui est lié à l'acné sévère sous forme de capsules molles. Les AMM compilées ne contiennent d'ailleurs aucun texte d'indication.

Les deux prédictions ne constituent donc pas des signaux indépendants.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Les AMM recensées figurent dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261106-isotretinoin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 17 AMM sont annulées. Les 5 premières listées dans les données compilées : » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Le tableau des AMM de cette page est désormais généré à partir des données BDPM ; la mention du nombre d'AMM affichées dans l'ancien tableau et les nombres d'AMM écrits en dur sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-isotretinoin-1 -->

<!-- review:begin fr-lic-20261106-isotretinoin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une formulation topique (ROACCUTANE 0,05 %, gel pour application locale, SERP, AMM 66296030) figure également parmi les AMM annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-isotretinoin-2 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69316449 | PROCUTA 5 mg, capsule molle | Capsule molle | EXPANSCIENCE | Active |
| 62318935 | CURACNE 10 mg, capsule molle | Capsule molle | PIERRE FABRE MEDICAMENT | Active |
| 67682298 | PROCUTA 40 mg, capsule molle | Capsule molle | EXPANSCIENCE | Active |
| 62872308 | ISOTRETINOINE ACNETRAIT 40 mg, capsule molle | Capsule molle | ARROW GENERIQUES | Active |
| 67952249 | PROCUTA 20 mg, capsule molle | Capsule molle | EXPANSCIENCE | Active |
| 64677698 | CONTRACNE 40 mg, capsule molle | Capsule molle | LABORATOIRES BAILLEUL (LUXEMBOURG) | Active |
| 62899611 | CURACNE 5 mg, capsule molle | Capsule molle | PIERRE FABRE MEDICAMENT | Active |
| 66017541 | CONTRACNE 5 mg, capsule molle | Capsule molle | LABORATOIRES BAILLEUL (LUXEMBOURG) | Active |
| 60265569 | ISOTRETINOINE ACNETRAIT 20 mg, capsule molle | Capsule molle | ARROW GENERIQUES | Active |
| 62121489 | ISOTRETINOINE ACNETRAIT 10 mg, capsule molle | Capsule molle | ARROW GENERIQUES | Active |
| 65250375 | PROCUTA 10 mg, capsule molle | Capsule molle | EXPANSCIENCE | Active |
| 69164379 | CURACNE 20 mg, capsule molle | Capsule molle | PIERRE FABRE MEDICAMENT | Active |
| 66296030 | ROACCUTANE 0,05 POUR CENT, gel pour application locale | Gel pour application | SERP | Active |
| 64237574 | CONTRACNE 20 mg, capsule molle | Capsule molle | LABORATOIRES BAILLEUL (LUXEMBOURG) | Active |
| 61654491 | CURACNE 40 mg, capsule molle | Capsule molle | PIERRE FABRE MEDICAMENT | Active |
| 63918395 | CONTRACNE 10 mg, capsule molle | Capsule molle | LABORATOIRES BAILLEUL (LUXEMBOURG) | Active |
| 64168039 | ISOTRETINOINE ACNETRAIT 5 mg, capsule molle | Capsule molle | ARROW GENERIQUES | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-isotretinoin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ISOTRETINOINE ACNETRAIT 20 mg, capsule molle (code CIS 60265569), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Acnés sévères (telles que acné nodulaire, acné conglobata ou acné susceptible d'entraîner des cicatrices définitives) résistantes à des cures appropriées de traitement classique comportant des antibiotiques systémiques et un traitement topique.

Source : [ISOTRETINOINE ACNETRAIT 20 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60265569/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60265569 ; date d'AMM : 2001-12-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-isotretinoin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : troubles anxieux, troubles névrotiques et dysthymiques, maladie rénale, pancréatite, maladie hépatique, maladie de la vésicule biliaire, angio-œdème (y compris héréditaire et acquis), maladie inflammatoire de l'intestin, ostéoporose, lupus érythémateux systémique, troubles psychotiques et mentaux (dont schizophréniformes et schizo-affectifs), carence en potassium, diabète et acidocétose diabétique, neutropénie, agranulocytose et trouble hypotensif.
- **Interactions médicamenteuses** : 98 interactions recensées. Parmi les principales :
  - **Majeures** : doxycycline, minocycline, tétracycline, vitamine A.
  - **Modérées** : corticoïdes (bétaméthasone, budésonide, dexaméthasone, hydrocortisone, prednisolone, prednisone, triamcinolone), warfarine, dicoumarol, éthanol, naltrexone, nitisinone, fostamatinib, ivacaftor, lumacaftor, abamétapir (topique).

Veuillez consulter la notice pour les mises en garde et contre-indications officielles, qui n'ont pas pu être compilées.

Le profil de risque connu de l'isotrétinoïne (tératogénicité, effets sur les lipides, atteintes hépatiques et rénales potentielles) est défavorable pour des patients souffrant d'hypertension maligne avec atteinte rénale. Les 98 interactions compliqueraient en outre l'association aux traitements antihypertenseurs.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai ni publication.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications), actuellement bloquant pour le criblage de sécurité
- Obtenir les données sur le mécanisme d'action (requête DrugBank)
- Disposer de données précliniques ou cliniques, ou d'une revue de la littérature, soutenant un lien entre rétinoïdes et hypertension rénovasculaire
- Évaluer la faisabilité de la voie d'administration

<!-- review:begin fr-lic-20261106-isotretinoin-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Évaluer la faisabilité de la voie d'administration et l'intérêt réglementaire, vu l'annulation de toutes les AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-isotretinoin-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 17 AMM sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Une formulation topique (ROACCUTANE 0,05 %, gel pour application locale, SERP, AMM 66296030) figure également parmi les AMM annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et l'intérêt réglementaire, vu l'annulation de toutes les AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zenatane (isotretinoin) prescribing information, Dr. Reddy's Laboratories Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=27b3cf26-f22e-5b70-1c24-009933b7c6ee) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ISOTRETINOINE ACNETRAIT 20 mg, capsule molle est citée | Section sourcée ajoutée | [ISOTRETINOINE ACNETRAIT 20 mg, capsule molle — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60265569/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

