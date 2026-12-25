---
layout: default
title: Pentostatin
parent: Prédiction du modèle uniquement (L5)
nav_order: 589
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "pentostatin"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "parameningeal embryonal rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "embryonal extrahepatic bile duct rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "liver sarcoma"]
description: "Pentostatin : nouvelle indication prédite, Rhabdomyosarcome embryonnaire de type botryoïde du vagin (botryoid-type embryonal rhabdomyosarcoma of the vagina) (niveau de preuve L5). Indication d'origin…"
---

# Pentostatin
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

## Pentostatin: Rhabdomyosarcome embryonnaire de type botryoïde du vagin (botryoid-type embryonal rhabdomyosarcoma of the vagina)
{: .text-alpha }

## Résumé en Une Phrase

La pentostatine est un inhibiteur de l'adénosine désaminase (ADA), initialement utilisé pour traiter la leucémie à tricholeucocytes et sa forme variante.
Le modèle TxGNN la prédit comme potentiellement efficace pour le **rhabdomyosarcome embryonnaire de type botryoïde du vagin**, ainsi que pour six autres tumeurs apparentées (rhabdomyosarcomes et sarcome du foie).
Actuellement, **aucun essai clinique** et **aucune publication** ne soutiennent cette prédiction : elle repose uniquement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Rhabdomyosarcome embryonnaire de type botryoïde du vagin (botryoid-type embryonal rhabdomyosarcoma of the vagina) |
| Score de Prédiction TxGNN | 0.9954 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Pentostatin (traduction non officielle) : « La pentostatine est un puissant inhibiteur de l'état de transition de l'enzyme adénosine désaminase (ADA). L'activité la plus élevée de l'ADA est observée dans les cellules du système lymphoïde, les lymphocytes T présentant une activité plus élevée que les lymphocytes B, et les hémopathies malignes à lymphocytes T présentant une activité de l'ADA plus élevée que les hémopathies malignes à lymphocytes B. » Texte original en anglais : "Pentostatin is a potent transition state inhibitor of the enzyme adenosine deaminase (ADA). The greatest activity of ADA is found in cells of the lymphoid system with T-cells having higher activity than B-cells, and T-cell malignancies having higher ADA activity than B-cell malignancies." ([DailyMed: Nipent (pentostatin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=674e0e6d-46ed-4868-9196-04019d667716), version du 2026-10-19 ; consulté le 2026-11-19). D'après les connaissances générales, la pentostatine inhibe l'adénosine désaminase, ce qui entraîne une déplétion lymphocytaire. Son efficacité est établie dans la leucémie à tricholeucocytes, une hémopathie lymphoïde.

Aucune donnée ne relie l'inhibition de l'ADA à la biologie du rhabdomyosarcome, un sarcome solide, principalement pédiatrique. Le score élevé (0.9954) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées (d'autres sous-types de rhabdomyosarcome), et non une preuve biologique. La similarité avec l'indication originale n'a pas été évaluée.

Les autres prédictions du modèle vont dans le même sens (score ≈ 0,9942–0,995, sans aucune preuve) :
- rhabdomyosarcome embryonnaire paraméningé (0.9952) ;
- rhabdomyosarcome, terme général (0.9951) ;
- rhabdomyosarcome embryonnaire des voies biliaires extrahépatiques (0.9951) et rhabdomyosarcome des voies biliaires extrahépatiques (0.9951) ;
- rhabdomyosarcome embryonnaire de la prostate (0.9951) ;
- sarcome du foie (0.9942).

Ces entrées se recoupent largement et n'apportent pas de preuve indépendante.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67322542 | NIPENT 10 mg, poudre pour solution pour injection, poudre pour solution pour perfusion | Poudre pour solution pour injection ou pour perfusion | PFIZER HOLDING FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-pentostatin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NIPENT 10 mg, poudre pour solution pour injection, poudre pour solution pour perfusion (code CIS 67322542), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> La pentostatine est indiquée en monothérapie dans le traitement de la leucémie à tricholeucocytes de l’adulte.

Source : [NIPENT 10 mg, poudre pour solution pour injection, poudre pour solution pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67322542/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 67322542 ; date d'AMM : 1993-03-25 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pentostatin-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (analogue des purines / antimétabolite) |
| Risque de Myélosuppression | Élevé probable : le graphe de connaissances signale des contre-indications liées à la neutropénie, la thrombocytopénie, l'anémie, la leucopénie et l'agranulocytose |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | NFS avec formule, fonction rénale et hépatique |
| Protection de Manipulation | Appliquer les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie rénale, maladie hépatique, maladie de la vésicule biliaire, pyourétère, thrombocytopénie, neutropénie, agranulocytose, leucopénie, anémie (dont macrocytaire), maladie infectieuse, trouble hypotensif, œdème pulmonaire.
- **Interactions médicamenteuses** : 138 interactions recensées. Parmi les 20 premières renvoyées :
  - **Majeures** : défériprone, lexidronam de samarium (¹⁵³Sm), adalimumab, baricitinib.
  - **Modérées** : palifermine, chlorure de strontium (⁸⁹Sr), mercaptopurine, roflumilast, chloramphénicol (y compris ophtalmique), zidovudine, anatoxine tétanique, aldesleukine, alefacept, alemtuzumab, anakinra, vaccin contre l'anthrax, azathioprine.
  - **Mineures** : lévofloxacine, allopurinol.

Les mises en garde et contre-indications du texte de la notice ANSM n'ont pas pu être obtenues ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et aucun lien mécanistique plausible n'est étayé par les données.
- Le profil de sécurité (myélosuppression, interactions nombreuses) est préoccupant.
- Les données de sécurité de la notice sont manquantes, ce qui bloque le passage à l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-pentostatin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le médicament n'a plus d'AMM valide en France, et le profil de sécurité (myélosuppression, interactions nombreuses) est préoccupant. » Supprimé : le nombre ou le statut des AMM indiqué ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pentostatin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications).
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank).
- Réaliser une validation préclinique indépendante, comme des tests de sensibilité in vitro sur des lignées cellulaires de rhabdomyosarcome.
- Mener une revue de la littérature pour confirmer l'absence ou l'existence de données sur la pentostatine dans les sarcomes.
- Évaluer la situation réglementaire et la voie d'administration (injectable) si le projet se poursuit.

<!-- review:begin fr-lic-20261106-pentostatin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Évaluer la situation réglementaire (AMM annulée) et la voie d'administration (injectable) si le projet se poursuit. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pentostatin-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « e médicament n'a plus d'AMM valide en France, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Nipent (pentostatin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=674e0e6d-46ed-4868-9196-04019d667716) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NIPENT 10 mg, poudre pour solution pour injection, poudre pour solution pour perfusion est citée | Section sourcée ajoutée | [NIPENT 10 mg, poudre pour solution pour injection, poudre pour solution pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67322542/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

