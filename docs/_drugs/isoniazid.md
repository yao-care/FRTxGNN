---
layout: default
title: Isoniazid
parent: Prédiction du modèle uniquement (L5)
nav_order: 416
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "isoniazid"
predicted_indications: ["conjunctivitis"]
description: "Isoniazid : nouvelle indication prédite, Conjonctivite (conjunctivitis) (niveau de preuve L5). En France, AMM dans la BDPM : 5 (valides : 5)"
---

# Isoniazid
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

## Isoniazid: Conjonctivite (conjunctivitis)
{: .text-alpha }

## Résumé en Une Phrase

L'isoniazide est un antituberculeux de référence, utilisé à l'origine pour le traitement de la tuberculose pulmonaire.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **conjonctivite**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : la prédiction repose uniquement sur le score du modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Conjonctivite (conjunctivitis) |
| Score de Prédiction TxGNN | 0.9936 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Isoniazid (traduction non officielle) : « L'isoniazide inhibe la synthèse des acides mycoliques, un composant essentiel de la paroi cellulaire bactérienne. À des concentrations thérapeutiques, l'isoniazide est bactéricide contre les organismes de Mycobacterium tuberculosis intracellulaires et extracellulaires en croissance active. » Texte original en anglais : "Isoniazid inhibits the synthesis of mycoloic acids, an essential component of the bacterial cell wall. At therapeutic levels isoniazid is bactericidal against actively growing intracellular and extracellular Mycobacterium tuberculosis organisms." ([DailyMed: isoniazid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dab7b7b-a3a9-47ef-b423-134bc6970d8b), version du 2026-09-04 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, l'isoniazide est une prodrogue activée par l'enzyme KatG des mycobactéries ; elle inhibe ensuite InhA et donc la synthèse des acides mycoliques de la paroi bactérienne. Cette action est spécifique des mycobactéries.

Ce mécanisme n'a pas de lien établi avec les causes usuelles de la conjonctivite (virales, bactériennes, allergiques). Un lien avec la tuberculose est concevable, par exemple la kératoconjonctivite phlycténulaire, une réaction d'hypersensibilité aux antigènes mycobactériens, mais il reste spéculatif et n'est étayé par aucune donnée disponible.

La prédiction repose donc uniquement sur le score élevé de TxGNN (0,9936), dont le raisonnement n'est pas interprétable ici. Il n'existe à ce stade aucun mécanisme plausible et documenté pour un repositionnement, par voie topique ou systémique, de l'isoniazide dans la conjonctivite.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné dans les données compilées.

<!-- review:begin fr-lic-20261106-isoniazid-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les cinq AMM recensées sont annulées. Le texte d'indication approuvée n'est pas renseigné dans les données compilées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-isoniazid-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63644987 | RIMIFON 50 mg, comprimé | Comprimé | PHARMHOLDING (LUXEMBOURG) | Active |
| 69515643 | RIMIFON 500 mg/5 ml, solution injectable/pour perfusion | Solution injectable ou pour perfusion | PHARMHOLDING (LUXEMBOURG) | Active |
| 69568222 | RIMIFON 150 mg, comprimé | Comprimé | PHARMHOLDING (LUXEMBOURG) | Active |
| 63898512 | RIFINAH 300 mg/150 mg, comprimé enrobé | Comprimé enrobé | SANOFI WINTHROP INDUSTRIE | Active |
| 64208131 | RIFATER, comprimé enrobé | Comprimé enrobé | SANOFI WINTHROP INDUSTRIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-isoniazid-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RIMIFON 50 mg, comprimé (code CIS 63644987), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> RIMIFON 50 mg, comprimé est indiqué chez les adultes et chez les enfants dans les situations suivantes (voir rubriques 4.2, 4.4 et 5.1) :
> · Traitement curatif de la tuberculose active pulmonaire et extra-pulmonaire.
> · Traitement de la primo-infection tuberculeuse.
> · Chimioprophylaxie de la tuberculose selon les recommandations en vigueur.
> · Traitement des infections à mycobactéries atypiques, en particulier à Mycobacterium kansasii et autres infections à Mycobacterium en fonction de la sensibilité déterminée par la C.M.I.

Source : [RIMIFON 50 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63644987/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63644987 ; date d'AMM : 2016-11-29 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-isoniazid-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : insuffisance hépatique (y compris aiguë), hépatite et maladies du foie, porphyries (y compris héréditaire et troubles du métabolisme des porphyrines), maladies de la vésicule biliaire, diabète et acidocétose diabétique, goutte, neuropathie périphérique et maladies du système nerveux périphérique, abus ou dépendance à des substances, et statut d'acétylateur lent.
- **Interactions médicamenteuses** : 242 interactions recensées. Parmi les principales, de niveau modéré : antidiabétiques (acarbose, metformine, pioglitazone, alogliptine, canagliflozine, dapagliflozine, chlorpropamide, albiglutide), métronidazole, budésonide, vitamine D et dérivés (cholécalciférol, calcifédiol, calcitriol), alosétron et acide picosulfurique. De niveau mineur : corticoïdes (hydrocortisone, triamcinolone, dexaméthasone, bétaméthasone).

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être intégrées. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique, sans publication et sans mécanisme plausible. De plus, le médicament est commercialisé en France (5 AMM valides sur 5), mais les données de sécurité officielles manquent, ce qui bloque l'étape de criblage de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser les mises en garde et contre-indications de la notice officielle (site de l'ANSM), car il s'agit d'un point bloquant.
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank).
- Mener une revue de la littérature pour rechercher un lien entre l'isoniazide et les atteintes oculaires (par exemple la kératoconjonctivite phlycténulaire).
- Évaluer la compatibilité des voies d'administration (une voie topique oculaire n'existe pas dans les formes recensées).
- Examiner le profil de sécurité, notamment hépatique et neurologique, au regard d'une éventuelle nouvelle population cible.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les cinq AMM recensées sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: isoniazid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dab7b7b-a3a9-47ef-b423-134bc6970d8b) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RIMIFON 50 mg, comprimé est citée | Section sourcée ajoutée | [RIMIFON 50 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63644987/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

