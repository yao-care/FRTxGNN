---
layout: default
title: Paclitaxel
parent: Prédiction du modèle uniquement (L5)
nav_order: 570
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "PACLITAXEL"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Paclitaxel : nouvelle indication prédite, Parameningeal embryonal rhabdomyosarcoma (niveau de preuve L5). En France, AMM dans la BDPM : 12 (valides : 11)"
---

# Paclitaxel
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **2** 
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

## Paclitaxel: Parameningeal embryonal rhabdomyosarcoma
{: .text-alpha }

## Résumé en Une Phrase

Le paclitaxel est un agent cytotoxique de la famille des taxanes, initialement utilisé pour le traitement du cancer de l'ovaire.
Il s'agit en pratique d'un usage déjà établi plutôt que d'un repositionnement au sens strict.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Parameningeal embryonal rhabdomyosarcoma |
| Score de Prédiction TxGNN | 0.9973 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 11 sur 12) |
| Nombre d'AMM | 12 (valides : 11) |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Paclitaxel (traduction non officielle) : « Les particules de paclitaxel liées à des protéines pour suspension injectable (liées à l'albumine) sont un inhibiteur des microtubules qui favorise l'assemblage des microtubules à partir des dimères de tubuline et stabilise les microtubules en empêchant leur dépolymérisation. Cette stabilité entraîne l'inhibition de la réorganisation dynamique normale du réseau de microtubules, qui est essentielle aux fonctions cellulaires vitales en interphase et en mitose. » Texte original en anglais : "Paclitaxel protein-bound particles for injectable suspension (albumin-bound) is a microtubule inhibitor that promotes the assembly of microtubules from tubulin dimers and stabilizes microtubules by preventing depolymerization. This stability results in the inhibition of the normal dynamic reorganization of the microtubule network that is essential for vital interphase and mitotic cellular functions." ([DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c), version du 2025-09-17 ; consulté le 2026-11-19). Sur la base des informations connues, le paclitaxel fait partie de la classe des taxanes. Il stabilise les microtubules et empêche le désassemblage du fuseau mitotique, ce qui provoque un arrêt du cycle cellulaire en phase G2/M puis l'apoptose des cellules à division rapide.

Ce mécanisme antimitotique ne dépend ni du type d'organe ni du statut des récepteurs hormonaux. Le cancer de l'ovaire, indication d'origine, et le cancer du sein sont tous deux des tumeurs solides sensibles à ce type de cytotoxique, ce qui rend la prédiction du modèle cohérente.

Les données indiquent que le paclitaxel est déjà un taxane de référence dans le cancer du sein. La prédiction correspond donc à un usage établi, et non à une découverte nouvelle.

---

## Preuves d'Essais Cliniques

Parmi les 41 essais recensés, les plus pertinents sont listés ci-dessous (notés pertinents par l'analyse de pertinence ou à portée directe).

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00667251](https://clinicaltrials.gov/study/NCT00667251) | Phase 3 | Terminé | 652 | Chimiothérapie à base de taxane avec lapatinib ou trastuzumab en première ligne dans le cancer du sein métastatique HER2+ |
| [NCT00006459](https://clinicaltrials.gov/study/NCT00006459) | Phase 3 | Terminé | Non rapporté | Gemcitabine + paclitaxel versus paclitaxel dans le cancer du sein localement récidivant ou métastatique |
| [NCT00553358](https://clinicaltrials.gov/study/NCT00553358) | Phase 3 | Terminé | 455 | Neo-ALTTO : lapatinib et/ou trastuzumab + paclitaxel en néoadjuvant (HER2+) |
| [NCT01822314](https://clinicaltrials.gov/study/NCT01822314) | Phase 3 | Terminé | 632 | ETNA : nab-paclitaxel versus paclitaxel en néoadjuvant (HER2-négatif, haut risque) |
| [NCT00513292](https://clinicaltrials.gov/study/NCT00513292) | Phase 3 | Terminé | 280 | Comparaison de séquences FEC-75 / paclitaxel + trastuzumab en néoadjuvant (HER2+) |
| [NCT00431080](https://clinicaltrials.gov/study/NCT00431080) | Phase 3 | Terminé | 478 | Docétaxel versus paclitaxel après FE75C dense en adjuvant (ganglions positifs) |
| [NCT00075270](https://clinicaltrials.gov/study/NCT00075270) | Phase 3 | Terminé | 580 | Lapatinib + paclitaxel versus paclitaxel seul en première ligne métastatique |
| [NCT00272987](https://clinicaltrials.gov/study/NCT00272987) | Phase 3 | Arrêté | 63 | Paclitaxel + trastuzumab + lapatinib versus placebo (HER2+ métastatique) |
| [NCT00003539](https://clinicaltrials.gov/study/NCT00003539) | Phase 2 | Terminé | 50 | Paclitaxel hebdomadaire 1 heure + trastuzumab dans le cancer du sein métastatique |
| [NCT00006120](https://clinicaltrials.gov/study/NCT00006120) | Phase 2 | Inconnu | Non rapporté | Comparaison randomisée de schémas docétaxel ou paclitaxel dans le cancer du sein métastatique |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [11147586](https://pubmed.ncbi.nlm.nih.gov/11147586/) | 2000 | Essai clinique de phase II | Cancer | Efficacité et toxicité de l'association doxorubicine + paclitaxel dans le cancer du sein métastatique |
| [11745249](https://pubmed.ncbi.nlm.nih.gov/11745249/) | 2001 | Étude clinique | Cancer | Rôle du paclitaxel dans la prise en charge multimodale du cancer du sein inflammatoire |
| [10791395](https://pubmed.ncbi.nlm.nih.gov/10791395/) | 2000 | Revue | Lancet | Les taxanes (paclitaxel, docétaxel) sont des composants reconnus du traitement des cancers du sein, du poumon et de l'ovaire avancés ; approbation aux États-Unis en adjuvant (ganglions positifs) |
| [9282422](https://pubmed.ncbi.nlm.nih.gov/9282422/) | 1997 | Revue | Drug Ther Bull | Paclitaxel et docétaxel dans les cancers du sein et de l'ovaire |
| [7904376](https://pubmed.ncbi.nlm.nih.gov/7904376/) | 1993 | Revue | Semin Oncol Nurs | Historique de développement du paclitaxel |
| [39317691](https://pubmed.ncbi.nlm.nih.gov/39317691/) | 2024 | Étude computationnelle | Chem Biol Drug Des | Potentiel des associations de paclitaxel dans le carcinome mammaire et biomarqueurs in vivo |
| [24823476](https://pubmed.ncbi.nlm.nih.gov/24823476/) | 2014 | Étude génomique | Nat Commun | Variations de TEKT4 associées à la résistance du cancer du sein au paclitaxel |
| [20665703](https://pubmed.ncbi.nlm.nih.gov/20665703/) | 2011 | Préclinique (in vitro) | J Cell Physiol | ZD6474 renforce les effets antiprolifératifs et apoptotiques du paclitaxel sur cellules de carcinome mammaire |

---

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné dans les données.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61516960 | APEXELSIN 5 mg/mL, poudre pour dispersion pour perfusion | Poudre pour dispersion pour perfusion | WHITEOAK PHARMACEUTICAL (PAYS-BAS) | Active |
| 68739019 | ABRAXANE 5 mg/mL, poudre pour dispersion injectable pour perfusion | Poudre pour dispersion injectable pour perfusion | BRISTOL-MYERS SQUIBB PHARMA (IRLANDE) | Active |
| 64711759 | PACLITAXEL TEVA 6 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | TEVA SANTE | Active |
| 69161632 | PACLITAXELSANDOZ 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | SANDOZ | Active |
| 61386545 | PACLITAXEL HOSPIRA 6 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | PFIZER HOLDING FRANCE | Active |
| 67298721 | PAZENIR 5 mg/mL, poudre pour dispersion pour perfusion | Poudre pour dispersion pour perfusion | RATIOPHARM (ALLEMAGNE) | Active |
| 63283056 | NAVERUCLIF 5 mg/mL, poudre pour dispersion pour perfusion | Poudre pour dispersion pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 62334786 | PACLITAXEL ARROW 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 66906124 | BUGVI 5 mg/mL, poudre pour dispersion pour perfusion | Poudre pour dispersion pour perfusion | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 65394660 | PACLITAXEL AHCL 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 61174122 | PACLITAXEL KABI 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | FRESENIUS KABI FRANCE | Active |
| 67297982 | PACLITAXEL VIATRIS 6 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | VIATRIS SANTE | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-paclitaxel-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PACLITAXEL KABI 6 mg/ml, solution à diluer pour perfusion (code CIS 61174122), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Cancer de l’ovaire :
> En traitement de première intention du cancer de l’ovaire, le paclitaxel est indiqué chez les patientes présentant une maladie avancée ou résiduelle (> 1 cm) après laparotomie initiale, en association avec le cisplatine.

Source : [PACLITAXEL KABI 6 mg/ml, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61174122/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61174122 ; date d'AMM : 2009-04-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-paclitaxel-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (classe des taxanes, poison du fuseau mitotique) |
| Risque de Myélosuppression | Élevé (neutropénie fréquente ; les données de contre-indications du graphe de connaissances mentionnent neutropénie, thrombopénie et anémie) |
| Classification d'Émétogénicité | Faible à moyenne |
| Éléments de Surveillance | NFS avec formule, fonction hépatique et rénale, surveillance de la neuropathie périphérique et des réactions d'hypersensibilité |
| Protection de Manipulation | Doit suivre la réglementation de manipulation des médicaments cytotoxiques |

---

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (non issues de la notice) : neutropénie, agranulocytose, thrombopénie, anémie, maladie hépatique, maladie rénale, neuropathie périphérique, infarctus du myocarde, arrêt cardiaque soudain, asthme, diabète, hypotension, hyperbilirubinémie (dont syndrome de Gilbert), psoriasis, troubles anxieux.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Modérées : aprépitant, cimétidine, clarithromycine, clotrimazole, dexaméthasone, éliglustat, métronidazole, miconazole, rolapitant, rosuvastatine, simvastatine, tinidazole, troglitazone.
  - Mineures : acide ascorbique, lévofloxacine.
  - Niveau inconnu : glimépiride, doxycycline, morphine, metformine, oméprazole.
- **Signalements de la littérature** : cas d'uvéite, de pneumopathie interstitielle, de lésions cornéennes, d'érythème thénarien avec onycholyse et de neuropathie induite par les taxanes.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

---

## Autres Indications Prédites (Pour Information)

| Indication prédite | Score TxGNN | Niveau de preuve | Recommandation |
|------|------|------|------|
| Rhabdomyosarcome embryonnaire paraméningé | 0,9973 | L5 | Hold |
| Rhabdomyosarcome embryonnaire botryoïde du vagin | 0,9973 | L5 | Hold |

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais de phase 3 terminés (par exemple NCT00667251, NCT00006459, NCT00553358, NCT01822314) et de nombreuses études de phase 2 soutiennent le paclitaxel dans le cancer du sein, ce qui correspond à un niveau de preuve L1. Toutefois, il s'agit d'un usage déjà établi.

<!-- review:begin fr-lic-20261106-paclitaxel-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Toutefois, il s'agit d'un usage déjà établi, et les 12 AMM françaises sont toutes annulées, ce qui impose des garde-fous réglementaires. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-paclitaxel-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Vérifier la situation réglementaire actuelle en France et récupérer les indications approuvées.
- Obtenir les mises en garde et contre-indications de la notice (ANSM), actuellement manquantes et bloquantes pour le criblage de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Définir un plan de surveillance hématologique, neurologique et d'hypersensibilité, ainsi qu'un examen des interactions médicamenteuses.
- Pour les indications à faible niveau de preuve (carcinome du mamelon, carcinome bilatéral, rhabdomyosarcomes), ne pas avancer sans données cliniques supplémentaires.

<!-- review:begin fr-lic-20261106-paclitaxel-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier la situation réglementaire actuelle en France (raisons de l'annulation des AMM, éventuelles autorisations par d'autres procédures) et récupérer les indications approuvées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-paclitaxel-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et les 12 AMM françaises sont toutes annulées, ce qui impose des garde-fous réglementaires » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (raisons de l'annulation des AMM, éventuelles autorisations par d'autres procédures) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PACLITAXEL KABI 6 mg/ml, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [PACLITAXEL KABI 6 mg/ml, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61174122/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

