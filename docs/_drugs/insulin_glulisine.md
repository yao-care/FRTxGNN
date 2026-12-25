---
layout: default
title: Insulin Glulisine
parent: Prédiction du modèle uniquement (L5)
nav_order: 403
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "insulin glulisine"
predicted_indications: ["thiamine-responsive dysfunction syndrome", "opsismodysplasia", "classic stiff person syndrome", "focal stiff limb syndrome", "autoimmune oophoritis", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
description: "Insulin Glulisine : nouvelle indication prédite, Thiamine-responsive dysfunction syndrome (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Insulin Glulisine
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

## Insulin Glulisine: Thiamine-responsive dysfunction syndrome
{: .text-alpha }

## Résumé en Une Phrase

L'insuline glulisine est un analogue de l'insuline à action rapide, initialement utilisé pour le traitement du diabète sucré et de l'acidocétose diabétique.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **diabète de type 1**, avec **28 essais cliniques** et **19 publications** soutenant actuellement cette direction.
Il faut noter qu'il s'agit ici moins d'un véritable repositionnement que de la confirmation d'une indication existante, le diabète de type 1 relevant du diabète sucré.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Thiamine-responsive dysfunction syndrome |
| Score de Prédiction TxGNN | 0.9947 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Insulin Glulisine (traduction non officielle) : « La régulation du métabolisme du glucose est l'activité principale des insulines et des analogues de l'insuline, y compris l'insuline glulisine. Les insulines diminuent la glycémie en stimulant la captation périphérique du glucose par les muscles squelettiques et le tissu adipeux, et en inhibant la production hépatique de glucose. » Texte original en anglais : "Regulation of glucose metabolism is the primary activity of insulins and insulin analogs, including insulin glulisine. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Apidra (insulin glulisine) prescribing information, sanofi-aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7af6a7a-8046-4fb4-9979-4ec4230b23aa), version du 2025-11-25 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques générales, l'insuline glulisine est un analogue de l'insuline humaine à action rapide : elle se lie au récepteur de l'insuline et abaisse la glycémie, avec un début d'action plus rapide et une durée plus courte que l'insuline humaine ordinaire.

Le diabète de type 1 est caractérisé par une carence en insuline. Le remplacement par une insuline prandiale est donc le fondement du traitement. L'indication prédite est ainsi une sous-catégorie directe de l'indication d'origine (diabète sucré), ce qui explique le score très élevé du modèle.

La disponibilité du produit constitue donc une contrainte pratique, et non une lacune de preuves.

---

## Preuves d'Essais Cliniques

Les 10 essais les plus pertinents sont présentés ci-dessous (sur 28 essais recensés). Les essais de phase 3 contrôlés et ceux jugés directement pertinents ont été privilégiés.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00115570](https://clinicaltrials.gov/study/NCT00115570) | Phase 3 | Terminé | 572 | Glulisine vs lispro chez l'enfant et l'adolescent atteints de diabète de type 1, sur 26 semaines (objectif : efficacité et sécurité comparables) |
| [NCT00290979](https://clinicaltrials.gov/study/NCT00290979) | Phase 3 | Terminé | 250 | Étude de non-infériorité vs lispro sur 28 semaines dans le diabète de type 1 (variation de l'HbA1c) |
| [NCT00467376](https://clinicaltrials.gov/study/NCT00467376) | Phase 3 | Terminé | 485 | Glulisine vs lispro sur 12 semaines, associées à la glargine, dans le diabète de type 1 ou 2 |
| [NCT00397553](https://clinicaltrials.gov/study/NCT00397553) | Phase 3 | Terminé | 104 | Efficacité et sécurité de la glulisine avec la glargine dans le diabète de type 1 (étude non randomisée) |
| [NCT00046150](https://clinicaltrials.gov/study/NCT00046150) | Phase 3 | Terminé | 59 | Sécurité de la glulisine vs insuline asparte en pompe (CSII) : occlusions de cathéter, HbA1c, hypoglycémies |
| [NCT07070752](https://clinicaltrials.gov/study/NCT07070752) | Phase 3 | Terminé | 224 | Non-infériorité immunogénique de GP40321 vs Apidra SoloStar dans le diabète de type 1 |
| [NCT00607087](https://clinicaltrials.gov/study/NCT00607087) | Phase 4 | Terminé | 289 | Glulisine vs asparte et lispro en pompe : hyperglycémies inexpliquées et occlusions de cathéter |
| [NCT01621776](https://clinicaltrials.gov/study/NCT01621776) | Non applicable | Terminé | 107 | Comparaison randomisée glulisine vs lispro sur l'hyperglycémie postprandiale en conditions réelles |
| [NCT01204593](https://clinicaltrials.gov/study/NCT01204593) | Phase 4 | Terminé | 206 | Schéma basal-bolus glargine + glulisine dans le diabète de type 1 préalablement non contrôlé (variation de l'HbA1c à 24 semaines) |
| [NCT00964574](https://clinicaltrials.gov/study/NCT00964574) | Phase 4 | Terminé | 68 | Efficacité et sécurité de la glulisine avec la glargine dans le diabète de type 1 (étude non randomisée) |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [16308840](https://pubmed.ncbi.nlm.nih.gov/16308840/) | 2005 | ECR | Horm Metab Res | Glulisine vs lispro chez l'adulte atteint de diabète de type 1 (683 patients randomisés) : étude multicentrique, ouverte, en groupes parallèles |
| [19614947](https://pubmed.ncbi.nlm.nih.gov/19614947/) | 2009 | Essai clinique | Diabetes Obes Metab | Efficacité et sécurité de la glulisine vs lispro chez des patients japonais atteints de diabète de type 1, avec glargine en insuline basale |
| [35933650](https://pubmed.ncbi.nlm.nih.gov/35933650/) | 2022 | Étude clinique | Acta Diabetol | Comparaison glulisine, lispro et asparte en pompe dans le diabète de type 1 (HbA1c, glycémie à jeun, hypoglycémies, acidocétose) |
| [28544684](https://pubmed.ncbi.nlm.nih.gov/28544684/) | 2017 | Étude clinique | Pediatr Int | Glulisine en perfusion sous-cutanée continue chez 20 enfants : amélioration des glycémies postprandiales après 1 an |
| [20150026](https://pubmed.ncbi.nlm.nih.gov/20150026/) | 2010 | Revue | Endocr Pract | Analogues d'insuline rapides vs insuline humaine ordinaire en schéma basal-bolus dans le diabète de type 1 |
| [23243636](https://pubmed.ncbi.nlm.nih.gov/23243636/) | 2012 | Revue | Drugs Today | Analogues de l'insuline dans le diabète de type 1 de l'enfant et de l'adolescent |
| [19496630](https://pubmed.ncbi.nlm.nih.gov/19496630/) | 2009 | Revue | Drugs | Revue de l'usage de la glulisine : efficacité comparable au lispro, non-infériorité vis-à-vis d'autres insulines rapides |
| [16706558](https://pubmed.ncbi.nlm.nih.gov/16706558/) | 2006 | Revue | Drugs | Début d'action plus rapide que l'insuline humaine ordinaire, contrôle glycémique similaire dans le diabète de type 1 |
| [18076215](https://pubmed.ncbi.nlm.nih.gov/18076215/) | 2008 | Pharmacocinétique | Clin Pharmacokinet | Pharmacocinétique et pharmacodynamie de la glulisine : absorption plus rapide et durée d'action plus courte |
| [25865292](https://pubmed.ncbi.nlm.nih.gov/25865292/) | 2016 | Revue | Diabetes Metab Res Rev | Perfusion sous-cutanée continue d'insuline : populations, sécurité, efficacité et pharmacoéconomie |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64684582 | APIDRA SOLOSTAR 100 unités/ml, solution injectable en stylo prérempli | Solution injectable | SANOFI AVENTIS (ALLEMAGNE) | Active |
| 62679768 | APIDRA 100 Unités/ml, solution injectable en cartouche | Solution injectable | SANOFI AVENTIS (ALLEMAGNE) | Active |
| 65554613 | APIDRA 100 Unités/ml, solution injectable en flacon | Solution injectable | SANOFI AVENTIS (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM du tableau ci-dessus sont détenues par SANOFI AVENTIS (Allemagne).

<!-- review:begin fr-lic-20261201s-insulin_glulisine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les trois AMM sont détenues par SANOFI AVENTIS (Allemagne). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-insulin_glulisine-1 -->

---

<!-- review:begin fr-lsmpc-20261225-insulin_glulisine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de APIDRA 100 Unités/ml, solution injectable en cartouche (code CIS 62679768), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement du diabète de l’adulte, l’adolescent et l’enfant à partir de 6 ans nécessitant un traitement par insuline.

Source : [APIDRA 100 Unités/ml, solution injectable en cartouche — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/apidra-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62679768 ; date d'AMM : 2004-09-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-insulin_glulisine-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 353 interactions sont recensées. Parmi les exemples les plus notables, de niveau modéré :
  - agents sympathomimétiques et bêta-agonistes (phényléphrine, épinéphrine, pseudoéphédrine, salbutamol, formotérol) ;
  - autres antidiabétiques (metformine, pioglitazone, alogliptine, albiglutide) ;
  - bêtabloquants (acébutolol), hydrochlorothiazide, acétazolamide, corticoïdes (hydrocortisone), œstrogènes (estradiol, éthinylestradiol), doxycycline, éthanol, alpélisib.

  Des interactions de niveau mineur concernent les corticoïdes topiques (hydrocortisone, alclométasone).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations, notamment pour le risque d'hypoglycémie.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais de phase 3 comparant la glulisine au lispro ou à l'asparte dans le diabète de type 1, ainsi que des ECR publiés, soutiennent l'efficacité et la sécurité (niveau L1). Il s'agit toutefois d'une confirmation d'indication existante, non d'un véritable repositionnement.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde, contre-indications) auprès de l'ANSM.
- Compléter les données sur le mécanisme d'action via DrugBank.
- Définir un plan de surveillance de l'hypoglycémie et des interactions médicamenteuses pertinentes.

<!-- review:begin fr-lic-20261106-insulin_glulisine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Compléter les données sur le mécanisme d'action via DrugBank. / Clarifier les raisons de l'annulation des AMM et la disponibilité réelle du produit en France. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-insulin_glulisine-1 -->

---

## Autres Indications Prédites (Information Complémentaire)

Les neuf autres indications prédites ne reposent sur aucun essai clinique ni publication. Elles sont à considérer comme de simples prédictions informatiques (**Hold**).

| Rang | Indication | Score TxGNN | Niveau de Preuve | Commentaire |
|------|------|------|------|------|
| 2 | Syndrome de dysfonctionnement répondant à la thiamine | 0,9947 | L5 | Probable proximité avec des nœuds liés au diabète |
| 4 | Syndrome de la personne raide classique | 0,9946 | L5 | Probable comorbidité auto-immune avec le diabète de type 1 (anticorps anti-GAD) |
| 5 | Syndrome du membre raide focal | 0,9946 | L5 | Même origine probable que le précédent |
| 6 | Ovarite auto-immune | 0,9937 | L5 | Association auto-immune avec le diabète de type 1 |
| 7 | Agénésie du pancréas | 0,9917 | L5 | Substitution insulinique plausible pour le diabète qui en résulte, sans donnée spécifique à la glulisine |
| 8 | Lipodystrophie localisée d'origine médicamenteuse | 0,9915 | L5 | L'insuline est une cause connue, non un traitement |
| 9 | Lipodystrophie centrifuge | 0,9911 | L5 | Aucune justification thérapeutique |
| 10 | Lipoatrophie localisée induite par la pression | 0,9910 | L5 | L'insuline peut provoquer la lipoatrophie, non la traiter |

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Clarifier les raisons de l'annulation des AMM et la disponibilité réelle du produit en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Apidra (insulin glulisine) prescribing information, sanofi-aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7af6a7a-8046-4fb4-9979-4ec4230b23aa) |
| 2026-12-01 | « les trois AMM » → les AMM du tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de APIDRA 100 Unités/ml, solution injectable en cartouche est citée | Section sourcée ajoutée | [APIDRA 100 Unités/ml, solution injectable en cartouche — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/apidra-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

