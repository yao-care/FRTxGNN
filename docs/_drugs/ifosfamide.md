---
layout: default
title: Ifosfamide
parent: Prédiction du modèle uniquement (L5)
nav_order: 389
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "IFOSFAMIDE"
predicted_indications: ["female breast carcinoma", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "refractory cytopenia of childhood", "severe congenital hypochromic anemia with ringed sideroblasts", "aregenerative anemia", "rhabdomyosarcoma (disease)", "myelodysplastic syndrome", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Ifosfamide : nouvelle indication prédite, Female breast carcinoma (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Ifosfamide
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

## Ifosfamide: Female breast carcinoma
{: .text-alpha }

## Résumé en Une Phrase

L'ifosfamide est un agent alkylant de la famille des oxazaphosphorines (analogue du cyclophosphamide), utilisé en chimiothérapie anticancéreuse. Le modèle TxGNN prédit qu'il pourrait être efficace pour le **rhabdomyosarcome**, avec **15 essais cliniques** et **20 publications** associés à cette indication. Il s'agit toutefois d'un usage déjà établi en pratique, et non d'un repositionnement véritablement nouveau.

*Remarque : la première prédiction du modèle (carcinome du sein chez la femme) est moins bien soutenue ; l'indication retenue ici est celle disposant du niveau de preuve le plus élevé parmi les dix prédictions compilées.*

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Female breast carcinoma |
| Score de Prédiction TxGNN | 0.9991 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ifosfamide (traduction non officielle) : « L'ifosfamide est une prodrogue qui nécessite une activation métabolique par les isoenzymes hépatiques du cytochrome P450 pour exercer son activité cytotoxique. L'activation se fait par hydroxylation au niveau de l'atome de carbone du cycle, formant l'intermédiaire instable 4-hydroxyifosfamide et son tautomère aldéhydique à cycle ouvert, qui se décompose pour donner l'acroléine, composé cytotoxique et urotoxique, et une moutarde isophosphoramide alkylante. » Texte original en anglais : "Ifosfamide is a prodrug that requires metabolic activation by hepatic cytochrome P450 isoenzymes to exert its cytotoxic activity. Activation occurs by hydroxylation at the ring carbon atom forming the unstable intermediate 4-hydroxyifosfamide and its ring-opened aldo tautomer, which decomposes to yield the cytotoxic and urotoxic compound acrolein and an alkylating isophosphoramide mustard." ([DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a), version du 2026-10-07 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques établies, l'ifosfamide est un promédicament activé par les enzymes hépatiques du cytochrome P450 en moutarde d'isophosphoramide, qui forme des liaisons croisées dans l'ADN et induit l'apoptose des cellules tumorales en prolifération.

Le rhabdomyosarcome est un sarcome des tissus mous, chimiosensible, et l'ifosfamide est un composant de longue date des schémas de traitement des sarcomes (IE, VAI, ICE). La littérature pédiatrique et adulte soutient son utilisation, en particulier dans les formes à haut risque et en rechute.

**Point d'attention :** l'ifosfamide a déjà un usage établi dans cette maladie. Les essais de phase 3 portent surtout sur les sarcomes des tissus mous en général, de sorte que les preuves spécifiques au rhabdomyosarcome sont en partie indirectes.

---

## Preuves d'Essais Cliniques

Sélection des essais les plus pertinents pour le rhabdomyosarcome et les sarcomes des tissus mous :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00025363](https://clinicaltrials.gov/study/NCT00025363) | Phase 2 | Terminé | 150 | Étude randomisée de deux schémas d'irinotécan avec vincristine dans le rhabdomyosarcome en rechute ou progression |
| [NCT00788125](https://clinicaltrials.gov/study/NCT00788125) | Phase 1/2 | Arrêté | 7 | Dasatinib avec ifosfamide, carboplatine et étoposide chez l'enfant ; faisabilité uniquement |
| [NCT00003052](https://clinicaltrials.gov/study/NCT00003052) | Phase 3 | Terminé | 340 | Chimiothérapie néoadjuvante étoposide + ifosfamide + doxorubicine avec ou sans hyperthermie régionale dans les sarcomes des tissus mous à haut risque |
| [NCT00003212](https://clinicaltrials.gov/study/NCT00003212) | Phase 3 | Terminé | 780 | Deux schémas d'ifosfamide contre doxorubicine standard dans le sarcome des tissus mous avancé ou métastatique |
| [NCT00061984](https://clinicaltrials.gov/study/NCT00061984) | Phase 3 | Terminé | 455 | Doxorubicine seule contre doxorubicine + ifosfamide en première ligne dans le sarcome avancé |
| [NCT00002641](https://clinicaltrials.gov/study/NCT00002641) | Phase 3 | Terminé | 350 | Chimiothérapie adjuvante à haute dose (doxorubicine, ifosfamide, lénograstim) dans le sarcome des tissus mous de haut grade |
| [NCT00346164](https://clinicaltrials.gov/study/NCT00346164) | Phase 3 | Terminé | 588 | Stratégie thérapeutique selon le risque dans les sarcomes non rhabdomyosarcomes, patients de moins de 30 ans |
| [NCT00025441](https://clinicaltrials.gov/study/NCT00025441) | Phase 2 | Terminé | Non précisé | Étude MMT 98 : chimiothérapie combinée dans le rhabdomyosarcome métastatique de l'enfant |
| [NCT00030784](https://clinicaltrials.gov/study/NCT00030784) | Phase 1 | Terminé | 28 | Doxorubicine liposomale pégylée avec ifosfamide dans les sarcomes des tissus mous avancés ; données de tolérance |
| [NCT06277154](https://clinicaltrials.gov/study/NCT06277154) | Phase 2 | En recrutement | 148 | MASCT-I avec doxorubicine et ifosfamide en première ligne dans le sarcome avancé |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [11846301](https://pubmed.ncbi.nlm.nih.gov/11846301/) | 2001 | Étude clinique | J Pediatr Hematol Oncol | Ifosfamide + étoposide supérieurs à vincristine + melphalan dans le rhabdomyosarcome métastatique pédiatrique (Intergroup Rhabdomyosarcoma Study) |
| [9849484](https://pubmed.ncbi.nlm.nih.gov/9849484/) | 1998 | Étude clinique | Eur J Cancer | Cycles alternés VAC / étoposide-ifosfamide dans le rhabdomyosarcome à risque intermédiaire |
| [19770626](https://pubmed.ncbi.nlm.nih.gov/19770626/) | 2010 | Revue | Am J Clin Oncol | Doxorubicine, ifosfamide et vincristine dans le rhabdomyosarcome de l'adulte |
| [9529020](https://pubmed.ncbi.nlm.nih.gov/9529020/) | 1998 | Phase 2 | Cancer | Doxorubicine, dacarbazine, ifosfamide et mesna chez l'adulte atteint d'ostéosarcome, de sarcome d'Ewing et de rhabdomyosarcome |
| [40056850](https://pubmed.ncbi.nlm.nih.gov/40056850/) | 2025 | Essai randomisé | ESMO Open | Réponses radiologiques sous anthracycline + ifosfamide en néoadjuvant (ISG-STS 1001) dans le sarcome des tissus mous à haut risque |
| [31786124](https://pubmed.ncbi.nlm.nih.gov/31786124/) | 2020 | Cohorte prospective | Lancet Oncol | Stratégie fondée sur le risque dans les sarcomes non rhabdomyosarcomes (ARST0332) |
| [30992168](https://pubmed.ncbi.nlm.nih.gov/30992168/) | 2019 | Revue | Clin Oncol | Radiothérapie du rhabdomyosarcome de l'enfant ; induction à base d'ifosfamide, vincristine et actinomycine D |
| [40591908](https://pubmed.ncbi.nlm.nih.gov/40591908/) | 2025 | Cohorte | J Pediatr Hematol Oncol | Résultats thérapeutiques dans le rhabdomyosarcome de la tête et du cou chez l'enfant |
| [23050743](https://pubmed.ncbi.nlm.nih.gov/23050743/) | 2012 | Revue | Paediatr Drugs | Actualités sur la prise en charge du rhabdomyosarcome de l'enfant |
| [11745234](https://pubmed.ncbi.nlm.nih.gov/11745234/) | 2001 | Cohorte | Cancer | Toxicité de l'ifosfamide concomitant à la radiothérapie chez 43 patients atteints de sarcome |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61848140 | HOLOXAN 1000 mg, poudre pour solution injectable | Poudre pour solution injectable | BAXTER | Active |
| 69622218 | HOLOXAN 2000 mg, poudre pour usage parentéral | Poudre pour usage parentéral | BAXTER | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-ifosfamide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de HOLOXAN 1000 mg, poudre pour solution injectable (code CIS 61848140), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Sarcomes des tissus mous et sarcomes ostéogéniques chez l'enfant et l'adulte
> · Lymphomes non hodgkiniens
> · Cancer de l'ovaire en rechute
> · Cancers bronchiques à petites cellules et non à petites cellules

Source : [HOLOXAN 1000 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61848140/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61848140 ; date d'AMM : 1997-12-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ifosfamide-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (agent alkylant, oxazaphosphorine) |
| Risque de Myélosuppression | Élevé (leucopénie, thrombopénie et anémie figurent parmi les contre-indications du graphe de connaissances) |
| Classification d'Émétogénicité | Moyenne à élevée selon la dose (classification générale de la classe, non issue des données compilées) |
| Éléments de Surveillance | NFS, fonction rénale (tubulopathie, syndrome de Fanconi), fonction hépatique, électrolytes (notamment potassium), analyse d'urine |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques ; uroprotection par mesna |

---

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie, et non texte de notice) : maladie rénale, maladie hépatique, maladie de la vésicule biliaire, thrombopénie, leucopénie, anémie (dont macrocytaire), carence en potassium, hyperbilirubinémie (dont héréditaire et syndrome de Gilbert), acidose tubulaire rénale, syndrome de Fanconi, pyouretère.
- **Interactions médicamenteuses** : 100 interactions recensées, de niveau principalement modéré. Exemples : amphotéricine B (y compris complexe lipidique), bupropion, aprépitant, morphine, métoclopramide, scopolamine, dronabinol, nabilone, kanamycine, néomycine, ainsi que plusieurs antidiabétiques (chlorpropamide, glimépiride, glipizide, glibenclamide, répaglinide, natéglinide, tolazamide, acétohexamide). Lévofloxacine : interaction mineure.
- **Risques propres à la littérature compilée** : cancers secondaires, dont syndromes myélodysplasiques et leucémies thérapie-induites, et toxicités rénale et neurologique.

---

## Autres Prédictions Examinées

| Maladie prédite | Score TxGNN | Niveau de preuve | Recommandation | Commentaire |
|------|------|------|------|------|
| Carcinome mammaire féminin | 0,9991 | L5 | Question de recherche | Petits essais de phase 1/2, souvent combinés ; intérêt possible dans le cancer métaplasique et les tumeurs phyllodes |
| Rhabdomyosarcome botryoïde embryonnaire du vagin | 0,9957 | L5 | Question de recherche | Extrapolation à partir du rhabdomyosarcome ; un seul rapport de cas |
| Syndrome myélodysplasique (et formes apparentées) | 0,9966 à 0,9971 | L4-L5 | Hold | Signal de toxicité (cancer secondaire), non un effet thérapeutique |
| Délétion partielle du bras long du chromosome 5 | 0,9970 | L5 | Hold | Anomalie cytogénétique, non une entité thérapeutique |

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais randomisés de phase 3 (sarcomes des tissus mous) et des études pédiatriques de l'Intergroup Rhabdomyosarcoma Study soutiennent l'activité de l'ifosfamide dans le rhabdomyosarcome. L'usage étant déjà établi, il ne s'agit pas d'un repositionnement nouveau, et les preuves spécifiques sont en partie indirectes.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice (ANSM), qui constituent une lacune bloquante
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Clarifier la situation réglementaire en France et les voies d'administration disponibles
- Confirmer les preuves spécifiques au rhabdomyosarcome (essais ou séries dédiés)
- Mettre en place un plan de surveillance : uroprotection par mesna, toxicités rénale, neurologique et hématologique, et risque de cancer secondaire (SMD/LAM)

<!-- review:begin fr-lic-20261106-ifosfamide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire en France (AMM annulées, produits de substitution éventuels) et les voies d'administration disponibles » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ifosfamide-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées, produits de substitution éventuels) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de HOLOXAN 1000 mg, poudre pour solution injectable est citée | Section sourcée ajoutée | [HOLOXAN 1000 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61848140/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

