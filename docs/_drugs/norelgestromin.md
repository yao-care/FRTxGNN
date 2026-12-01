---
layout: default
title: Norelgestromin
parent: Prédiction du modèle uniquement (L5)
nav_order: 544
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Norelgestromin : nouvelle indication prédite, Aménorrhée (niveau de preuve L5). Indication d'origine : Non renseignée dans l'AMM"
monitor_inn: "norelgestromin"
predicted_indications: ["amenorrhea (disease)"]
---

# Norelgestromin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Norelgestromine : D'une indication d'origine non renseignée à l'aménorrhée
{: .text-alpha }

## Résumé en Une Phrase

La norelgestromine est le principal métabolite actif du norgestimate ; elle figure dans la BDPM sous forme de dispositif transdermique (EVRA), associée à l'éthinylestradiol. Le texte de son indication d'origine n'est pas renseigné dans les données compilées pour ce rapport.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**aménorrhée**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction.

<!-- review:begin fr-lic-20261201s-norelgestromin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « La norelgestromine est le principal métabolite actif du norgestimate, un progestatif commercialisé en France sous forme de dispositif transdermique (EVRA), associé à l'éthinylestradiol. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-norelgestromin-1 -->

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans l'AMM |
| Nouvelle Indication Prédite | Aménorrhée |
| Score de Prédiction TxGNN | 0,9951 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour norelgestromin and ethinyl estradiol (association contenant Norelgestromin) (traduction non officielle) : « La NGMN est le progestatif actif principalement responsable de l'activité progestative observée chez la femme après application du dispositif transdermique de norelgestromine et d'éthinylestradiol. » Texte original en anglais : "NGMN is the active progestin largely responsible for the progestational activity that occurs in women following application of norelgestromin and ethinyl estradiol transdermal system." ([DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02), version du 2026-04-16 ; consulté le 2026-11-19). Sur la base des informations connues, la norelgestromine est un progestatif, agoniste du récepteur de la progestérone, et le métabolite actif principal du norgestimate.

Les progestatifs sont utilisés pour provoquer un saignement de privation dans l'aménorrhée secondaire. L'effet progestatif sur l'endomètre constitue donc un lien mécanistique plausible avec cette indication.

Cette plausibilité reste théorique. Le score de 0,9951 est une prédiction purement computationnelle. De plus, la forme recensée dans la BDPM est un patch transdermique associant l'éthinylestradiol, à visée contraceptive, qui modifie lui-même le profil des saignements menstruels. Un usage réel dans l'aménorrhée serait donc difficile à interpréter.

<!-- review:begin fr-lic-20261201s-norelgestromin-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « De plus, la forme commercialisée est un patch transdermique associant l'éthinylestradiol, » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-norelgestromin-2 -->

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69729088 | EVRA 203 microgrammes/24 heures + 33,9 microgrammes/24 heures, dispositif transdermique | Dispositif | GEDEON RICHTER | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

## Considérations de Sécurité

- **Interactions Médicamenteuses** : une interaction de niveau **majeur** est signalée avec le **sugammadex**.
- **Contre-indications potentielles (graphe de connaissances, hors texte de la notice)** : les relations du graphe de connaissances associent le médicament aux affections suivantes, à vérifier auprès de la notice :
  - Cardiovasculaires et métaboliques : hypertension, thrombophlébite, maladie coronarienne, hyperlipidémie (dont familiale), hypertriglycéridémie, diabète, acidocétose diabétique, hyperglycémie.
  - Hépatiques et rénales : maladie hépatique, maladie de la vésicule biliaire, maladie rénale, pyo-uretère.
  - Neurologiques et psychiatriques : épilepsie, migraine, trouble anxieux, trouble névrotique, trouble dysthymique.
  - Autres : porphyries, lupus érythémateux systémique (dont forme pédiatrique), asthme (intrinsèque et allergique), carcinome du sein chez la femme.

Les mises en garde et contre-indications issues de la notice ANSM ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique ni publication.
- La seule forme connue est un patch contraceptif combiné, ce qui limite toute voie de développement.
- Les données de sécurité de la notice, nécessaires au criblage de sécurité, sont manquantes.

<!-- review:begin fr-lic-20261106-norelgestromin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée, et la seule forme connue est un patch contraceptif combiné, ce qui limite toute voie de développement. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-norelgestromin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications).
- Obtenir les données sur le mécanisme d'action depuis DrugBank.
- Préciser l'indication d'origine de l'AMM.
- Rechercher des études cliniques ou observationnelles sur les progestatifs dans l'aménorrhée.
- Évaluer la compatibilité de la voie d'administration et la pertinence d'une formulation sans œstrogène.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02) |
| 2026-12-01 | « commercialisé sous forme de dispositif (EVRA) » → figure dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « forme commercialisée » → forme recensée dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

