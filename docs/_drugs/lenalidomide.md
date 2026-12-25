---
layout: default
title: Lenalidomide
parent: Preuves élevées (L1-L2)
nav_order: 442
evidence_level: L2
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "lenalidomide"
predicted_indications: ["myeloid leukemia", "refractory cytopenia of childhood", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts"]
description: "Lenalidomide : nouvelle indication prédite, Leucémie myéloïde (myeloid leukemia) (niveau de preuve L2). En France, AMM dans la BDPM : au moins 20"
---

# Lenalidomide
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **4** 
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

## Lenalidomide: Leucémie myéloïde (myeloid leukemia)
{: .text-alpha }

## Résumé en Une Phrase

Le lénalidomide est un immunomodulateur oral, initialement utilisé pour le traitement du myélome plasmocytaire, du lymphome du manteau et des syndromes myélodysplasiques.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **leucémie myéloïde**,
avec **42 essais cliniques** et **19 publications** associés à cette direction, pour la plupart de petite taille et de phase précoce.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Leucémie myéloïde (myeloid leukemia) |
| Score de Prédiction TxGNN | 0.9949 |
| Niveau de Preuve | L2 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 18) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Lenalidomide (traduction non officielle) : « Le lénalidomide est un analogue du thalidomide doté de propriétés immunomodulatrices, antiangiogéniques et antinéoplasiques. Les activités cellulaires du lénalidomide sont médiées par sa cible, le céréblon, un composant d'un complexe enzymatique E3 ubiquitine ligase à anneau cullin. » Texte original en anglais : "Lenalidomide is an analogue of thalidomide with immunomodulatory, antiangiogenic, and antineoplastic properties. Cellular activities of lenalidomide are mediated through its target cereblon, a component of a cullin ring E3 ubiquitin ligase enzyme complex." ([DailyMed: Revlimid (lenalidomide) prescribing information, Celgene Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5fa97bf5-28a2-48f1-8955-f56012d296be), version du 2023-03-24 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques établies, le lénalidomide est un modulateur de la ligase E3 céréblon : il provoque la dégradation d'IKZF1/IKZF3 et de CK1α (cette dernière expliquant la réponse dans les SMD avec délétion 5q), et exerce des effets immunomodulateurs (activation des lymphocytes T et NK).

Le myélome et les syndromes myélodysplasiques sont des hémopathies malignes où le médicament a déjà montré son utilité. La leucémie myéloïde aiguë (LAM) partage avec les SMD une origine dans le compartiment myéloïde et un risque de transformation fréquent, ce qui rend plausible l'extension du mécanisme.

Le score élevé du modèle (0,9949) est cohérent avec cette hypothèse, mais une prédiction n'est pas une preuve clinique. Les essais disponibles sont surtout de phase 1/2, à un seul bras et de petits effectifs.

## Preuves d'Essais Cliniques

Parmi les 42 essais recensés, voici les 10 plus pertinents (essais de phase 2 ou 3, ou évalués comme directement pertinents) :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00843882](https://clinicaltrials.gov/study/NCT00843882) | Phase 3 | Actif, ne recrute plus | 247 | Lénalidomide seul ou avec époétine alfa dans les SMD de risque faible/intermédiaire-1 avec anémie symptomatique |
| [NCT04490707](https://clinicaltrials.gov/study/NCT04490707) | Phase 3 | Inconnu | 60 | Azacitidine + lénalidomide en traitement d'entretien guidé par la MRD chez des patients âgés ou fragiles avec LAM |
| [NCT01522976](https://clinicaltrials.gov/study/NCT01522976) | Phase 2/3 | Actif, ne recrute plus | 282 | Azacitidine seule, avec lénalidomide ou avec vorinostat dans les SMD de haut risque et la LMMC |
| [NCT01301820](https://clinicaltrials.gov/study/NCT01301820) | Phase 2 | Terminé | 120 | Entretien alternant lénalidomide et azacitidine après induction LIA chez des patients âgés avec LAM de mauvais pronostic |
| [NCT01358734](https://clinicaltrials.gov/study/NCT01358734) | Phase 2 | Terminé | 88 | Lénalidomide à forte dose, azacitidine puis lénalidomide, ou azacitidine seule chez des sujets ≥ 65 ans avec LAM nouvellement diagnostiquée |
| [NCT00885508](https://clinicaltrials.gov/study/NCT00885508) | Phase 2 | Inconnu | 85 | Lénalidomide avec chimiothérapie à doses croissantes dans les SMD de risque élevé et la LAM avec del(5q) |
| [NCT00831766](https://clinicaltrials.gov/study/NCT00831766) | Phase 1/2 | Terminé | 51 | Idarubicine + cytarabine suivies de lénalidomide dans les SMD (RAEB-2) ou la LAM non traitée |
| [NCT00360672](https://clinicaltrials.gov/study/NCT00360672) | Phase 2 | Terminé | 27 | Lénalidomide seul dans la LAM en rechute/réfractaire ou les SMD de haut risque avec anomalies du chromosome 5 |
| [NCT02126553](https://clinicaltrials.gov/study/NCT02126553) | Phase 2 | Terminé | 29 | Entretien par lénalidomide dans la LAM à haut risque en rémission |
| [NCT00352001](https://clinicaltrials.gov/study/NCT00352001) | Phase 1/2 | Terminé | 37 | Lénalidomide + azacitidine dans les SMD avancés |

Aucun essai de phase 3 terminé n'est disponible pour cette indication, ce qui justifie le niveau L2.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [23316859](https://pubmed.ncbi.nlm.nih.gov/23316859/) | 2013 | Revue | Expert Opin Investig Drugs | Le lénalidomide comme nouveau traitement de la LAM ; essais menés dans les SMD de haut risque et la LAM |
| [32899586](https://pubmed.ncbi.nlm.nih.gov/32899586/) | 2020 | Revue | Cancers | Place des immunomodulateurs (IMiDs) dans le traitement de la LAM |
| [39881283](https://pubmed.ncbi.nlm.nih.gov/39881283/) | 2025 | Étude préclinique | Cell Mol Biol Lett | KDM5C stabilise le céréblon et augmente la sensibilité des cellules de LAM au lénalidomide |
| [37288607](https://pubmed.ncbi.nlm.nih.gov/37288607/) | 2023 | Revue | Am J Hematol | Mise à jour 2023 sur le diagnostic, la stratification du risque et la prise en charge des SMD |
| [37874917](https://pubmed.ncbi.nlm.nih.gov/37874917/) | 2023 | Revue | Blood | Décision clinique et traitement des syndromes myélodysplasiques |
| [29795386](https://pubmed.ncbi.nlm.nih.gov/29795386/) | 2018 | Revue | Blood Cancer J | Algorithme de traitement actuel des SMD (2018) |
| [38066862](https://pubmed.ncbi.nlm.nih.gov/38066862/) | 2023 | Revue | Hematology ASH Educ Program | Traitements de nouvelle génération des SMD de risque faible |
| [17488990](https://pubmed.ncbi.nlm.nih.gov/17488990/) | 2007 | Revue | J Clin Oncol | LAM et SMD chez les patients âgés |
| [24656536](https://pubmed.ncbi.nlm.nih.gov/24656536/) | 2014 | Revue | Lancet | Revue générale des syndromes myélodysplasiques |
| [22483153](https://pubmed.ncbi.nlm.nih.gov/22483153/) | 2012 | Revue | Curr Cancer Drug Targets | Médicaments nouveaux et émergents dans la LAM |

La littérature disponible est composée essentiellement de revues narratives ; aucun essai randomisé spécifique de la LAM n'y figure.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60019813 | LENALIDOMIDE ARROW 2,5 mg, gélule | Gélule | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 66205899 | LENALIDOMIDE STRAGEN 10 mg, gélule | Gélule | STRAGEN-FRANCE | Active |
| 63841924 | REVLIMID 7,5 mg, gélule | Gélule | BRISTOL-MYERS SQUIBB PHARMA (IRLANDE) | Active |
| 64899528 | LENALIDOMIDE STRAGEN 25 mg, gélule | Gélule | STRAGEN-FRANCE | Active |
| 63412501 | LENALIDOMIDE EG 25 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67131252 | LENALIDOMIDE EG 10 mg, gélule | Gélule | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67762538 | LENALIDOMIDE MYLAN 7,5 mg, gélule | Gélule | MYLAN PHARMACEUTICALS (IRLANDE) | Active |
| 65275154 | LENALIDOMIDE ACCORD 20 mg, gélule | Gélule | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 69470867 | REVLIMID 20 mg, gélule | Gélule | BRISTOL-MYERS SQUIBB PHARMA (IRLANDE) | Active |
| 66155179 | LENALIDOMIDE ARROW 20 mg, gélule | Gélule | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 60535915 | LENALIDOMIDE MYLAN 20 mg, gélule | Gélule | MYLAN PHARMACEUTICALS (IRLANDE) | Active |
| 65228012 | LENALIDOMIDE ARROW 25 mg, gélule | Gélule | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 64354392 | LENALIDOMIDE ARROW 15 mg, gélule | Gélule | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 62893964 | LENALIDOMIDE STRAGEN 5 mg, gélule | Gélule | STRAGEN-FRANCE | Active |
| 64002373 | LENALIDOMIDE ACCORD 5 mg, gélule | Gélule | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 67764717 | LENALIDOMIDE STRAGEN 7,5 mg, gélule | Gélule | STRAGEN-FRANCE | Active |
| 69256226 | LENALIDOMIDE MYLAN 25 mg, gélule | Gélule | MYLAN PHARMACEUTICALS (IRLANDE) | Active |
| 64194888 | LENALIDOMIDE ACCORD 15 mg, gélule | Gélule | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 68999650 | LENALIDOMIDE ZENTIVA 10 mg, gélule | Gélule | ZENTIVA FRANCE | Abrogée |
| 68001614 | LENALIDOMIDE REDDY PHARMA 10 mg, gélule | Gélule | REDDY PHARMA | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

Les AMM recensées dans les données (toutes pour des spécialités à substance unique) figurent dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261124b-lenalidomide-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Sur un total de 20 AMM (toutes pour des spécialités à substance unique), les 5 premières sont listées ici. » Corrigé : le tableau des AMM de cette page est désormais généré à partir des données BDPM et liste toutes les AMM recensées ; la mention du nombre d'AMM affichées dans l'ancien tableau est retirée. Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124b-lenalidomide-1 -->

<!-- review:begin fr-lsmpc-20261225-lenalidomide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LENALIDOMIDE ARROW 2,5 mg, gélule (code CIS 60019813), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Myélome multiple
> LENALIDOMIDE ARROW est indiqué en monothérapie pour le traitement d'entretien du myélome multiple non préalablement traité chez les patients adultes ayant reçu une autogreffe de cellules souches.

Source : [LENALIDOMIDE ARROW 2,5 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60019813/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60019813 ; date d'AMM : 2021-09-29 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-lenalidomide-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Immunomodulateur / thérapie ciblée (modulateur du céréblon), non cytotoxique conventionnel |
| Risque de Myélosuppression | Élevé : la neutropénie et la thrombopénie figurent parmi les contre-indications relevées dans le graphe de connaissances |
| Classification d'Émétogénicité | Faible (selon la classe du médicament) |
| Éléments de Surveillance | NFS avec formule (neutrophiles, plaquettes), fonction rénale, signes de thromboembolie veineuse |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice (analogue de la thalidomide : tératogène, précautions de manipulation et programme de prévention de la grossesse à respecter) |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : thrombopénie, neutropénie, agranulocytose, embolie pulmonaire, insuffisance rénale, cancer, embryome.
- **Interactions médicamenteuses** : 347 interactions recensées. Parmi les principales, deux de niveau **majeur** : rosuvastatine et simvastatine. Deux de niveau modéré : eliglustat et naltrexone. Les autres (par ex. prednisone, metformine, oméprazole, morphine) sont de niveau inconnu.

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être consultées ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le mécanisme est plausible et de nombreux essais précoces existent, mais ils sont de petite taille, non randomisés pour la plupart, sans essai de phase 3 terminé. Le niveau de preuve reste L2.
- Les données de sécurité de la notice sont absentes (lacune bloquante), ce qui empêche de passer au criblage de sécurité.

<!-- review:begin fr-lic-20261201s-lenalidomide-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le médicament est commercialisé en France (20 AMM valides) et les données » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-lenalidomide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (ANSM) : mises en garde et contre-indications.
- Compléter les données sur le mécanisme d'action (DrugBank).
- Clarifier la situation réglementaire des AMM (statut à jour : voir l'Aperçu rapide) et la disponibilité actuelle du produit en France.
- Examiner les résultats détaillés des essais de phase 2/3 en LAM (en particulier NCT01358734, NCT01301820, NCT01522976) et rechercher des essais randomisés.
- Définir un plan de surveillance hématologique (neutropénie, thrombopénie) et de prévention des thromboembolies, ainsi que la gestion des interactions avec les statines.

<!-- review:begin fr-lic-20261201p-lenalidomide-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Clarifier la raison de l'annulation des AMM et la disponibilité actuelle » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-lenalidomide-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Revlimid (lenalidomide) prescribing information, Celgene Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5fa97bf5-28a2-48f1-8955-f56012d296be) |
| 2026-11-24 | Mention du nombre d'AMM affichées dans l'ancien tableau retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « commercialisé, 20 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « raison de l'annulation des AMM » → situation réglementaire | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LENALIDOMIDE ARROW 2,5 mg, gélule est citée | Section sourcée ajoutée | [LENALIDOMIDE ARROW 2,5 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60019813/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

