---
layout: default
title: Sulindac
parent: Prédiction du modèle uniquement (L5)
nav_order: 722
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "SULINDAC"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "brachyolmia", "myosclerosis", "pseudoachondroplasia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "WHIM syndrome", "hypermobility of coccyx"]
description: "Sulindac : nouvelle indication prédite, Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) (niveau de preuve L5). Indication d'origine : Non renseignée …"
---

# Sulindac
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Sulindac: Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## Résumé en Une Phrase

Le sulindac est un anti-inflammatoire non stéroïdien (AINS) utilisé à l'origine dans des affections ostéo-articulaires comme la polyarthrite rhumatoïde, la spondylarthrite ankylosante, l'arthrose, la bursite, la tendinite et la goutte.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **dysplasie acromésomélique de type Hunter-Thompson**, avec un score élevé.
Cependant, **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction : elle repose uniquement sur le modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) |
| Score de Prédiction TxGNN | 0.9992 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Sulindac est (traduction non officielle) : « Inhibiteur de la cyclo-oxygénase ». Texte original en anglais : "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL15770 (sulindac): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL15770), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le sulindac fait partie de la classe des AINS et agit par inhibition des cyclooxygénases (COX), ce qui réduit la production de prostaglandines inflammatoires. Son efficacité symptomatique dans les affections articulaires inflammatoires est établie.

La dysplasie acromésomélique de type Hunter-Thompson est une dysplasie squelettique rare liée à CDMP1/GDF5, impliquant la voie de signalisation des BMP. Aucun lien mécanistique clair n'existe entre l'inhibition de la COX et cette voie. Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, par exemple des phénotypes squelettiques ou articulaires communs, et non une preuve biologique.

Les autres prédictions les mieux classées vont dans le même sens : brachyolmie (y compris avec amélogenèse imparfaite), myosclérose, pseudoachondroplasie, syndrome brachydactylie-syndactylie, syndrome WHIM, vasculite rhumatoïde et hypermobilité du coccyx. Toutes restent au niveau L5. La vasculite rhumatoïde est la plus proche de l'indication d'origine, mais elle relève d'une immunosuppression (corticoïdes, cyclophosphamide, rituximab) et non des AINS. Pour l'hypermobilité du coccyx, seul un soulagement symptomatique de la douleur serait envisageable.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65862059 | ARTHROCINE 100 mg, comprimé | Comprimé | MEDAC | Active |
| 62028152 | ARTHROCINE 200 mg, comprimé sécable | Comprimé sécable | MEDAC | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-sulindac-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ARTHROCINE 200 mg, comprimé sécable (code CIS 62028152), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Elles procèdent de l'activité anti-inflammatoire du sulindac, de l'importance des manifestations d'intolérance auxquelles le médicament donne lieu et de sa place dans l'éventail des produits anti-inflammatoires actuellement disponibles.
> Elles sont limitées, chez l'adulte et l'enfant à partir de 15 ans, au :
> · traitement symptomatique au long cours :
> o des rhumatismes inflammatoires chroniques, notamment polyarthrite rhumatoïde, spondylarthrite ankylosante,

Source : [ARTHROCINE 200 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62028152/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62028152 ; date d'AMM : 1996-12-05 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sulindac-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées pour ce rapport. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances** (à titre indicatif, ne provenant pas du texte de la notice) : hypertension, maladie rénale, maladie hépatique, maladie de la vésicule biliaire, insuffisance cardiaque congestive, ulcère gastroduodénal (dont actif), lupus érythémateux systémique, maladie du tissu conjonctif, troubles de la coagulation, infarctus du myocarde et thrombose coronarienne, maladies cardiovasculaires, anémies et hémoglobinopathies, néphrolithiase, néphropathie urique aiguë, dépendance/abus de substances.
- **Interactions médicamenteuses** : 100 interactions ont été recensées. Parmi les plus représentatives :
  - Modérées : acide acétylsalicylique, corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone), metformine, glimépiride, chlorpropamide, mésalazine, balsalazide, citrate et bicarbonate de potassium, picosulfate de sodium, polyéthylèneglycol avec électrolytes, sulfate de sodium.
  - Mineures : famotidine, ranitidine, cimétidine, linaclotide.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et sans lien mécanistique plausible entre l'inhibition de la COX et la voie GDF5/BMP.

<!-- review:begin fr-lic-20261106-sulindac-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et sans lien mécanistique plausible entre l'inhibition de la COX et la voie GDF5/BMP. De plus, le profil de contre-indications est lourd et il n'existe plus d'AMM active en France. » Supprimé : l'affirmation contredisait les données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sulindac-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données détaillées sur le mécanisme d'action du sulindac.
- Les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le dépistage de sécurité).
- Des données précliniques ou cliniques spécifiques à la dysplasie ciblée ; à défaut, réévaluer des candidats plus plausibles (par exemple la vasculite rhumatoïde) avec des données directes.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, le profil de contre-indications est lourd et il n'existe plus d'AMM active en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL15770 (sulindac): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL15770) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ARTHROCINE 200 mg, comprimé sécable est citée | Section sourcée ajoutée | [ARTHROCINE 200 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62028152/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

