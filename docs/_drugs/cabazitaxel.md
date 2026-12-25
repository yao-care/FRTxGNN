---
layout: default
title: Cabazitaxel
parent: Prédiction du modèle uniquement (L5)
nav_order: 126
evidence_level: L5
indication_count: 10
monitor_inn: "CABAZITAXEL"
predicted_indications: ["female breast carcinoma", "sickle cell-hemoglobin E disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "sickle cell-hemoglobin d disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin c disease syndrome", "HIV infectious disease", "hyperthyroidism", "neuroblastoma", "rheumatoid arthritis"]
last_modified_at: 2026-12-25
description: "Cabazitaxel : nouvelle indication prédite, Carcinome du sein chez la femme (female breast carcinoma) (niveau de preuve L5). En France, AMM dans la BDPM : 7 (valides : 5)"
---

# Cabazitaxel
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

## Cabazitaxel : taxane stabilisant les microtubules → carcinome du sein chez la femme (female breast carcinoma)
{: .text-alpha }

## Résumé en Une Phrase

Cabazitaxel est un taxane semi-synthétique qui stabilise les microtubules et bloque la division cellulaire.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **carcinome du sein chez la femme (female breast carcinoma)**,
mais les données compilées pour ce rapport ne contiennent **aucun essai clinique enregistré** ; elles comprennent **20 publications**, dont une seule étude clinique de phase II directement centrée sur le cancer du sein, le reste étant surtout préclinique ou de type revue.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Carcinome du sein chez la femme (female breast carcinoma) |
| Score de Prédiction TxGNN | 0,9992 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 7) |
| Nombre d'AMM | 7 (valides : 5) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cabazitaxel (traduction non officielle) : « Le cabazitaxel est un inhibiteur des microtubules. Le cabazitaxel se lie à la tubuline et favorise son assemblage en microtubules tout en inhibant simultanément leur désassemblage. Cela entraîne la stabilisation des microtubules, ce qui se traduit par l'inhibition des fonctions cellulaires mitotiques et interphasiques. » Texte original en anglais : "Cabazitaxel is a microtubule inhibitor. Cabazitaxel binds to tubulin and promotes its assembly into microtubules while simultaneously inhibiting disassembly. This leads to the stabilization of microtubules, which results in the inhibition of mitotic and interphase cellular functions." ([DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa), version du 2025-10-07 ; consulté le 2026-11-19). Sur la base des informations connues, le cabazitaxel appartient à la classe des taxanes, comme le paclitaxel et le docétaxel, dont l'activité dans le cancer du sein est établie. Il stabilise les microtubules et inhibe la mitose.

Il est conçu pour être un mauvais substrat de la glycoprotéine P, ce qui lui permettrait de conserver une activité dans des tumeurs résistantes aux taxanes. Des travaux précliniques sur des lignées de cancer du sein (dont le cancer du sein triple négatif) vont dans ce sens, mais le lien reste indirect.

La littérature est majoritairement préclinique (nanovecteurs, co-formulations, mécanismes de résistance) ou composée de revues sur la classe des taxanes. Deux publications rapportent des études cliniques de phase II sur le cancer du sein (GENEVIEVE et son suivi à long terme). Elles ne remplacent pas des essais de phase 3.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [28768217](https://pubmed.ncbi.nlm.nih.gov/28768217/) | 2017 | ECR de phase II | Eur J Cancer | GENEVIEVE : cabazitaxel versus paclitaxel hebdomadaire en néoadjuvant (cancer du sein triple négatif ou luminal B/HER2-négatif) ; critère principal : taux de réponse complète pathologique |
| [38663168](https://pubmed.ncbi.nlm.nih.gov/38663168/) | 2024 | ECR de phase II (suivi long terme) | ESMO Open | Résultats à long terme de GENEVIEVE, après des différences initiales de taux de réponse complète pathologique |
| [21339064](https://pubmed.ncbi.nlm.nih.gov/21339064/) | 2011 | Phase I/II | Eur J Cancer | Cabazitaxel + capécitabine dans le cancer du sein métastatique après anthracycline et taxane : dose maximale tolérée, sécurité, activité |
| [25416788](https://pubmed.ncbi.nlm.nih.gov/25416788/) | 2015 | Revue / préclinique | Mol Cancer Ther | Mécanismes de résistance au cabazitaxel ; moindre résistance croisée que paclitaxel et docétaxel dans des modèles cellulaires |
| [33753567](https://pubmed.ncbi.nlm.nih.gov/33753567/) | 2021 | Préclinique | J Immunother Cancer | L'effet du cabazitaxel sur les macrophages améliore l'immunothérapie anti-CD47 dans le cancer du sein triple négatif |
| [30529259](https://pubmed.ncbi.nlm.nih.gov/30529259/) | 2019 | Préclinique | J Control Release | Nanoparticules chargées en cabazitaxel : rémission complète de 6 tumeurs sur 8 dans un modèle de xénogreffe de cancer du sein |
| [30521787](https://pubmed.ncbi.nlm.nih.gov/30521787/) | 2019 | Préclinique | Chem Phys Lipids | Lipo-sphères co-chargées en cabazitaxel et thymoquinone, combinaison synergique pour le cancer du sein |
| [28504249](https://pubmed.ncbi.nlm.nih.gov/28504249/) | 2017 | Préclinique | Acta Pharmacol Sin | Micelles polymères chargées en cabazitaxel contre les métastases du cancer du sein |
| [21076710](https://pubmed.ncbi.nlm.nih.gov/21076710/) | 2010 | Revue | Drugs Today | Profil du cabazitaxel : pharmacocinétique, sécurité, moindre sensibilité à la glycoprotéine P |
| [36080414](https://pubmed.ncbi.nlm.nih.gov/36080414/) | 2022 | Revue | Molecules | Agents ciblant les microtubules (taxanes, macrolides, peptides non ribosomiques) |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64883869 | JEVTANA 60 mg, solution à diluer et solvant pour solution pour perfusion | Solution à diluer et solvant pour solution pour perfusion | SANOFI WINTHROP INDUSTRIE | Active |
| 60406016 | CABAZITAXEL EVER PHARMA 10 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | EVER VALINJECT (AUTRICHE) | Active |
| 63010901 | CABAZITAXEL TILLOMED 60 mg, solution à diluer et solvant pour solution pour perfusion | Solution à diluer et solvant pour solution à diluer pour pe… | TILLOMED PHARMA (ALLEMAGNE) | Active |
| 69159439 | CABAZITAXEL ZENTIVA 20 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | ZENTIVA FRANCE | Active |
| 69357912 | CABAZITAXEL ACCORD 20 mg/mL, solution à diluer pour solution pour perfusion | Solution à diluer pour solution pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 68850261 | CABAZITAXEL VIATRIS 20 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | VIATRIS SANTE | Abrogée |
| 60004505 | CABAZITAXEL REDDY PHARMA 60 mg, solution à diluer et solvant pour solution pour perfusion | Solution à diluer et solvant pour solution pour perfusion | REDDY PHARMA | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cabazitaxel-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CABAZITAXEL EVER PHARMA 10 mg/ml, solution à diluer pour perfusion (code CIS 60406016), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> CABAZITAXEL EVER PHARMA en association à la prednisone ou la prednisolone est indiqué dans le traitement des patients adultes avec un cancer de la prostate métastatique résistant à la castration précédemment traités par un traitement à base de docétaxel (voir rubrique 5.1).

Source : [CABAZITAXEL EVER PHARMA 10 mg/ml, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60406016/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60406016 ; date d'AMM : 2020-08-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cabazitaxel-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (taxane, inhibiteur de la mitose) |
| Risque de Myélosuppression | Élevé (neutropénie fréquente selon la littérature sur la classe) |
| Classification d'Émétogénicité | Faible à moyenne (selon la classe des taxanes) |
| Éléments de Surveillance | NFS avec formule, fonction hépatique et rénale |
| Protection de Manipulation | Suivre les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Interactions médicamenteuses** : 100 interactions recensées. Parmi celles listées, trois sont de niveau majeur : déférip rone, samarium (153Sm) lexidronam et… (voir ci-dessous) ; les autres sont de niveau modéré (par exemple aprépitant, clarithromycine, clotrimazole, métronidazole, miconazole, rosuvastatine, simvastatine, ticagrélor, cobicistat, déférasirox).
  - Niveau majeur : déférip rone, samarium (153Sm) lexidronam.
- **Atteintes à surveiller** (relations de contre-indication issues des données du modèle, non du texte de la notice) : maladie rénale, maladie hépatique, maladie de la vésicule biliaire, thrombopénie, neutropénie, agranulocytose, anémie, leucopénie, hyperbilirubinémie (dont syndrome de Gilbert).

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Aucun essai clinique n'est enregistré dans les données compilées. Les publications portent surtout sur des études précliniques ou des revues, et deux publications d'une étude de phase II (GENEVIEVE) ne suffisent pas à conclure. Le profil de toxicité (myélosuppression) impose des garde-fous.

**Pour avancer, les éléments suivants sont nécessaires :**
- Analyse détaillée des résultats de GENEVIEVE (réponse complète pathologique, survie) et recherche d'essais de phase 3
- Données sur le mécanisme d'action issues de DrugBank
- Mises en garde et contre-indications officielles issues de la notice ANSM
- Plan de surveillance hématologique et des interactions (notamment inhibiteurs et inducteurs du CYP3A4)

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CABAZITAXEL EVER PHARMA 10 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [CABAZITAXEL EVER PHARMA 10 mg/ml, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60406016/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

