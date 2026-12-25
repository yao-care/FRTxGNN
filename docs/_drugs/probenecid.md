---
layout: default
title: Probenecid
parent: Prédiction du modèle uniquement (L5)
nav_order: 633
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "probenecid"
predicted_indications: ["hypouricemia, renal", "Lesch-Nyhan syndrome", "hypoxanthine guanine phosphoribosyltransferase partial deficiency"]
description: "Probenecid : nouvelle indication prédite, Hypouricémie rénale (hypouricemia, renal) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Probenecid
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Probenecid: Hypouricémie rénale (hypouricemia, renal)
{: .text-alpha }

## Résumé en Une Phrase

Le probénécide est un uricosurique initialement utilisé pour traiter la goutte et l'hyperuricémie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypouricémie rénale**, mais cette prédiction est très probablement un faux positif : le mécanisme du médicament va dans le sens contraire de la physiopathologie de la maladie.
Aucun essai clinique n'est enregistré, et **20 publications** ont été retrouvées, dont aucune ne démontre un bénéfice du probénécide dans cette maladie.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hypouricémie rénale (hypouricemia, renal) |
| Score de Prédiction TxGNN | 0.9973 |
| Niveau de Preuve | L5 (prédiction du modèle sans étude clinique ; le niveau L4 attribué dans les données compilées reflète des études mécanistiques et physiologiques) |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Probenecid (traduction non officielle) : « Le probénécide est un agent uricosurique et un agent bloquant tubulaire rénal. » Texte original en anglais : "Probenecid is a uricosuric and renal tubular blocking agent." ([DailyMed: probenecid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=65b4888c-d49a-433f-9bfd-17880ae40069), version du 2026-11-06 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques établies, le probénécide inhibe le transporteur URAT1 (SLC22A12) ainsi que OAT1 et OAT3. Il réduit ainsi la réabsorption tubulaire rénale de l'urate et augmente son excrétion urinaire, ce qui explique son usage dans la goutte.

Le lien avec l'hypouricémie rénale est donc évident sur le plan du réseau de connaissances : la maladie résulte d'une perte de fonction d'URAT1 (ou de GLUT9), avec une excrétion excessive d'urate et une uricémie basse. Le score élevé reflète probablement cette proximité (métabolisme de l'acide urique, transporteur URAT1) et non un bénéfice thérapeutique.

Le mécanisme du probénécide reproduit la physiopathologie de la maladie au lieu de la corriger. Une action uricosurique supplémentaire aggraverait le phénotype et pourrait augmenter le risque d'insuffisance rénale aiguë d'effort et de lithiase urinaire. Le lien est pertinent mécanistiquement, mais **directionnellement contre-indiqué**.

Les deux autres prédictions (syndrome de Lesch-Nyhan, déficit partiel en HPRT) reposent aussi uniquement sur la proximité avec la goutte et l'hyperuricémie. Elles ne sont soutenues par aucun essai clinique. Dans ces maladies, les inhibiteurs de la xanthine oxydase (allopurinol) sont préférés, car les uricosuriques augmentent la charge urinaire en acide urique et le risque de néphrolithiase.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Les publications ci-dessous sont les plus pertinentes parmi les 20 retrouvées. Il s'agit de revues, d'une analyse génétique de cohorte et de rapports de cas ; aucun essai randomisé. Le probénécide y apparaît surtout comme outil diagnostique (test de réponse uricosurique), non comme traitement.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [14694169](https://pubmed.ncbi.nlm.nih.gov/14694169/) | 2004 | Cohorte (analyse génétique) | J Am Soc Nephrol | Analyse de SLC22A12 chez 32 patients japonais : les mutations d'URAT1 causent l'hypouricémie rénale |
| [16678460](https://pubmed.ncbi.nlm.nih.gov/16678460/) | 2006 | Revue | Mol Genet Metab | L'hypouricémie rénale héréditaire est due le plus souvent à une perte de fonction d'URAT1 |
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Revue narrative | Clin Rheumatol | Mise à jour pour le rhumatologue sur les causes de l'hypouricémie |
| [7771493](https://pubmed.ncbi.nlm.nih.gov/7771493/) | 1995 | Revue / cas | Am J Kidney Dis | Prévention de l'insuffisance rénale aiguë d'effort chez un patient avec hypouricémie rénale |
| [854144](https://pubmed.ncbi.nlm.nih.gov/854144/) | 1977 | Série de cas | Nephron | Réponse atténuée de la clairance de l'acide urique au probénécide et au pyrazinamide : défaut tubulaire de réabsorption |
| [8533596](https://pubmed.ncbi.nlm.nih.gov/8533596/) | 1995 | Cas | Acta Paediatr Jpn | Insuffisance rénale aiguë après effort chez un adolescent ; les tests probénécide/pyrazinamide montrent un défaut total |
| [2709741](https://pubmed.ncbi.nlm.nih.gov/2709741/) | 1989 | Cas | Klin Wochenschr | Insuffisance rénale aiguë par néphropathie uratique ; excrétion augmentée par le probénécide |
| [8302413](https://pubmed.ncbi.nlm.nih.gov/8302413/) | 1993 | Cas | Nephron | Hypouricémie avec lithiase ; le probénécide augmente la clairance de l'urate ; traitement par alcalinisation des urines |
| [3808147](https://pubmed.ncbi.nlm.nih.gov/3808147/) | 1987 | Cas familial | Nephron | Hypouricémie familiale avec réabsorption préservée ; réponse nette au probénécide |
| [14747372](https://pubmed.ncbi.nlm.nih.gov/14747372/) | 2004 | Étude préclinique | J Am Soc Nephrol | Fonction et localisation d'URAT1 dans le rein de souris |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68335966 | SANTURIL 500 mg, comprimé sécable | Comprimé sécable | LIPOMED (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-probenecid-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SANTURIL 500 mg, comprimé sécable (code CIS 68335966), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de l’hyperuricémie symptomatique (arthrite goutteuse) chez les patients présentant une résistance ou une intolérance aux inhibiteurs de la xanthine oxydase.
> Une utilisation en monothérapie ou en association avec un inhibiteur de la xanthine oxydase (sauf en cas d’intolérance) est envisageable.

Source : [SANTURIL 500 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68335966/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68335966 ; date d'AMM : 2019-04-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-probenecid-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) :
  - Insuffisance hépatique, maladie rénale et insuffisance de la fonction rénale, pyo-uretère
  - Maladies hématologiques : thrombocytopénie, leucopénie, agranulocytose, neutropénie (dont formes congénitales et cycliques)
  - Ulcère gastroduodénal
  - Atteintes musculaires : myopathie, rhabdomyolyse, paralysie périodique familiale
  - Affections digestives : diarrhée, colite à *Clostridium difficile*, entérocolite nécrosante périnatale
- **Interactions médicamenteuses** (71 interactions recensées ; principales) :
  - **Majeures** : phénylbutyrate, phénylbutyrate de glycérol
  - **Modérées** : acide acétylsalicylique, sulfamides hypoglycémiants (chlorpropamide, glimépiride, glipizide, glibenclamide, tolazamide, tolbutamide, acétohexamide), glinides (répaglinide, natéglinide)
  - **Mineures** : famotidine, amoxicilline, lévofloxacine, éluxadoline

Pour la contre-indication rénale, le risque est particulièrement pertinent ici : une uricosurie accrue peut favoriser l'insuffisance rénale aiguë d'effort et la lithiase chez les patients atteints d'hypouricémie rénale.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le mécanisme uricosurique du probénécide aggraverait l'hypouricémie rénale au lieu de la corriger. La prédiction est probablement un faux positif, sans essai clinique.

<!-- review:begin fr-lic-20261106-probenecid-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction est probablement un faux positif, sans essai clinique, et l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-probenecid-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les avertissements et contre-indications de la notice officielle de l'ANSM (données bloquantes pour le criblage de sécurité)
- Les données détaillées sur le mécanisme d'action (DrugBank)
- Une revue de la pertinence des publications retrouvées, dont la pertinence reste à évaluer
- Une réévaluation des prédictions alternatives (Lesch-Nyhan, déficit partiel en HPRT) uniquement si des preuves cliniques apparaissent, sachant que l'allopurinol reste le traitement de référence

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: probenecid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=65b4888c-d49a-433f-9bfd-17880ae40069) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SANTURIL 500 mg, comprimé sécable est citée | Section sourcée ajoutée | [SANTURIL 500 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68335966/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

