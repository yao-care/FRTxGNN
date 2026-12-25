---
layout: default
title: Dactinomycin
parent: Prédiction du modèle uniquement (L5)
nav_order: 209
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "dactinomycin"
predicted_indications: ["relapsing-remitting multiple sclerosis", "liver sarcoma", "upper aerodigestive tract neoplasm", "head and neck cancer"]
description: "Dactinomycin : nouvelle indication prédite, Sclérose en plaques récurrente-rémittente (relapsing-remitting multiple sclerosis) (niveau de preuve L5). Indication d'origine : Non renseignée dans les do…"
---

# Dactinomycin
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

## Dactinomycin: Sclérose en plaques récurrente-rémittente (relapsing-remitting multiple sclerosis)
{: .text-alpha }

## Résumé en Une Phrase

La dactinomycine (actinomycine D) est un antibiotique cytotoxique utilisé à l'origine dans le traitement de tumeurs comme le sarcome d'Ewing, le rhabdomyosarcome, la tumeur de Wilms et les tumeurs germinales testiculaires.
Le modèle TxGNN place en tête de ses prédictions la **sclérose en plaques récurrente-rémittente** (score très élevé), mais **aucun essai clinique ni aucune publication** ne soutient cette direction : il s'agit d'une prédiction purement théorique.
Les autres prédictions, majoritairement des sous-types de rhabdomyosarcome, relèvent surtout d'extensions de l'indication d'origine et non d'un véritable repositionnement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Sclérose en plaques récurrente-rémittente (relapsing-remitting multiple sclerosis) |
| Score de Prédiction TxGNN | 0.9958 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Dactinomycin (traduction non officielle) : « La dactinomycine est une actinomycine cytotoxique qui se lie à l'ADN et inhibe la synthèse de l'ARN. L'activité cytotoxique de la dactinomycine a été démontrée dans des modèles animaux de différents cancers humains. » Texte original en anglais : "Dactinomycin is a cytotoxic actinomycin that binds DNA and inhibits RNA synthesis. The cytotoxic activity of dactinomycin has been demonstrated in animal models of different human cancers." ([DailyMed: dactinomycin prescribing information, Eugia US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5da55538-2602-4704-a9da-603c9f7ff7dc), version du 2024-06-18 ; consulté le 2026-11-19). Sur la base des informations générales, la dactinomycine est un agent intercalant de l'ADN qui inhibe la transcription, avec un potentiel cytotoxique et immunosuppresseur. Son efficacité est établie dans plusieurs tumeurs pédiatriques et germinales.

Un lien théorique avec une maladie à médiation immunitaire comme la sclérose en plaques est concevable, car un effet immunosuppresseur pourrait en principe réduire l'activité inflammatoire. Toutefois, ce lien reste hypothétique : aucune donnée de l'étude ne le confirme.

Le profil de toxicité (myélosuppression, hépatotoxicité, lésions en cas d'extravasation) rend ce candidat peu plausible pour une maladie neuro-inflammatoire chronique, pour laquelle des traitements de fond plus sûrs sont déjà approuvés. Le score élevé du modèle doit donc être interprété avec une grande prudence.

Les prédictions suivantes (rangs 2 à 9) concernent surtout des variantes du rhabdomyosarcome (vaginal botryoïde, voies biliaires extrahépatiques, paraméningé, prostatique), pour lesquelles la plausibilité biologique est élevée car le rhabdomyosarcome fait déjà partie des indications d'origine. Les rangs 7 à 9 (sarcome du foie, tumeur des voies aérodigestives supérieures, cancer de la tête et du cou) reposent sur une littérature indirecte, centrée sur des sarcomes pédiatriques et non sur les carcinomes épithéliaux.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement pour la sclérose en plaques récurrente-rémittente.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la sclérose en plaques récurrente-rémittente.

À titre d'information, les publications recueillies pour d'autres indications prédites (non pour la sclérose en plaques) comprennent notamment :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [11408506](https://pubmed.ncbi.nlm.nih.gov/11408506/) | 2001 | Rapport d'essai de groupe coopératif | J Clin Oncol | Étude IRS-IV : résultats des schémas par risque dans le rhabdomyosarcome non métastatique (rang 8 et 9) |
| [19770373](https://pubmed.ncbi.nlm.nih.gov/19770373/) | 2009 | Étude clinique | J Clin Oncol | Comparaison VAC vs VAC/VTC dans le rhabdomyosarcome à risque intermédiaire (rang 5, rhabdomyosarcome embryonnaire paraméningé) |
| [37814737](https://pubmed.ncbi.nlm.nih.gov/37814737/) | 2023 | Cas / revue | Cureus | Sarcome embryonnaire indifférencié du foie pédiatrique traité par chimiothérapie incluant la dactinomycine (rang 7) |
| [15143082](https://pubmed.ncbi.nlm.nih.gov/15143082/) | 2004 | Étude rétrospective | J Clin Oncol | L'âge est un facteur de risque d'hépatopathie sous VAC (signal de sécurité) |
| [21671362](https://pubmed.ncbi.nlm.nih.gov/21671362/) | 2011 | Étude rétrospective | Pediatr Blood Cancer | Toxicité de la dactinomycine et de la vincristine chez l'enfant |
| [12586800](https://pubmed.ncbi.nlm.nih.gov/12586800/) | 2003 | Rapport de groupe coopératif | J Clin Oncol | Rhabdomyosarcome localisé de la tête et du cou, études IRS-III et IV |
| [34900598](https://pubmed.ncbi.nlm.nih.gov/34900598/) | 2022 | Cas clinique et revue | Urol Case Rep | Rhabdomyosarcome embryonnaire de la prostate chez l'adulte traité par dactinomycine, vincristine et cyclophosphamide (rang 6) |

Ces publications soutiennent l'usage de la dactinomycine dans les sarcomes pédiatriques, mais pas dans la sclérose en plaques.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66507634 | COSMEGEN 0,5 mg, poudre pour solution injectable | Poudre pour solution injectable | RECORDATI RARE DISEASES | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-dactinomycin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de COSMEGEN 0,5 mg, poudre pour solution injectable (code CIS 66507634), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Néphroblastome ou tumeur de Wilms.
> · Rhabdomyosarcome.
> · Carcinome des testicules.
> · Sarcome d’Ewing.

Source : [COSMEGEN 0,5 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66507634/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66507634 ; date d'AMM : 2003-05-30 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dactinomycin-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (antibiotique antitumoral, agent intercalant de l'ADN) |
| Risque de Myélosuppression | Élevé : le graphe de connaissances signale des contre-indications liées à la neutropénie, la thrombocytopénie, l'agranulocytose, la leucopénie et l'anémie aplasique |
| Classification d'Émétogénicité | Élevée (classification générale de la classe ; non issue des données compilées) |
| Éléments de Surveillance | NFS avec formule, fonction hépatique (hépatopathie documentée sous VAC) et fonction rénale |
| Protection de Manipulation | Nécessite les précautions de manipulation des médicaments cytotoxiques ; risque de lésions tissulaires en cas d'extravasation |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie du foie, maladie de la vésicule biliaire, thrombocytopénie, neutropénie, agranulocytose, anémie (dont macrocytaire et aplasique), leucopénie, varicelle et zona, thrombose de la veine hépatique, syndrome de Budd-Chiari.
- **Interactions médicamenteuses** : 164 interactions recensées. Parmi les principales :
  - Majeures : déférasirox non, mais **défériprone** et **samarium (153Sm) lexidronam**.
  - Modérées : palifermine, chlorure de strontium Sr-89, fostamatinib, mercaptopurine, roflumilast, chloramphénicol.
  - Mineure : lévofloxacine.
- **Signal hépatique** : la littérature rapporte une hépatopathie liée à l'association vincristine, dactinomycine et cyclophosphamide, avec l'âge comme facteur de risque.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la sclérose en plaques récurrente-rémittente repose uniquement sur le modèle (niveau L5), sans essai ni publication, et le profil de toxicité de la dactinomycine est défavorable pour une maladie chronique où des alternatives plus sûres existent.
- Les informations de sécurité issues de la notice font défaut, ce qui bloque l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-dactinomycin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée et les informations de sécurité issues de la notice font défaut, ce qui bloque l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dactinomycin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde et contre-indications) auprès de l'ANSM
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Rechercher des données précliniques sur un effet immunomodulateur dans la sclérose en plaques
- Pour les sous-types de rhabdomyosarcome (rangs 2 à 6), les traiter comme des extensions de l'indication existante et documenter les données spécifiques à chaque site, avec les garde-fous de surveillance hématologique et hépatique

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: dactinomycin prescribing information, Eugia US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5da55538-2602-4704-a9da-603c9f7ff7dc) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de COSMEGEN 0,5 mg, poudre pour solution injectable est citée | Section sourcée ajoutée | [COSMEGEN 0,5 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66507634/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

