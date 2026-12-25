---
layout: default
title: Fulvestrant
parent: Prédiction du modèle uniquement (L5)
nav_order: 353
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "FULVESTRANT"
predicted_indications: ["HIV infectious disease", "multiple endocrine neoplasia", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "rheumatoid arthritis", "acne (disease)", "brachydactyly-syndactyly syndrome", "hemoglobinopathy", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
description: "Fulvestrant : nouvelle indication prédite, Infection par le VIH (HIV infectious disease) (niveau de preuve L5). En France, AMM dans la BDPM : 11 (valides : 11)"
---

# Fulvestrant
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

## Fulvestrant: Infection par le VIH (HIV infectious disease)
{: .text-alpha }

## Résumé en Une Phrase

Fulvestrant est un antagoniste et dégradeur du récepteur des œstrogènes, utilisé dans le cancer du sein hormonodépendant avancé.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**infection par le VIH**,
mais aucun essai clinique n'est enregistré et seules **2 publications** précliniques ou indirectes abordent cette piste. Il s'agit donc d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Infection par le VIH (HIV infectious disease) |
| Score de Prédiction TxGNN | 0.9991 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 11 sur 11) |
| Nombre d'AMM | 11 (valides : 11) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Fulvestrant (traduction non officielle) : « De nombreux cancers du sein possèdent des récepteurs aux œstrogènes (RE) et la croissance de ces tumeurs peut être stimulée par les œstrogènes. Le fulvestrant est un antagoniste des récepteurs aux œstrogènes qui se lie au récepteur aux œstrogènes de manière compétitive avec une affinité comparable à celle de l'estradiol et qui régule à la baisse la protéine RE dans les cellules de cancer du sein humain. » Texte original en anglais : "Many breast cancers have estrogen receptors (ER) and the growth of these tumors can be stimulated by estrogen. Fulvestrant is an estrogen receptor antagonist that binds to the estrogen receptor in a competitive manner with affinity comparable to that of estradiol and downregulates the ER protein in human breast cancer cells." ([DailyMed: Cligavyx (fulvestrant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20d8ca3-8837-4003-8b01-1ebec342062a), version du 2026-10-16 ; consulté le 2026-11-19). Sur la base des informations connues, fulvestrant est un antagoniste pur du récepteur des œstrogènes (ER) qui favorise aussi sa dégradation. Son efficacité a été établie dans le cancer du sein HR+/HER2-, seul ou en association (par exemple avec le ribociclib ou l'alpélisib).

Le lien avec le VIH reste une hypothèse. Le récepteur ERα est exprimé dans les lymphocytes T CD4+, et une étude de 2026 (PMID 42430506) examine l'effet de ligands du récepteur, dont le fulvestrant, et d'agents de réversion de la latence du VIH sur ERα. Bloquer ou dégrader ce récepteur pourrait théoriquement moduler la latence virale. Cette idée n'a été explorée qu'in vitro, et aucune donnée clinique n'existe.

Le score très élevé du modèle TxGNN (deep learning) (0,9991) peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ou clinique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement pour l'infection par le VIH.

<!-- review:begin fr-lic-20261106-fulvestrant-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 10 AMM sont au statut « annulée ». » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fulvestrant-1 -->

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [42430506](https://pubmed.ncbi.nlm.nih.gov/42430506/) | 2026 | Étude préclinique / in vitro | JCI Insight | Effet des œstrogènes, du fulvestrant et des agents de réversion de la latence du VIH sur la translocation nucléaire d'ERα dans les lymphocytes T CD4+ |
| [40343334](https://pubmed.ncbi.nlm.nih.gov/40343334/) | 2025 | Analyse cross-omique de cohortes | Research Square | Étude sur la myélopathie associée à HTLV-1 (un autre rétrovirus) ; contexte indirect uniquement |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60446306 | FULVESTRANT EG 250 mg, solution injectable en seringue préremplie | Solution injectable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66475706 | FULVESTRANT ARROW 250 mg, solution injectable en seringue pré-remplie | Solution injectable | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 69289895 | FULVESTRANT MYLAN 250 mg, solution injectable en seringue préremplie | Solution injectable | MYLAN PHARMACEUTICALS (IRLANDE) | Active |
| 63545028 | FASLODEX 250 mg, solution injectable | Solution injectable | ASTRAZENECA AB | Active |
| 62062457 | FULVESTRANT SANDOZ 250 mg, solution injectable en seringue pré-remplie | Solution injectable | SANDOZ | Active |
| 66855936 | FULVESTRANT ACCORD 250 mg, solution injectable en seringue pré-remplie | Solution injectable | ACCORD HEALTHCARE FRANCE | Active |
| 68787149 | FULVESTRANT HIKMA 250 mg, solution injectable en seringue pré-remplie | Solution injectable | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 64519965 | FULVESTRANT BIOGARAN 250 mg, solution injectable en seringue préremplie | Solution injectable | BIOGARAN | Active |
| 63572534 | FULVESTRANT ZENTIVA 250 mg, solution injectable en seringue préremplie | Solution injectable | ZENTIVA FRANCE | Active |
| 63053767 | FULVESTRANT TEVA 250 mg, solution injectable en seringue préremplie | Solution injectable | TEVA SANTE | Active |
| 65606558 | FULVESTRANT EG LABO 250 mg, solution injectable en seringue préremplie | Solution injectable | EG LABO - LABORATOIRES EUROGENERICS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-fulvestrant-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FULVESTRANT SANDOZ 250 mg, solution injectable en seringue pré-remplie (code CIS 62062457), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> FULVESTRANT SANDOZ est indiqué
> · En monothérapie dans le traitement du cancer du sein localement avancé ou métastatique, positif pour les récepteurs aux estrogènes, chez les femmes ménopausées :

Source : [FULVESTRANT SANDOZ 250 mg, solution injectable en seringue pré-remplie — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62062457/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62062457 ; date d'AMM : 2017-12-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fulvestrant-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Hormonothérapie anticancéreuse (antagoniste/dégradeur du récepteur des œstrogènes), non cytotoxique conventionnelle |
| Risque de Myélosuppression | Aucune donnée de toxicité disponible dans les données compilées |
| Classification d'Émétogénicité | Aucune donnée disponible |
| Éléments de Surveillance | Fonction hépatique, numération plaquettaire et paramètres de coagulation (voir contre-indications issues du graphe de connaissances) |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

- **Maladies associées à une contre-indication dans le graphe de connaissances** (liens du graphe, et non texte de notice) : maladie du foie, maladie de la vésicule biliaire, thrombocytopénie, trouble de la coagulation sanguine.
- **Interactions médicamenteuses** : 92 interactions sont recensées, toutes de niveau de gravité non précisé. Parmi elles : warfarine, acide acétylsalicylique, dexaméthasone, prednisone, simvastatine, metformine, oméprazole, pantoprazole, lansoprazole, ondansétron, métoclopramide et morphine. L'association avec la warfarine mérite une attention particulière, compte tenu du risque hémorragique lié à la coagulation et aux plaquettes.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
La prédiction repose uniquement sur le modèle et sur une étude in vitro, sans essai clinique. Les données de sécurité de la notice sont absentes, ce qui bloque le passage à l'étape de criblage de sécurité. Des AMM françaises sont valides (statut des AMM : voir l'Aperçu rapide) et le médicament est commercialisé.

<!-- review:begin fr-lic-20261124-fulvestrant-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 10 AMM françaises sur 10 sont valides » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-fulvestrant-1 -->

Les autres indications prédites ne sont pas plus solides :
- **Neoplasie endocrinienne multiple** : les 13 essais retrouvés portent sur le cancer du sein HR+/HER2-, et non sur cette maladie. L'association vient probablement d'un mot-clé ou d'un appariement trop large.
- **Polyarthrite rhumatoïde** : les preuves sont indirectes et en partie contradictoires. Une étude chez le rat suggère que le blocage des œstrogènes aggrave l'inflammation, ce qui laisse craindre un effet délétère.
- **Autres prédictions** (infection par le virus de l'immunodéficience simienne, SIDA félin, acné, maladies génétiques rares, hémoglobinopathie) : aucune preuve, avec parfois un modèle animal ou vétérinaire seulement.

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications de la notice ANSM (lacune bloquante)
- Données détaillées sur le mécanisme d'action (à obtenir via DrugBank)
- Études précliniques supplémentaires sur la modulation de ERα dans la latence du VIH, avant d'envisager un essai clinique
- Évaluation du rapport bénéfice/risque d'une hormonothérapie anti-œstrogène dans une population atteinte du VIH

<!-- review:begin fr-lic-20261106-fulvestrant-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Données détaillées sur le mécanisme d'action (à obtenir via DrugBank) / Indications approuvées des AMM, et clarification de la situation réglementaire des produits annulés » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fulvestrant-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 10 AMM sont au statut « annulée » » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Indications approuvées des AMM, et clarification de la situation réglementaire des produits annulés » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cligavyx (fulvestrant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20d8ca3-8837-4003-8b01-1ebec342062a) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FULVESTRANT SANDOZ 250 mg, solution injectable en seringue pré-remplie est citée | Section sourcée ajoutée | [FULVESTRANT SANDOZ 250 mg, solution injectable en seringue pré-remplie — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62062457/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

