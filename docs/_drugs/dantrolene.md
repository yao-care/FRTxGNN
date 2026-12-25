---
layout: default
title: Dantrolene
parent: Prédiction du modèle uniquement (L5)
nav_order: 213
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "dantrolene"
predicted_indications: ["moderate multiminicore disease with hand involvement", "King-Denborough syndrome", "congenital multicore myopathy with external ophthalmoplegia", "central core myopathy", "hypokalemic periodic paralysis", "thyrotoxic periodic paralysis", "myopathy, centronuclear"]
description: "Dantrolene : nouvelle indication prédite, Moderate multiminicore disease with hand involvement (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Dantrolene
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Dantrolene: Moderate multiminicore disease with hand involvement
{: .text-alpha }

## Résumé en Une Phrase

Le dantrolène est un myorelaxant injectable (et oral sous forme de gélules), initialement utilisé pour le traitement de l'hyperthermie maligne de l'anesthésie et de l'hyperthermie maligne d'effort.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **susceptibilité à l'hyperthermie maligne**, mais cette prédiction recoupe en grande partie l'indication d'origine : il ne s'agit pas d'un véritable repositionnement.
Aucun essai clinique n'est enregistré ; **18 publications** (revues, recommandations de bonne pratique et études mécanistiques) soutiennent cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Moderate multiminicore disease with hand involvement |
| Score de Prédiction TxGNN | 0.9990 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Dantrolene (traduction non officielle) : « Dans une préparation nerf-muscle isolée, il a été démontré que le dantrolène produit un relâchement en agissant sur la réponse contractile du muscle à un site situé au-delà de la jonction neuromusculaire. Dans le muscle squelettique, le dantrolène dissocie le couplage excitation-contraction, probablement en interférant avec la libération de Ca ++ par le réticulum sarcoplasmique. » Texte original en anglais : "In isolated nerve-muscle preparation, dantrolene has been shown to produce relaxation by affecting the contractile response of the muscle at a site beyond the myoneural junction. In skeletal muscle, dantrolene dissociates the excitation-contraction coupling, probably by interfering with the release of Ca ++ from the sarcoplasmic reticulum." ([DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698), version du 2024-10-30 ; consulté le 2026-11-19). D'après les publications disponibles, le dantrolène agit sur le récepteur de la ryanodine de type 1 (RYR1), le canal qui libère le calcium du réticulum sarcoplasmique dans le muscle squelettique, et réduit cette libération. Une étude de 2017 (PMID 28373535) indique en outre que son action nécessite la présence de magnésium (Mg2+).

L'hyperthermie maligne est un trouble pharmacogénétique du muscle squelettique, dû principalement à des variants de RYR1 (plus rarement de CACNA1S) qui provoquent une libération incontrôlée de calcium en présence d'anesthésiques volatils ou de succinylcholine. Le lien mécanistique est donc direct. Il faut toutefois souligner que la « nouvelle » indication prédite correspond à l'indication d'origine : la prédiction est cohérente, mais elle n'apporte pas de nouvelle piste thérapeutique.

D'autres maladies prédites partagent la voie RYR1/calcium, notamment le syndrome de King-Denborough, la myopathie à cores centraux et certaines myopathies centronucléaires. Pour ces entités, les données concernent surtout le risque d'hyperthermie maligne et non le traitement de la myopathie elle-même.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Sélection des publications les plus pertinentes pour l'indication prédite (recommandations de bonne pratique en priorité, puis revues) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [33399225](https://pubmed.ncbi.nlm.nih.gov/33399225/) | 2021 | Recommandations | Anaesthesia | Recommandations 2020 de l'Association of Anaesthetists sur la prise en charge de l'hyperthermie maligne |
| [33131754](https://pubmed.ncbi.nlm.nih.gov/33131754/) | 2021 | Recommandations | Br J Anaesth | Consensus du groupe européen sur la prise en charge périopératoire des patients suspects ou susceptibles ; absence de données d'essais interventionnels |
| [26238698](https://pubmed.ncbi.nlm.nih.gov/26238698/) | 2015 | Revue | Orphanet J Rare Dis | Revue : incidence de 1/10 000 à 1/250 000 anesthésies ; trouble pharmacogénétique du muscle squelettique |
| [39171998](https://pubmed.ncbi.nlm.nih.gov/39171998/) | 2024 | Revue | Crit Care Med | Revue narrative d'experts sur l'épidémiologie et la prise en charge des patients en soins critiques |
| [32008650](https://pubmed.ncbi.nlm.nih.gov/32008650/) | 2020 | Revue | Anesthesiol Clin | Mise à jour : maladie rare et potentiellement létale touchant les canaux de libération du calcium ; mortalité en baisse |
| [28373535](https://pubmed.ncbi.nlm.nih.gov/28373535/) | 2017 | Étude mécanistique | PNAS | Le dantrolène nécessite Mg2+ pour arrêter l'hyperthermie maligne |
| [9538480](https://pubmed.ncbi.nlm.nih.gov/9538480/) | 1998 | Revue | Postgrad Med J | Le dantrolène sodique est le traitement de référence ; précautions chez les patients susceptibles |
| [23198031](https://pubmed.ncbi.nlm.nih.gov/23198031/) | 2012 | Revue | Korean J Anesthesiol | Transmission autosomique dominante à expression variable et pénétrance incomplète |
| [25989378](https://pubmed.ncbi.nlm.nih.gov/25989378/) | 2015 | Revue | Acta Anaesthesiol Scand | Mise à jour scandinave : lien avec les mutations du gène RYR1 |
| [17456235](https://pubmed.ncbi.nlm.nih.gov/17456235/) | 2007 | Revue | Orphanet J Rare Dis | Revue sur l'hyperthermie maligne et la prévalence des anomalies génétiques |

## Informations de Marché en France

Le texte d'indication approuvée n'est pas disponible.

<!-- review:begin fr-lic-20261106-dantrolene-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les trois AMM suivantes sont toutes annulées ; le texte d'indication approuvée n'est pas disponible. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dantrolene-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65074386 | DANTRIUM INTRAVEINEUX, lyophilisat pour préparation injectable | Lyophilisat pour préparation injectable | NORGINE (PAYS-BAS) | Active |
| 60385682 | DANTRIUM 100 mg, gélule | Gélule | NORGINE | Active |
| 67807645 | DANTRIUM 25 mg, gélule | Gélule | NORGINE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-dantrolene-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DANTRIUM 100 mg, gélule (code CIS 60385682), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> DANTRIUM est indiqué dans le traitement des formes chroniques et sévères de spasticité des muscles squelettiques résultant de troubles tels que les accidents vasculaires cérébraux, les lésions de la moelle épinière, la paralysie cérébrale et la sclérose en plaques chez l’adulte et chez l’enfant de plus de 5 ans pesant 25 kg ou plus.

Source : [DANTRIUM 100 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60385682/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60385682 ; date d'AMM : 1978-06-29 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dantrolene-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie, et non texte de notice) : maladie du foie, maladie de la vésicule biliaire, myopathie, maladie musculaire, maladie du muscle squelettique, paralysie périodique familiale, maladie pulmonaire.
- **Interactions médicamenteuses** : 72 interactions recensées. Parmi celles listées :
  - Majeures : morphine (y compris liposomale).
  - Modérées : dronabinol, métoclopramide, nabilone, naltrexone, opium, sibutramine, éthanol, prométhazine.
  - Niveau inconnu : notamment pantoprazole, métformine, oméprazole, lansoprazole, simvastatine, ranitidine, famotidine, glipizide, clarithromycine, clopidogrel.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Le lien mécanistique est direct et le dantrolène est le traitement de référence de l'hyperthermie maligne, soutenu par des recommandations et des revues. Le niveau L3 sous-estime probablement la certitude clinique, un essai randomisé étant impraticable. Cependant, la prédiction recoupe l'indication d'origine et les données de sécurité officielles manquent.

<!-- review:begin fr-lic-20261106-dantrolene-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Cependant, la prédiction recoupe l'indication d'origine, aucune AMM n'est en vigueur en France et les données de sécurité officielles manquent. » Supprimé : l'affirmation contredisait les données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dantrolene-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le dépistage de sécurité).
- Compléter les données sur le mécanisme d'action depuis DrugBank.
- Évaluer les contre-indications liées au foie et aux muscles, en particulier pour un usage prolongé par voie orale.

**Autres indications prédites (à titre indicatif) :**
- Syndrome de King-Denborough, myopathie à cores centraux et myopathie centronucléaire (niveau L4, question de recherche) : soutien indirect, centré sur le risque d'hyperthermie maligne et non sur le traitement de la myopathie.
- Maladie multi-minicore avec atteinte des mains, myopathie multicore avec ophtalmoplégie externe, paralysies périodiques hypokaliémique et thyrotoxique (niveaux L4-L5, Hold) : prédictions purement computationnelles ou à données très limitées, sans bénéfice démontré.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es trois AMM suivantes sont toutes annulées ; l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « aucune AMM n'est en vigueur en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DANTRIUM 100 mg, gélule est citée | Section sourcée ajoutée | [DANTRIUM 100 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60385682/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

