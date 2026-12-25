---
layout: default
title: Niraparib
parent: Prédiction du modèle uniquement (L5)
nav_order: 538
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "niraparib"
predicted_indications: ["epiglottis neoplasm", "cystic neoplasm", "benign neoplasm of hypopharynx", "benign neoplasm of tongue", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "tumor of testis and paratestis", "inner ear neoplasm", "pre-malignant neoplasm", "schwannoma of jugular foramen"]
description: "Niraparib : nouvelle indication prédite, Epiglottis neoplasm (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Niraparib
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

## Niraparib: Epiglottis neoplasm
{: .text-alpha }

## Résumé en Une Phrase

Le niraparib est un inhibiteur de PARP, utilisé à l'origine dans les cancers de l'ovaire et du péritoine.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **néoplasme de l'épiglotte**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette prédiction : elle repose uniquement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Epiglottis neoplasm |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Niraparib (traduction non officielle) : « Le niraparib est un inhibiteur des enzymes PARP, notamment PARP-1 et PARP-2, qui jouent un rôle dans la réparation de l'ADN. Des études in vitro ont montré que la cytotoxicité induite par le niraparib pourrait impliquer l'inhibition de l'activité enzymatique des PARP et une formation accrue de complexes PARP-ADN, entraînant des lésions de l'ADN, l'apoptose et la mort cellulaire. » Texte original en anglais : "Niraparib is an inhibitor of PARP enzymes, including PARP-1 and PARP-2, that play a role in DNA repair. In vitro studies have shown that niraparib-induced cytotoxicity may involve inhibition of PARP enzymatic activity and increased formation of PARP-DNA complexes resulting in DNA damage, apoptosis, and cell death." ([DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d), version du 2026-07-28 ; consulté le 2026-11-19). D'après les connaissances générales, le niraparib appartient à la classe des inhibiteurs de PARP1/2. Ces médicaments exploitent la « létalité synthétique » : les cellules tumorales dont la réparation de l'ADN par recombinaison homologue est déficiente ne survivent pas lorsque PARP est bloquée.

Les indications d'origine (cancer de l'ovaire, carcinome péritonéal primitif, tumeur desmoplastique à petites cellules rondes) sont des tumeurs pour lesquelles cette vulnérabilité est bien décrite. Le passage vers une tumeur de l'épiglotte reposerait sur l'hypothèse que certaines tumeurs de la tête et du cou présenteraient aussi un déficit de réparation de l'ADN.

Cette hypothèse reste plausible mais non validée. Les données compilées ne documentent rien sur les tumeurs des muqueuses de la tête et du cou. Le score élevé du modèle ne remplace donc pas une preuve réelle.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné pour ces autorisations.

<!-- review:begin fr-lic-20261106-niraparib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les trois AMM sont annulées. Le texte d'indication approuvée n'est pas renseigné pour ces autorisations. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-niraparib-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61096104 | ZEJULA 100 mg, comprimé pelliculé | Comprimé pelliculé | GLAXOSMITHKLINE TRADING SERVICES (IRLANDE) | Active |
| 67707919 | ZEJULA 100 mg, gélule | Gélule | GLAXOSMITHKLINE TRADING SERVICES (IRLANDE) | Active |
| 69324990 | AKEEGA 100 mg/500 mg, comprimé pelliculé | Comprimé pelliculé | JANSSEN CILAG INTERNATIONAL NV | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-niraparib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZEJULA 100 mg, comprimé pelliculé (code CIS 61096104), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Zejula est indiqué :
> • en monothérapie pour le traitement d’entretien de patientes adultes atteintes d’un cancer épithélial avancé (stades FIGO III et IV) de haut grade de l’ovaire, des trompes de Fallope ou péritonéal primitif, qui sont en réponse (réponse complète ou partielle) à une première ligne de chimiothérapie à base de platine
> • en monothérapie pour le traitement d’entretien de patientes adultes atteintes d’un cancer épithélial séreux de haut grade de l’ovaire, des trompes de Fallope ou péritonéal primitif, sensible au platine et récidivant, qui sont en réponse (réponse complète ou partielle) à une chimiothérapie à base de platine.

Source : [ZEJULA 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zejula-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61096104 ; date d'AMM : 2022-05-30 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-niraparib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de PARP) |
| Risque de Myélosuppression | Non documenté dans les données compilées. Les cytopénies (thrombopénie, anémie, neutropénie) sont un effet connu de la classe : veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | NFS (numération formule sanguine) en priorité ; fonctions hépatique et rénale selon la notice |
| Protection de Manipulation | Veuillez consulter la notice pour les précautions de manipulation |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 351 interactions sont recensées. Parmi celles listées, les plus importantes sont :
  - **Majeures** : déféprone, lexidronam de samarium (¹⁵³Sm).
  - **Modérées** :
    - antithrombotiques et anticoagulants : acide acétylsalicylique, abciximab, alteplase, antithrombine III, apixaban, dipyridamole, bétrixaban, bivalirudine, cangrelor, caplacizumab, cilostazol ;
    - radiopharmaceutiques et anticorps radiomarqués : iobenguane (I-131), ibritumomab tiuxétan, tositumomab (avec ou sans I-131), chlorure de strontium Sr-89 ;
    - autres : rolapitant, palifermine.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour le néoplasme de l'épiglotte repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication ni mécanisme documenté.
- Les mises en garde et contre-indications de la notice ne sont pas disponibles : le dépistage de sécurité ne peut donc pas être mené.

<!-- review:begin fr-lic-20261106-niraparib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour le néoplasme de l'épiglotte repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication ni mécanisme documenté. / Les AMM françaises sont toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-niraparib-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (ANSM) pour les mises en garde et contre-indications.
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank).
- Mener une revue ciblée de la littérature sur les inhibiteurs de PARP dans les cancers de la tête et du cou, avec recherche de biomarqueurs de déficience de réparation de l'ADN (HRD).

<!-- review:begin fr-lic-20261106-niraparib-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Mener une revue ciblée de la littérature sur les inhibiteurs de PARP dans les cancers de la tête et du cou, avec recherche de biomarqueurs de déficience de réparation de l'ADN (HRD). / Clarifier la situation réglementaire : les AMM sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-niraparib-3 -->

**Remarque :** parmi les autres prédictions, la « tumeur kystique » (2ᵉ rang, niveau L2) dispose de données plus solides. Elle est soutenue par un essai de phase 2 en recrutement (NCT04716686, niraparib en monothérapie dans le carcinome séreux de l'endomètre). Il s'agit toutefois surtout d'une extension des indications ovariennes existantes plutôt que d'une indication réellement nouvelle. Elle pourrait être évaluée séparément.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les trois AMM sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Les AMM françaises sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarifier la situation réglementaire : les AMM sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZEJULA 100 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [ZEJULA 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/zejula-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

