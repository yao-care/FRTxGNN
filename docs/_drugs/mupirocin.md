---
layout: default
title: Mupirocin
parent: Prédiction du modèle uniquement (L5)
nav_order: 518
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "mupirocin"
predicted_indications: ["pleural empyema (disease)", "punctate epithelial keratoconjunctivitis"]
description: "Mupirocin : nouvelle indication prédite, Empyème pleural (pleural empyema (disease)) (niveau de preuve L5). En France, AMM dans la BDPM : 7 (valides : 7)"
---

# Mupirocin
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

## Mupirocin: Empyème pleural (pleural empyema (disease))
{: .text-alpha }

## Résumé en Une Phrase

La mupirocine est un antibiotique topique, initialement utilisé pour le traitement de l'impétigo et de l'impétigo bulleux.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**empyème pleural**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Empyème pleural (pleural empyema (disease)) |
| Score de Prédiction TxGNN | 0.9949 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 7) |
| Nombre d'AMM | 7 (valides : 7) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Mupirocin (traduction non officielle) : « La mupirocine est un antibactérien inhibiteur de l'ARN synthétase. […] La mupirocine inhibe la synthèse protéique bactérienne en se liant de manière réversible et spécifique à l'isoleucyl-ARN de transfert (ARNt) synthétase bactérienne. La mupirocine est bactéricide aux concentrations obtenues par administration topique. » Texte original en anglais : "Mupirocin is an RNA synthetase inhibitor antibacterial. […] Mupirocin inhibits bacterial protein synthesis by reversibly and specifically binding to bacterial isoleucyl-transfer RNA (tRNA) synthetase. Mupirocin is bactericidal at concentrations achieved by topical administration." ([DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870), version du 2020-03-20 ; consulté le 2026-11-19). D'après les connaissances générales, la mupirocine est un antibiotique topique qui inhibe l'isoleucyl-ARNt synthétase bactérienne et agit principalement sur *Staphylococcus aureus* (y compris le SARM) et sur les streptocoques. Ces informations ne proviennent pas des données de mécanisme du dossier et ne sont donc pas retenues comme preuve.

Le lien avec l'empyème pleural est lâche : cette infection est souvent causée par ces mêmes germes, d'où une certaine logique antibactérienne. Toutefois, la plausibilité pharmacocinétique est **très faible**. La mupirocine n'est approuvée que par voie topique, son exposition systémique est négligeable et elle est rapidement hydrolysée en acide monique inactif. Elle ne convient donc pas au traitement systémique ou intrapleural d'une infection profonde.

Le score TxGNN très élevé (0.9949) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique d'efficacité.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66325311 | BACTROBAN 2 %, pommade nasale | Pommade | GLAXOSMITHKLINE | Active |
| 69265691 | MUPIDERM 2 %, pommade | Pommade | ALMIRALL | Active |
| 65777420 | MUPIROCINE VIATRIS 2 %, pommade | Pommade | VIATRIS SANTE | Active |
| 64347960 | MUPIROCINE EG 2%, pommade | Pommade | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61059102 | MUPIROCINE ARROW 2 %, pommade | Pommade | ARROW GENERIQUES | Active |
| 68172597 | MUPIROCINE BIOGARAN 2 %, pommade | Pommade | BOUCHARA-RECORDATI | Active |
| 62270981 | MUPIROCINE SUBSTIPHARM 2 %, pommade | Pommade | SUBSTIPHARM | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-mupirocin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MUPIROCINE ARROW 2 %, pommade (code CIS 61059102), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Infections de la peau dues à staphylocoque et streptocoque :
> · impétigos et dermatoses impétiginisées :
> o en traitement local uniquement dans les formes localisées à petit nombre de lésions,
> o en traitement local d'appoint en association à une antibiothérapie générale adaptée dans les formes les plus étendues.

Source : [MUPIROCINE ARROW 2 %, pommade — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61059102/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61059102 ; date d'AMM : 2016-11-18 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-mupirocin-1 -->

## Considérations de Sécurité

- **Contre-indication issue du graphe de connaissances** : dermatite (information issue du graphe de connaissances, et non du texte de la notice).
- **Interactions médicamenteuses** : 118 interactions recensées, toutes de niveau « inconnu ». Exemples : calcitriol, clotrimazole, morphine, metformine, pantoprazole, oméprazole, sucralfate, vancomycine, triamcinolone, prednisone.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et la voie topique de la mupirocine est incompatible avec une infection pleurale profonde.
- Le médicament est commercialisé en France : 7 AMM valides sur 7. Les données de sécurité officielles sont absentes.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle de l'ANSM (mises en garde et contre-indications), une lacune bloquante pour l'évaluation de sécurité
- Obtenir les données détaillées sur le mécanisme d'action depuis DrugBank
- Démontrer une faisabilité pharmacocinétique (exposition locale ou systémique suffisante, voie d'administration compatible)
- Rechercher des données précliniques ou cliniques sur l'empyème pleural

**Note sur la seconde prédiction :** la kératoconjonctivite épithéliale ponctuée (score TxGNN 0,9910, niveau L5, Hold) n'est étayée par aucune preuve directe. La pommade de mupirocine n'est ni formulée ni approuvée pour l'usage ophtalmique, et sa sécurité sur la surface oculaire n'est pas établie. Seul un sous-groupe d'origine staphylococcique pourrait présenter un lien antibactérien.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MUPIROCINE ARROW 2 %, pommade est citée | Section sourcée ajoutée | [MUPIROCINE ARROW 2 %, pommade — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61059102/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

