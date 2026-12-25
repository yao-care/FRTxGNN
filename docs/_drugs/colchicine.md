---
layout: default
title: Colchicine
parent: Prédiction du modèle uniquement (L5)
nav_order: 196
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "COLCHICINE"
predicted_indications: ["Plasmodium falciparum malaria", "dermatofibrosarcoma protuberans"]
description: "Colchicine : nouvelle indication prédite, Plasmodium falciparum malaria (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Colchicine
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

## Colchicine: Plasmodium falciparum malaria
{: .text-alpha }

## Résumé en Une Phrase

La colchicine est un médicament anti-inflammatoire utilisé à l'origine dans le traitement de la goutte et de la fièvre méditerranéenne familiale.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **paludisme à *Plasmodium falciparum***, mais **aucun essai clinique** ne soutient cette direction et seules **2 publications** indirectes (études précliniques) ont été identifiées.
Il s'agit donc d'une prédiction purement computationnelle, à ce stade.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Plasmodium falciparum malaria |
| Score de Prédiction TxGNN | 0.9960 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Colchicine (traduction non officielle) : « L'efficacité de la colchicine dans le traitement de la goutte serait due à sa capacité à bloquer les réponses inflammatoires médiées par les neutrophiles, induites par les cristaux d'urate monosodique dans le liquide synovial. La colchicine perturbe la polymérisation de la β-tubuline en microtubules, empêchant ainsi l'activation, la dégranulation et la migration des neutrophiles vers les sites d'inflammation. » Texte original en anglais : "Colchicine’s effectiveness as a treatment for gout has been postulated to be due to its ability to block neutrophil-mediated inflammatory responses induced by monosodium urate crystals in synovial fluid. Colchicine disrupts the polymerization of β-tubulin into microtubules, thereby preventing the activation, degranulation, and migration of neutrophils to sites of inflammation." ([DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2), version du 2026-10-16 ; consulté le 2026-11-19). D'après les connaissances générales, la colchicine se lie à la tubuline et perturbe la polymérisation des microtubules. Son efficacité dans la goutte et la fièvre méditerranéenne familiale repose sur cet effet : réduction de la chimiotaxie des neutrophiles et de l'activation de l'inflammasome, avec diminution de l'inflammation dépendante de l'IL-1β.

*Plasmodium falciparum* dépend des microtubules pour la formation du fuseau mitotique et la division cellulaire. Un médicament ciblant la tubuline est donc biologiquement plausible. Toutefois, le lien avec l'indication originale (maladies inflammatoires) est indirect : il s'agit d'une hypothèse de mécanisme, et non d'une similarité entre maladies.

Cette plausibilité reste fragile. Les deux publications identifiées ne portent pas sur l'efficacité antipaludique de la colchicine : l'une concerne la curcumine et les microtubules du parasite, l'autre l'expression du gène pfmdr1 et la sensibilité à la chloroquine. De plus, l'indice thérapeutique étroit de la colchicine et sa toxicité pour l'hôte (digestive, myélosuppression) aux concentrations antiparasitaires sont des obstacles majeurs. Le score élevé de TxGNN est une prédiction informatique uniquement.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [23505424](https://pubmed.ncbi.nlm.nih.gov/23505424/) | 2013 | In vitro / préclinique | PloS one | La curcumine (et non la colchicine) perturbe les microtubules de *P. falciparum* ; appui indirect à l'idée d'une cible tubuline |
| [7511206](https://pubmed.ncbi.nlm.nih.gov/7511206/) | 1994 | In vitro / préclinique | Molecular and cellular biology | L'expression de pfmdr1 dans des cellules de mammifère augmente la sensibilité à la chloroquine ; sans lien direct avec la colchicine |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68066715 | COLCHICINE OPOCALCIUM 1 mg, comprimé sécable | Comprimé sécable | LABORATOIRES MAYOLY SPINDLER | Active |
| 61331730 | COLCHIMAX, comprimé pelliculé sécable | Comprimé pelliculé sécable | LABORATOIRES MAYOLY SPINDLER | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-colchicine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de COLCHICINE OPOCALCIUM 1 mg, comprimé sécable (code CIS 68066715), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Accès aigu de goutte,
> · Prophylaxie des accès aigus de goutte chez le goutteux chronique notamment lors de l'instauration du traitement hypo-uricémiant,
> · Autres accès aigus microcristallins : chondrocalcinose et rhumatisme à hydroxyapatite,

Source : [COLCHICINE OPOCALCIUM 1 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68066715/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68066715 ; date d'AMM : 1995-02-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-colchicine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : insuffisance hépatique, insuffisance rénale, maladies hématologiques (thrombocytopénie, leucopénie, agranulocytose, neutropénie sous toutes ses formes, anémie aplasique), ulcère gastro-duodénal, maladies diarrhéiques, myopathie et maladies musculaires, rhabdomyolyse, paralysie périodique familiale, néphropathie aiguë urique.
- **Interactions médicamenteuses** (100 interactions recensées ; principales ci-dessous) :
  - *Majeures* : aprépitant, clarithromycine, éliglustat, rolapitant, rosuvastatine, simvastatine, cobicistat, déférifrone.
  - *Modérées* : métronidazole, cimétidine, éluxadoline, miconazole, tinidazole, déférasirox, ticagrélor, chloroquine, benznidazole, disulfirame, fostamatinib, chlorure de strontium Sr-89.

Il est à noter que la chloroquine, antipaludique de référence, présente une interaction modérée avec la colchicine, ce qui est pertinent pour toute association envisagée dans le paludisme.

Pour les mises en garde officielles, veuillez consulter la notice, car les données de la notice ne sont pas disponibles dans les informations compilées.

---

## Autres Prédictions Examinées

- **Dermatofibrosarcome protubérant** (score 0,9937 ; niveau L5 ; Hold) : aucune donnée clinique ni bibliographique. L'hypothèse antimitotique est spéculative, la maladie étant pilotée par la fusion COL1A1-PDGFB et traitée par chirurgie et imatinib. La toxicité de la colchicine limite son usage comme antinéoplasique.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour le paludisme repose uniquement sur le modèle (L5), sans essai clinique et avec deux études précliniques indirectes. L'indice thérapeutique étroit de la colchicine et l'absence d'AMM en vigueur en France renforcent la prudence.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (via DrugBank)
- Mises en garde et contre-indications officielles issues de la notice ANSM (données bloquantes pour le criblage de sécurité)
- Études in vitro et précliniques directes de la colchicine sur *P. falciparum*, avec marge de sécurité entre concentrations antiparasitaires et toxicité chez l'hôte
- Évaluation des interactions avec les antipaludiques, notamment la chloroquine
- Clarification du statut réglementaire et de la voie d'administration requise

<!-- review:begin fr-lic-20261106-colchicine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire (AMM annulées) et de la voie d'administration requise » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-colchicine-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de COLCHICINE OPOCALCIUM 1 mg, comprimé sécable est citée | Section sourcée ajoutée | [COLCHICINE OPOCALCIUM 1 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68066715/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

