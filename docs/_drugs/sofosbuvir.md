---
layout: default
title: Sofosbuvir
parent: Preuves modérées (L3-L4)
nav_order: 708
evidence_level: L3
indication_count: 8
last_modified_at: 2026-12-25
description: "Sofosbuvir : nouvelle indication prédite, Infection par le virus de l'hépatite B (niveau de preuve L3). Indication d'origine : Infection chronique par le virus de l'hépatite C"
monitor_inn: "SOFOSBUVIR"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "chronic hepatitis B virus infection", "Kyasanur forest disease", "HIV infectious disease"]
---

# Sofosbuvir
{: .fs-9 }

Niveau de preuve: **L3** | Indications prédites: **8** 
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

## Sofosbuvir : De l'hépatite C chronique à l'infection par le virus de l'hépatite B
{: .text-alpha }

## Résumé en Une Phrase

Le sofosbuvir est un antiviral à action directe, initialement utilisé pour le traitement de l'infection chronique par le virus de l'hépatite C.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**infection par le virus de l'hépatite B**, mais les preuves restent indirectes : **10 essais cliniques** et **20 publications** sont associés à cette prédiction, presque tous portant sur la co-infection VHC/VHB, et un seul essai de phase 2 (21 patients) évalue directement le VHB.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Infection chronique par le virus de l'hépatite C |
| Nouvelle Indication Prédite | Infection par le virus de l'hépatite B |
| Score de Prédiction TxGNN | 0,9977 |
| Niveau de Preuve | L3 |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 7) |
| Nombre d'AMM | 7 (valides : 7) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Sofosbuvir (traduction non officielle) : « Le sofosbuvir est un agent antiviral à action directe contre le virus de l'hépatite C. […] Le sofosbuvir est un inhibiteur de l'ARN polymérase ARN-dépendante NS5B du VHC, qui est essentielle à la réplication virale. Le sofosbuvir est une prodrogue nucléotidique qui subit un métabolisme intracellulaire pour former l'analogue triphosphate d'uridine pharmacologiquement actif (GS-461203), qui peut être incorporé dans l'ARN du VHC par la polymérase NS5B et agit comme terminateur de chaîne. » Texte original en anglais : "Sofosbuvir is a direct-acting antiviral agent against the hepatitis C virus. […] Sofosbuvir is an inhibitor of the HCV NS5B RNA-dependent RNA polymerase, which is essential for viral replication. Sofosbuvir is a nucleotide prodrug that undergoes intracellular metabolism to form the pharmacologically active uridine analog triphosphate (GS-461203), which can be incorporated into HCV RNA by the NS5B polymerase and acts as a chain terminator." ([DailyMed: Sovaldi (sofosbuvir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80beab2c-396e-4a37-a4dc-40fdb62859cf), version du 2024-12-26 ; consulté le 2026-11-19). D'après les connaissances établies, le sofosbuvir est un analogue nucléotidique qui inhibe l'ARN polymérase ARN-dépendante NS5B du virus de l'hépatite C. Son efficacité dans l'hépatite C est démontrée.

Pour l'hépatite B, la plausibilité mécanistique est **faible**. Le VHB se réplique par une transcriptase inverse à partir d'une matrice d'ADN, et non par une ARN polymérase ARN-dépendante. Un effet antiviral direct est donc peu vraisemblable. Le score élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées (par exemple la co-infection VHC/VHB), et non une preuve biologique.

Une observation rétrospective a toutefois montré une réduction modeste de l'HBsAg chez des patients co-infectés traités par lédipasvir/sofosbuvir. Cela a conduit à un essai pilote chez des patients mono-infectés par le VHB, dont les résultats restent à confirmer.

---

## Preuves d'Essais Cliniques

Les essais ci-dessous sont les plus pertinents pour le VHB parmi ceux compilés (10 essais au total pour cette indication).

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT03312023](https://clinicaltrials.gov/study/NCT03312023) | Phase 2 | Terminé | 21 | Lédipasvir/sofosbuvir 12 semaines chez des sujets infectés par le VHB ; étude ouverte à un seul bras, la plus directe pour le VHB |
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Terminé | 23 | Antiviraux directs dans la co-infection VHC/VHB ; réactivation du VHB pendant le traitement anti-VHC |
| [NCT04997564](https://clinicaltrials.gov/study/NCT04997564) | Phase 4 | Inconnu | 120 | SOF/VEL avec TAF prophylactique dans la co-infection VHC/VHB ; prévention de la réactivation du VHB |
| [NCT03186313](https://clinicaltrials.gov/study/NCT03186313) | Phase 3 | Terminé | 72 | Sofosbuvir/daclatasvir (± ribavirine) dans l'hépatite C de génotype 4 ; critère principal portant sur le VHC |
| [NCT03261349](https://clinicaltrials.gov/study/NCT03261349) | Phase 2 | Inconnu | 21 | Lédipasvir/sofosbuvir dans les lymphomes B indolents associés au VHC ; pertinence VHB limitée |
| [NCT02483156](https://clinicaltrials.gov/study/NCT02483156) | Phase 2/3 | Terminé | 80 | Sofosbuvir + ribavirine dans l'hépatite C de génotype 4 ; critère portant sur le VHC |

Les autres essais compilés (programmes de dépistage et de traitement du VHC, populations d'usagers de drogues, prisons) ne concernent pas l'efficacité contre le VHB.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [36045503](https://pubmed.ncbi.nlm.nih.gov/36045503/) | 2023 | Essai ouvert de phase 2 | J Med Virol | Lédipasvir/sofosbuvir chez des patients mono-infectés par le VHB ; critère principal : baisse de l'HBsAg à la semaine 12 |
| [42558970](https://pubmed.ncbi.nlm.nih.gov/42558970/) | 2026 | Étude clinique multicentrique | J Clin Transl Hepatol | Sécurité et efficacité de SOF/VEL avec prétraitement par TAF dans la co-infection VHB/VHC |
| [35268497](https://pubmed.ncbi.nlm.nih.gov/35268497/) | 2022 | Cohorte | J Clin Med | Cinétique de l'ADN du VHB et de l'HBsAg chez des patients co-infectés sous antiviraux directs |
| [33523503](https://pubmed.ncbi.nlm.nih.gov/33523503/) | 2021 | Étude observationnelle prospective | J Viral Hepat | Réactivation du VHB chez des patients cancéreux traités par antiviraux directs pour le VHC |
| [31542053](https://pubmed.ncbi.nlm.nih.gov/31542053/) | 2019 | Rapport de cas | J Med Case Rep | Réactivation du VHB avec mutant d'échappement de l'HBsAg sous sofosbuvir/velpatasvir |
| [27621502](https://pubmed.ncbi.nlm.nih.gov/27621502/) | 2015 | Rapport d'effets indésirables | Hosp Pharm | Réactivation de l'hépatite B sous siméprévir et sofosbuvir |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Revue | Minerva Gastroenterol Dietol | Antiviraux des hépatites B et C et effets sur la fonction rénale |
| [34092970](https://pubmed.ncbi.nlm.nih.gov/34092970/) | 2021 | Revue | World J Gastroenterol | Prise en charge des hépatites virales pédiatriques, dont les antiviraux directs pour le VHC |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61206641 | SOVALDI 400 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |
| 60348342 | EPCLUSA 200 mg/50 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |
| 60704272 | EPCLUSA 150 mg/37,5 mg, granulés enrobés en sachet | Granulés enrobé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |
| 68425495 | EPCLUSA 200 mg/50 mg, granulés enrobés en sachet | Granulés enrobé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |
| 64426906 | HARVONI 90 mg/400 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |
| 63434686 | EPCLUSA 400 mg/100 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |
| 61932485 | VOSEVI 400 mg/100 mg/100 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM recensées figurent dans le tableau ci-dessus. Elles comprennent notamment EPCLUSA 400 mg/100 mg (63434686) et VOSEVI 400 mg/100 mg/100 mg (61932485).

<!-- review:begin fr-lic-20261106-sofosbuvir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Au total, 7 AMM sont enregistrées, toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sofosbuvir-1 -->

<!-- review:begin fr-lic-20261124b-sofosbuvir-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les deux autres sont EPCLUSA 400 mg/100 mg (63434686) et VOSEVI 400 mg/100 mg/100 mg (61932485). » Corrigé : le tableau des AMM de cette page est désormais généré à partir des données BDPM et liste toutes les AMM recensées ; la mention du nombre d'AMM affichées dans l'ancien tableau est retirée. Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124b-sofosbuvir-1 -->

---

<!-- review:begin fr-lsmpc-20261225-sofosbuvir-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SOVALDI 400 mg, comprimé pelliculé (code CIS 61206641), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Sovaldi est indiqué, en association avec d’autres médicaments, pour le traitement de l’hépatite C chronique (HCC) chez les adultes et les patients pédiatriques âgés de 3 ans et plus (voir rubriques 4.2, 4.4 et 5.1).
> Pour l’activité en fonction du génotype du virus de l’hépatite C (VHC), voir rubriques 4.4 et 5.1.

Source : [SOVALDI 400 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/sovaldi-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61206641 ; date d'AMM : 2014-01-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sofosbuvir-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** (8 interactions identifiées) :
  - **Majeures** : apalutamide, enzalutamide, lorlatinib
  - **Modérées** : fostamatinib, warfarine, dicoumarol, encorafenib
  - **Mineure** : ciclosporine
- **Réactivation du VHB** : la littérature compilée rapporte des cas de réactivation de l'hépatite B pendant un traitement antiviral direct du VHC chez des patients co-infectés. C'est un point de vigilance majeur pour toute utilisation chez des patients porteurs du VHB.

Veuillez consulter la notice pour les mises en garde et contre-indications détaillées.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le mécanisme d'action du sofosbuvir (ARN polymérase) est peu compatible avec la réplication du VHB (ADN/transcriptase inverse). Les données cliniques portent presque entièrement sur la co-infection VHC/VHB, où le sofosbuvir traite le VHC, et la réactivation du VHB est un risque de sécurité connu. Le seul essai direct est petit (n = 21) et à un seul bras.

<!-- review:begin fr-lic-20261201s-sofosbuvir-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 7 AMM françaises sont valides (7 sur 7). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-sofosbuvir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action et sur la plausibilité d'un effet anti-VHB
- Résultats confirmatoires contrôlés chez des patients mono-infectés par le VHB, avec un critère d'efficacité clair (HBsAg, ADN du VHB)
- Mises en garde et contre-indications issues de la notice de l'ANSM, actuellement manquantes
- Clarification de la situation réglementaire en France

<!-- review:begin fr-lic-20261106-sofosbuvir-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification de la situation réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sofosbuvir-2 -->

**Note sur les autres indications prédites :** parmi les autres pistes, l'**hépatite E** présente les preuves les plus directes (essai pilote de phase 2 NCT03282474, 10 patients, avec baisse initiale de la charge virale mais sans réponse virologique soutenue, et émergence de variants associés à la résistance). Elle mériterait une évaluation distincte. Les autres pistes (hépatite A, fièvre hémorragique d'Omsk, maladie de la forêt de Kyasanur, VIH) reposent sur des données précliniques, une simple prédiction ou des études de co-infection, et sont à mettre en attente.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Sovaldi (sofosbuvir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80beab2c-396e-4a37-a4dc-40fdb62859cf) |
| 2026-11-24 | Mention du nombre d'AMM affichées dans l'ancien tableau retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | puce « 7 AMM valides » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SOVALDI 400 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [SOVALDI 400 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/sovaldi-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

