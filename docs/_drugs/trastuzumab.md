---
layout: default
title: Trastuzumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 779
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "TRASTUZUMAB"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab : nouvelle indication prédite, Malignant cutaneous granular cell skin tumor (niveau de preuve L5). En France, AMM dans la BDPM : 16 (valides : 16)"
---

# Trastuzumab
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## Résumé en Une Phrase

Trastuzumab est un anticorps monoclonal dirigé contre le récepteur HER2, initialement utilisé pour le traitement du carcinome mammaire HER2-positif.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **cancer du sein à récepteur de la progestérone positif**, avec **14 essais cliniques** et **20 publications** soutenant actuellement cette direction.
Il s'agit toutefois surtout d'un sous-groupe défini par le statut hormonal au sein de l'indication d'origine : le bénéfice n'est attendu qu'en cas de tumeur HER2-positive.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Malignant cutaneous granular cell skin tumor |
| Score de Prédiction TxGNN | 0.9948 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 16 sur 16) |
| Nombre d'AMM | 16 (valides : 16) |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Trastuzumab (traduction non officielle) : « Le proto-oncogène HER2 (ou c-erbB2) code une protéine réceptrice transmembranaire de 185 kDa, structurellement apparentée au récepteur du facteur de croissance épidermique. Il a été démontré que les produits à base de trastuzumab, aussi bien dans des tests in vitro que chez l'animal, inhibent la prolifération des cellules tumorales humaines qui surexpriment HER2. » Texte original en anglais : "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), version du 2026-06-26 ; consulté le 2026-11-19). D'après les connaissances établies, le trastuzumab se lie au récepteur HER2 (ERBB2) à la surface des cellules tumorales, bloque sa signalisation et favorise la destruction des cellules par cytotoxicité cellulaire dépendante des anticorps (ADCC).

Une partie des cancers du sein à récepteur de la progestérone positif (type luminal B/HER2-positif) co-exprime HER2. L'indication prédite est donc en grande partie un sous-groupe de l'indication d'origine, défini par le statut hormonal, et non une indication mécanistiquement distincte. Une interaction connue (« dialogue croisé ») existe entre la voie hormonale et la voie HER2, ce qui justifie l'association d'un traitement endocrinien et d'un blocage de HER2.

Le bénéfice dépend du statut HER2 et non du statut du récepteur de la progestérone. Les tumeurs PR-positives/HER2-négatives ne devraient pas bénéficier du trastuzumab.

---

## Preuves d'Essais Cliniques

Sélection des essais les plus pertinents (14 essais recensés pour cette indication).

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Terminé | 3270 | Chimiothérapie adjuvante avec ou sans trastuzumab dans le cancer du sein invasif à ganglions positifs ou à haut risque ; essai randomisé de grande taille |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Terminé | 92 | Chimiothérapie néoadjuvante (paclitaxel + cyclophosphamide) avec ou sans trastuzumab |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Terminé | 50 | Chimiothérapie néoadjuvante dans le cancer du sein HER2-positif résécable, avec ou sans récepteurs hormonaux |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Terminé | 33 | Létrozole + trastuzumab dans le cancer du sein métastatique ERBB2-positif et RE et/ou RP positif |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Terminé | 36 | Cabozantinib seul ou avec trastuzumab dans les métastases cérébrales du cancer du sein ; données exploratoires |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Terminé | 37 | Évérolimus + létrozole + trastuzumab dans les cancers HER2-positifs à récepteurs hormonaux positifs |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | En recrutement | 30 | Nératinib + traitement endocrinien + trastuzumab en préopératoire dans les cancers RE-positifs/HER2-positifs |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Inconnu | 34 | Palbociclib, trastuzumab, pyrotinib et fulvestrant dans les métastases cérébrales RE/RP-positives, HER2-positives ; association confondante |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Terminé | 517 | Biosimilaire du pertuzumab + trastuzumab + docétaxel dans le cancer du sein HER2-positif RE/RP-négatif |
| [NCT00053339](https://clinicaltrials.gov/study/NCT00053339) | Phase 3 | Retiré | 0 | Trastuzumab avec ou sans tamoxifène dans le cancer du sein de stade IV RE/RP et HER2-positif ; aucun patient inclus, donc aucune preuve |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | ECR (phase 2) | Lancet Oncol | NeoSphere : analyse à 5 ans de la survie sans progression et de la sécurité du pertuzumab + trastuzumab néoadjuvants |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | ECR (phase 2) | Ann Oncol | WSG-ADAPT HER2+/HR- : désescalade avec double blocage trastuzumab/pertuzumab ± paclitaxel |
| [26874901](https://pubmed.ncbi.nlm.nih.gov/26874901/) | 2016 | ECR (phase 3) | Lancet Oncol | ExteNET : nératinib après traitement adjuvant à base de trastuzumab |
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | ECR (phase 2) | Lancet Oncol | monarcHER : abémaciclib + trastuzumab ± fulvestrant dans le cancer HR-positif/HER2-positif avancé |
| [29117498](https://pubmed.ncbi.nlm.nih.gov/29117498/) | 2017 | Méta-analyse | N Engl J Med | Risques de récidive à 20 ans après l'arrêt du traitement endocrinien à 5 ans |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Méta-analyse | Lancet | Effets de la chimiothérapie et de l'hormonothérapie sur la récidive et la survie à 15 ans |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | Étude moléculaire | Theranostics | Profils moléculaires et réponse au trastuzumab des cancers triple-positifs (RE+, RP+, HER2+) |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Revue | Nat Rev Clin Oncol | Cancer HER2-positif et à récepteurs hormonaux positifs : cibler la bonne voie |
| [33726508](https://pubmed.ncbi.nlm.nih.gov/33726508/) | 2021 | Revue | Future Oncol | Tendances actuelles du traitement du cancer HR+/HER2+ |
| [40339592](https://pubmed.ncbi.nlm.nih.gov/40339592/) | 2025 | Phase 2a | Lancet Oncol | Zanidatamab + palbociclib + fulvestrant dans le cancer HR-positif/HER2-positif métastatique prétraité |

---

## Informations de Marché en France

Le texte des indications approuvées n'est pas renseigné dans les données.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68153262 | HERZUMA 420 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | CELLTRION HEALTHCARE HUNGARY (HONGRIE) | Active |
| 60990496 | OGIVRI 150 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | BIOSIMILAR COLLABORATIONS IRELAND (IRLANDE) | Active |
| 61276045 | HERCEPTIN 150 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ROCHE REGISTRATION (ALLEMAGNE) | Active |
| 62425937 | HERZUMA 150 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | CELLTRION HEALTHCARE HUNGARY (HONGRIE) | Active |
| 64346029 | ONTRUZANT 420 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SAMSUNG BIOEPIS NL (PAYS-BAS) | Active |
| 65643371 | OGIVRI 420 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | BIOSIMILAR COLLABORATIONS IRELAND (IRLANDE) | Active |
| 65913265 | TRAZIMERA 420 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 61529324 | KANJINTI 150 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | AMGEN EUROPE | Active |
| 64461946 | TRAZIMERA 150 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 60924642 | ZERCEPAC 150 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 61193788 | KANJINTI 420 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | AMGEN EUROPE | Active |
| 62712079 | HERCEPTIN 600 mg, solution injectable en flacon | Solution injectable | ROCHE REGISTRATION (ALLEMAGNE) | Active |
| 62787822 | ONTRUZANT 150 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SAMSUNG BIOEPIS NL (PAYS-BAS) | Active |
| 69892199 | ZERCEPAC 420 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 67178992 | PHESGO 1200 mg/600 mg, solution injectable | Solution injectable | ROCHE REGISTRATION (ALLEMAGNE) | Active |
| 63806777 | PHESGO 600 mg/600 mg, solution injectable | Solution injectable | ROCHE REGISTRATION (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-trastuzumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZERCEPAC 150 mg, poudre pour solution à diluer pour perfusion (code CIS 60924642), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Cancer du sein métastatique
> Zercepac est indiqué dans le traitement de patients adultes atteints d’un cancer du sein métastatique HER2 positif :
> - en monothérapie, chez les patients déjà pré-traités par au moins deux protocoles de chimiothérapie pour leur maladie métastatique. Les chimiothérapies précédentes doivent au moins inclure une anthracycline et un taxane, à moins que ces traitements ne conviennent pas aux patients. Les patients répondeurs à l'hormonothérapie doivent également être en échec à l'hormonothérapie, à moins que ces traitements ne leur conviennent pas.
> - en association avec le paclitaxel, chez les patients non pré-traités par chimiothérapie pour leur maladie métastatique et chez lesquels le traitement par anthracyclines ne peut pas être envisagé.
> - en association avec le docétaxel, chez les patients non pré-traités par chimiothérapie pour leur maladie métastatique.
> - en association à un inhibiteur de l’aromatase, chez les patientes ménopausées ayant des récepteurs hormonaux positifs, non traitées précédemment par trastuzumab.

Source : [ZERCEPAC 150 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zercepac-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60924642 ; date d'AMM : 2020-07-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-trastuzumab-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (anticorps monoclonal anti-HER2) |
| Risque de Myélosuppression | Faible en monothérapie ; risque accru en association avec une chimiothérapie |
| Classification d'Émétogénicité | Faible |
| Éléments de Surveillance | Fonction cardiaque (FEVG) ; NFS en cas d'association avec une chimiothérapie |
| Protection de Manipulation | Les précautions applicables aux produits antinéoplasiques sont à vérifier dans la notice |

Une publication jointe aux données (PMID 17687157) évoque la cardiotoxicité liée au trastuzumab et la remise en question de sa réversibilité.

---

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 94 interactions sont recensées. Parmi les principales de niveau majeur : défériprone, samarium (153Sm) lexidronam, adalimumab, baricitinib. Parmi les interactions de niveau modéré : paclitaxel, warfarine, alemtuzumab, azathioprine, anakinra, zidovudine, chloramphénicol.

Veuillez consulter la notice pour les mises en garde et les contre-indications, qui ne sont pas disponibles dans les données compilées.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Des preuves randomisées solides (dont un essai de phase 3 de 3270 patients et plusieurs ECR publiés) soutiennent le trastuzumab dans le cancer du sein HER2-positif, y compris les tumeurs à récepteurs hormonaux positifs. Il s'agit cependant d'un sous-groupe de l'indication d'origine plutôt que d'un véritable repositionnement.
- Le bénéfice est limité aux tumeurs HER2-positives. Les données de sécurité de la notice sont absentes.

<!-- review:begin fr-lic-20261106-trastuzumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les autorisations françaises recensées sont toutes annulées, et les données de sécurité de la notice sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-trastuzumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Confirmation obligatoire du statut HER2 avant tout traitement (garde-fou principal)
- Récupération et analyse de la notice (mises en garde et contre-indications), qui bloque l'évaluation de sécurité
- Données détaillées sur le mécanisme d'action
- Clarification du statut réglementaire en France
- Plan de surveillance cardiaque (FEVG) avant et pendant le traitement

<!-- review:begin fr-lic-20261106-trastuzumab-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées, produits éventuellement autorisés par procédure centralisée européenne) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-trastuzumab-2 -->

---

### Note sur les autres indications prédites

- **Sous-type de type normal du carcinome mammaire** (L4, Hold) : pas de justification mécanistique claire, tumeur généralement HER2-négative.
- **Tumeur cutanée granulaire maligne, ectomésenchymome, tumeur liée à l'HHV-8, tumeur neuroendocrine de l'oreille moyenne** (L5, Hold) : prédictions du modèle uniquement, sans preuve clinique ni bibliographique.
- **Carcinome urothélial sarcomatoïde du bassinet rénal et carcinome urothélial de l'urètre prostatique** (L5, question de recherche) : hypothèse plausible en cas de surexpression de HER2, mais aucune donnée à l'appui.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es autorisations françaises recensées sont toutes annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées, produits éventuellement autorisés par procédure centralisée européenne) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZERCEPAC 150 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [ZERCEPAC 150 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zercepac-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

