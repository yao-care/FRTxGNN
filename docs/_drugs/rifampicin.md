---
layout: default
title: Rifampicin
parent: Preuves modérées (L3-L4)
nav_order: 666
evidence_level: L4
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "rifampicin"
predicted_indications: ["conjunctivitis", "multiple endocrine neoplasia", "acne (disease)", "conjunctivitis (disease)", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "rheumatoid arthritis", "acute contagious conjunctivitis", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
description: "Rifampicin : nouvelle indication prédite, Conjonctivite (conjunctivitis) (niveau de preuve L4). En France, AMM dans la BDPM : 6 (valides : 6)"
---

# Rifampicin
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **10** 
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

## Rifampicin: Conjonctivite (conjunctivitis)
{: .text-alpha }

## Résumé en Une Phrase

La rifampicine est un antibiotique initialement utilisé pour le traitement de la tuberculose pulmonaire.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **conjonctivite**,
mais aucun essai clinique n'est enregistré et les **20 publications** disponibles sont anciennes ou indirectes (études de sensibilité bactérienne, cas cliniques, un essai sur le trachome de 1975).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Conjonctivite (conjunctivitis) |
| Score de Prédiction TxGNN | 0.9995 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : 6 sur 6) |
| Nombre d'AMM | 6 (valides : 6) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Rifampicin (traduction non officielle) : « La rifampicine inhibe l'activité de l'ARN polymérase ADN-dépendante chez les organismes sensibles de Mycobacterium tuberculosis. Plus précisément, elle interagit avec l'ARN polymérase bactérienne mais n'inhibe pas l'enzyme des mammifères. » Texte original en anglais : "Rifampin inhibits DNA-dependent RNA polymerase activity in susceptible Mycobacterium tuberculosis organisms. Specifically, it interacts with bacterial RNA polymerase but does not inhibit the mammalian enzyme." ([DailyMed: rifampin prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8be91604-d7cd-4f2b-997d-e3364e4092e5), version du 2026-05-05 ; consulté le 2026-11-19). D'après les connaissances générales, la rifampicine est un inhibiteur de l'ARN polymérase bactérienne à large spectre, dont l'efficacité dans la tuberculose pulmonaire est établie.

Cette activité antibactérienne est biologiquement plausible pour les conjonctivites bactériennes, notamment celles dues aux bactéries à Gram positif et à *Chlamydia*. La littérature rapporte des essais anciens sur le trachome (pommade de rifampicine à 1 %, 1975) et sur l'infection oculaire à *Chlamydia trachomatis* (1977), ainsi que des données de sensibilité des germes isolés dans des conjonctivites.

Cependant, la rifampicine n'est pas un traitement établi de la conjonctivite. Les preuves restent indirectes et anciennes, et la prédiction du modèle ne repose pas sur des essais modernes.

Les autres indications prédites (rang 2 à 10) sont moins étayées : l'acné (littérature surtout centrée sur l'hidradénite suppurée, avec l'association clindamycine + rifampicine recommandée dans les lignes directrices) et la polyarthrite rhumatoïde (petites études des années 1988-1993 aux résultats limités ou inconstants) ont des preuves indirectes. Pour le VIH, les essais concernent la co-infection TB/VIH et les interactions médicamenteuses, sans activité anti-VIH démontrée. Les autres prédictions n'ont aucune preuve.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement pour la conjonctivite.

## Preuves de la Littérature

Les publications les plus pertinentes sont listées ci-dessous (la majorité n'est pas classée formellement et aucune n'est un essai randomisé récent).

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [1096630](https://pubmed.ncbi.nlm.nih.gov/1096630/) | 1975 | Essai clinique contrôlé | Am J Ophthalmol | Pommade de tétracycline 1 % ou de rifampicine 1 % contre acide borique dans le trachome endémique en Tunisie (environ 230 enfants, 10 semaines) |
| [322700](https://pubmed.ncbi.nlm.nih.gov/322700/) | 1977 | Essai ouvert | Br J Ophthalmol | Pommade de rifampicine 1 % vs chloramphénicol dans l'infection oculaire à *Chlamydia* (63 patients) ; 3 semaines insuffisantes, 6 à 7 semaines : environ 90 % de guérison clinique et microbiologique |
| [33457332](https://pubmed.ncbi.nlm.nih.gov/33457332/) | 2020 | Étude de sensibilité microbiologique | Adv Biomed Res | Étiologie bactérienne et sensibilité aux antibiotiques des isolats de conjonctivite à Kashan (Iran) |
| [21191558](https://pubmed.ncbi.nlm.nih.gov/21191558/) | 2010 | Étude de sensibilité microbiologique | Rev Esp Quimioter | Sensibilité aux antibiotiques de *Corynebacterium macginleyi* responsable de conjonctivite |
| [8363150](https://pubmed.ncbi.nlm.nih.gov/8363150/) | 1993 | Étude microbiologique | An Esp Pediatr | Conjonctivite néonatale : germes isolés et sensibilité aux antibiotiques |
| [39336466](https://pubmed.ncbi.nlm.nih.gov/39336466/) | 2024 | Cas clinique | Medicina (Kaunas) | Syndrome oculoglandulaire de Parinaud avec ADN de *Bartonella* détecté dans la cornée et la conjonctive |
| [3191080](https://pubmed.ncbi.nlm.nih.gov/3191080/) | 1988 | Cas cliniques | Br J Ophthalmol | Abcès cornéens marginaux associés à une ophtalmie chlamydienne de l'adulte |
| [5005929](https://pubmed.ncbi.nlm.nih.gov/5005929/) | 1971 | Revue | Ann Ophthalmol | Revue générale sur la rifampicine |
| [1247775](https://pubmed.ncbi.nlm.nih.gov/1247775/) | 1976 | Lettre | Br Med J | Toxicité oculaire due à la rifampicine |
| [4250391](https://pubmed.ncbi.nlm.nih.gov/4250391/) | 1970 | Non classé | Arch Ophtalmol | Utilisation de la rifampicine en ophtalmologie |

## Informations de Marché en France

Le statut à jour des AMM associées figure dans l'Aperçu rapide et dans le tableau ci-dessous ; le texte de l'indication approuvée n'est pas renseigné.

<!-- review:begin fr-lic-20261106-rifampicin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une sixième AMM annulée (RIFATER, comprimé enrobé, n° 64208131) figure également dans les données. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-rifampicin-1 -->

<!-- review:begin fr-lic-20261201s-rifampicin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le médicament est commercialisé : les 6 AMM associées sont valides (6 sur 6) ; le texte de l'indication approuvée n'est pas renseigné. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-rifampicin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63096551 | RIFADINE IV 600 mg, poudre et solvant pour solution pour perfusion | Poudre et solvant pour solution pour perfusion | SANOFI WINTHROP INDUSTRIE | Active |
| 66404004 | RIMACTAN 300 mg, gélule | Gélule | SANDOZ | Active |
| 67876901 | RIFADINE 300 mg, gélule | Gélule | SANOFI WINTHROP INDUSTRIE | Active |
| 64085981 | RIFADINE 2 POUR CENT, suspension buvable | Suspension buvable | SANOFI WINTHROP INDUSTRIE | Active |
| 63898512 | RIFINAH 300 mg/150 mg, comprimé enrobé | Comprimé enrobé | SANOFI WINTHROP INDUSTRIE | Active |
| 64208131 | RIFATER, comprimé enrobé | Comprimé enrobé | SANOFI WINTHROP INDUSTRIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-rifampicin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RIFADINE IV 600 mg, poudre et solvant pour solution pour perfusion (code CIS 63096551), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Elles procèdent de l'activité antibactérienne et des caractéristiques pharmacocinétiques de la rifampicine. Elles tiennent compte à la fois des études cliniques auxquelles a donné lieu ce médicament et de sa place dans l'éventail des produits antibactériens actuellement disponibles.

Source : [RIFADINE IV 600 mg, poudre et solvant pour solution pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63096551/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63096551 ; date d'AMM : 1981-05-21 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-rifampicin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : insuffisance hépatique et hépatopathies (dont hépatite et insuffisance hépatique aiguë), porphyries, maladies de la vésicule biliaire, thrombocytopénie, neutropénie, agranulocytose, pancytopénie, anémies (dont aplasique et macrocytaire), diabète et acidocétose diabétique, goutte, neuropathies périphériques, abus ou dépendance à une substance, acétylation lente, troubles anxieux, névrotiques et dysthymiques, méningite non infectieuse.
- **Interactions médicamenteuses** : 256 interactions recensées. Parmi les principales (niveau modéré) : oméprazole, rabéprazole, doxycycline, hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, metformine, pioglitazone, bupropion, aprépitant, morphine, métronidazole, clarithromycine, canagliflozine, chlorpropamide, calcitriol, calcifédiol et cholécalciférol. La rifampicine est un inducteur puissant du CYP3A4 et de la P-gp, ce qui réduit l'exposition à de nombreux médicaments associés.
- Les mises en garde de la notice ne sont pas disponibles dans les données ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la conjonctivite repose sur des preuves de niveau L4 : études anciennes (1970-1977), données de sensibilité et cas cliniques, sans aucun essai enregistré. La rifampicine n'est pas un traitement établi de la conjonctivite, et son usage large risquerait de favoriser des résistances au détriment de la tuberculose.

<!-- review:begin fr-lic-20261201s-rifampicin-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Par ailleurs, les 6 AMM françaises sont valides (6 sur 6). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-rifampicin-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications officielles issues de la notice ANSM (lacune bloquante pour l'évaluation de sécurité)
- Données sur le mécanisme d'action (DrugBank)
- Évaluation de la faisabilité d'une formulation ophtalmique (voie d'administration non déterminée)
- Études contrôlées récentes de rifampicine topique dans des conjonctivites bactériennes ou chlamydiennes, comparées aux traitements de référence
- Analyse du risque de résistance et du bénéfice-risque par rapport aux antibiotiques ophtalmiques existants

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Une sixième AMM annulée (RIFATER, comprimé enrobé, n° 64208131) figure également dans les données » | Corrigé (révisé le 2026-12-01 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: rifampin prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8be91604-d7cd-4f2b-997d-e3364e4092e5) |
| 2026-12-01 | « 6 AMM valides sur 6 » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | phrase « 6 AMM valides » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RIFADINE IV 600 mg, poudre et solvant pour solution pour perfusion est citée | Section sourcée ajoutée | [RIFADINE IV 600 mg, poudre et solvant pour solution pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63096551/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

