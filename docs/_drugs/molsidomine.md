---
layout: default
title: Molsidomine
parent: Prédiction du modèle uniquement (L5)
nav_order: 512
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "MOLSIDOMINE"
predicted_indications: ["alopecia", "vascular disease", "venous thoracic outlet syndrome", "arterial thoracic outlet syndrome", "idiopathic spontaneous coronary artery dissection", "hypotrichosis simplex of the scalp", "visceral calciphylaxis", "neurogenic thoracic outlet syndrome", "hemangioendothelioma", "congenital hypotrichosis milia"]
description: "Molsidomine : nouvelle indication prédite, Alopecia (niveau de preuve L5). En France, AMM dans la BDPM : 9 (valides : 7)"
drugbank_id: DB09282
---

# Molsidomine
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

## Molsidomine: Alopecia
{: .text-alpha }

## Résumé en Une Phrase

La molsidomine est un donneur de monoxyde d'azote (NO), connu pour son usage antiangineux. Les données réglementaires françaises compilées pour ce rapport ne précisent toutefois pas le texte de l'indication approuvée.
Le modèle TxGNN la prédit comme potentiellement efficace pour la **maladie vasculaire**, avec **2 essais cliniques** et **20 publications** soutenant actuellement cette direction.

> Remarque : la première prédiction du modèle (alopécie) ne repose que sur le score, sans aucun essai ni publication. Ce rapport retient donc la maladie vasculaire (2e rang), seule prédiction disposant de preuves, comme indication principale évaluée.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Alopecia |
| Score de Prédiction TxGNN | 1.0000 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 7 sur 9) |
| Nombre d'AMM | 9 (valides : 7) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

La molsidomine est une prodrogue de la linsidomine (SIN-1), qui libère du monoxyde d'azote (NO). Les données détaillées sur le mécanisme d'action ne figurent pas dans les informations compilées ; cette description provient de la littérature associée.

Ce mécanisme est directement pertinent pour les maladies vasculaires : dysfonction endothéliale, maladie coronarienne et ischémie. La littérature décrit des effets anti-ischémiques, antiplaquettaires et fibrinolytiques, et la molsidomine est utilisée dans l'angor dans plusieurs pays, ce qui soutient la plausibilité biologique.

Il faut cependant rester prudent : les preuves sont surtout mécanistiques, pharmacologiques et cliniques anciennes. L'étiquette « maladie vasculaire » est large et ne correspond pas à une indication précise. La comparaison formelle avec l'indication d'origine n'a pas pu être faite, faute de texte d'indication dans les AMM.

Pour les autres prédictions (alopécie, hypotrichoses, syndromes du défilé thoracique, dissection coronaire spontanée, calciphylaxie viscérale, hémangioendothéliome), seul le score du modèle les soutient. Aucun essai ni publication n'a été retrouvé, et le lien mécanistique est faible ou spéculatif.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT01363661](https://clinicaltrials.gov/study/NCT01363661) | Phase 4 | Terminé | 165 | Molsidomine en traitement additionnel versus placebo (double aveugle) sur la fonction endothéliale (RH-PAT) après 12 mois chez des patients avec angor stable subissant une intervention coronarienne percutanée. Résultats non disponibles dans les données. |
| [NCT00382421](https://clinicaltrials.gov/study/NCT00382421) | Non applicable | Terminé | Non renseignée | SWISSI 1 : étude interventionnelle sur l'ischémie silencieuse chez des sujets asymptomatiques ; le rôle exact de la molsidomine n'est pas clair. |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [8743336](https://pubmed.ncbi.nlm.nih.gov/8743336/) | 1996 | Revue | Clin Pharmacokinet | Pharmacocinétique : prodrogue du NO, absorption rapide, biodisponibilité orale de 44 à 59 % |
| [1790782](https://pubmed.ncbi.nlm.nih.gov/1790782/) | 1991 | Revue | Eur Heart J | Comparaison nitrates et sydnonimines : effets pharmacodynamiques similaires, vasodilatation par libération de NO |
| [2242448](https://pubmed.ncbi.nlm.nih.gov/2242448/) | 1990 | Revue | Blood Vessels | Molsidomine, médicament établi de la maladie coronarienne, agissant via SIN-1 et la libération de NO |
| [2651251](https://pubmed.ncbi.nlm.nih.gov/2651251/) | 1989 | Étude clinique comparative (croisée randomisée) | Fortschr Med | Effet anti-ischémique de la molsidomine (2 × 2 mg) et du gallopamil chez 20 patients coronariens ; réduction du sous-décalage ST de 0,16 à 0,09 mV avec la molsidomine |
| [8438599](https://pubmed.ncbi.nlm.nih.gov/8438599/) | 1993 | Étude clinique | Wien Klin Wochenschr | Synergie de la prostacycline et de la molsidomine (fibrinolyse, effet antiplaquettaire) chez 20 patients avec artériopathie périphérique |
| [2598982](https://pubmed.ncbi.nlm.nih.gov/2598982/) | 1989 | Étude clinique | Eur J Clin Pharmacol | Comparaison hémodynamique nifédipine/molsidomine chez 24 patients coronariens ; baisse des pressions pulmonaire et télédiastolique ventriculaire gauche avec la molsidomine |
| [6393621](https://pubmed.ncbi.nlm.nih.gov/6393621/) | 1984 | Étude randomisée en double aveugle | Z Kardiol | Relation dose-effet (2, 4, 6 mg) sur le sous-décalage ST à l'effort chez 12 patients coronariens |
| [3838401](https://pubmed.ncbi.nlm.nih.gov/3838401/) | 1985 | Étude clinique | Am Heart J | Effets hémodynamiques comparés de la molsidomine, du dinitrate d'isosorbide et de la nifédipine |
| [3919549](https://pubmed.ncbi.nlm.nih.gov/3919549/) | 1985 | Préclinique (animal) | Am Heart J | Activité cardioprotectrice et antithrombotique dans des modèles animaux d'ischémie myocardique |
| [39316777](https://pubmed.ncbi.nlm.nih.gov/39316777/) | 2024 | Préclinique | ACS Appl Bio Mater | Nanoparticules à cristaux liquides chargées de molsidomine dans un modèle de varices induites par la niacine |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62439495 | MOLSIDOMINE EG 2 mg, comprimé sécable | Comprimé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 63967289 | MOLSIDOMINE ARROW 4 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 61544116 | MOLSIDOMINE EG 4 mg, comprimé | Comprimé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 62011103 | MOLSIDOMINE BIOGARAN 2 mg, comprimé sécable | Comprimé sécable | BIOGARAN | Active |
| 65707219 | MOLSIDOMINE BIOGARAN 4 mg, comprimé | Comprimé | BIOGARAN | Active |
| 67646277 | CORVASAL 4 mg, comprimé | Comprimé | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 68131878 | CORVASAL 2 mg, comprimé sécable | Comprimé sécable | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 60740076 | MOLSIDOMINE ARROW 2 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Archivée |
| 64674403 | MOLSIDOMINE MYLAN 4 mg, comprimé sécable | Comprimé sécable | MYLAN SAS | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-molsidomine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MOLSIDOMINE BIOGARAN 2 mg, comprimé sécable (code CIS 62011103), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement préventif de la crise angineuse sous toutes ses formes.
> Les comprimés de MOLSIDOMINE BIOGARAN ne sont pas adaptés au traitement de la crise d'angor.

Source : [MOLSIDOMINE BIOGARAN 2 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62011103/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62011103 ; date d'AMM : 2000-09-13 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-molsidomine-1 -->

## Considérations de Sécurité

Les mises en garde, contre-indications et interactions médicamenteuses ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour les informations de sécurité.

À noter : pour certaines prédictions (dissection coronaire spontanée, hémangioendothéliome), l'innocuité d'un vasodilatateur n'a pas été évaluée.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La maladie vasculaire est la seule prédiction avec un soutien réel (un essai de phase 4 terminé et de la littérature pharmacologique et clinique), mais les preuves restent de niveau L3, souvent anciennes, et l'indication est trop large. Aucune donnée de sécurité n'est disponible. La prédiction d'alopécie, bien que classée première, n'a aucun appui.

<!-- review:begin fr-lic-20261112-molsidomine-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Aucune donnée de sécurité n'est disponible, et les 8 AMM françaises (sur 8) sont valides. » Selon la BDPM (données du 2026-11-23 ; fiche produit consultée le 2026-11-24) : Supprimé : depuis la mise à jour hebdomadaire des AMM du 2026-11-09, la BDPM recense 8 AMM pour ce médicament, dont 7 valides et 1 annulée ; l'affirmation que toutes les AMM sont valides ne correspond plus aux données. Les chiffres à jour figurent dans l'aperçu rapide. Source: [Base de données publique des médicaments (BDPM) – fiche 60740076](https://base-donnees-publique.medicaments.gouv.fr/medicament/60740076/extrait).

<!-- review:end fr-lic-20261112-molsidomine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde, contre-indications, indication approuvée) afin de lever le blocage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Obtenir les résultats publiés de l'essai NCT01363661 (fonction endothéliale)
- Définir une indication vasculaire précise (par exemple dysfonction endothéliale, angor après intervention coronarienne) plutôt qu'une catégorie générale
- Évaluer la compatibilité de la voie d'administration avec l'indication visée

<!-- review:begin fr-lic-20261106-molsidomine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Définir une indication vasculaire précise (par exemple dysfonction endothéliale, angor après intervention coronarienne) plutôt qu'une catégorie générale / Clarifier les raisons de l'annulation des AMM (réglementaires, commerciales ou de sécurité) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-molsidomine-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Clarifier les raisons de l'annulation des AMM (réglementaires, commerciales ou de sécurité) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-24 | Supprimé : « et les 8 AMM françaises (sur 8) sont valides » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – fiche 60740076](https://base-donnees-publique.medicaments.gouv.fr/medicament/60740076/extrait) |
| 2026-11-24 | Tableau : l’AMM 60740076 (MOLSIDOMINE ARROW 2 mg) est archivée, non active | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal)) | [Base de données publique des médicaments (BDPM) – fiche 60740076](https://base-donnees-publique.medicaments.gouv.fr/medicament/60740076/extrait) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MOLSIDOMINE BIOGARAN 2 mg, comprimé sécable est citée | Section sourcée ajoutée | [MOLSIDOMINE BIOGARAN 2 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62011103/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

