---
layout: default
title: Cefuroxime
parent: Prédiction du modèle uniquement (L5)
nav_order: 151
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "cefuroxime"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "Peptostreptococcus infectious disease", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
description: "Cefuroxime : nouvelle indication prédite, Hyperamylasemia (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Cefuroxime
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Cefuroxime: Hyperamylasemia
{: .text-alpha }

## Résumé en Une Phrase

La céfuroxime est une céphalosporine de deuxième génération, utilisée à l'origine contre diverses infections bactériennes (otite moyenne, pneumonie, méningite, gonorrhée, maladie de Lyme, etc.).
Le modèle TxGNN a placé en tête de liste l'**hyperamylasémie**, mais cette prédiction ne repose sur aucune preuve : c'est l'**infection urinaire**, première indication prédite appuyée par des données, qui est analysée en détail ci-dessous (**5 essais cliniques** et **20 publications**, sans essai de phase 3 démontrant l'efficacité de la céfuroxime).

> **Remarque importante :** la prédiction de rang 1 (hyperamylasémie, score 0,9976) n'est soutenue par aucun essai ni aucune publication, et aucun lien mécanistique plausible n'a été identifié. Pour que le rapport soit exploitable, l'analyse porte sur l'infection urinaire (rang 6), la première indication prédite qui dispose de preuves. Cette indication relève davantage d'une extension de l'usage antibactérien existant que d'un véritable repositionnement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hyperamylasemia |
| Score de Prédiction TxGNN | 0.9976 |
| Niveau de Preuve | L5 (infection urinaire) ; L5 (hyperamylasémie) |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cefuroxime (traduction non officielle) : « La céfuroxime est un agent bactéricide qui agit par inhibition de la synthèse de la paroi cellulaire bactérienne. La céfuroxime est active en présence de certaines bêta-lactamases, à la fois des pénicillinases et des céphalosporinases, de bactéries à Gram négatif et à Gram positif. » Texte original en anglais : "Cefuroxime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Cefuroxime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c), version du 2025-03-27 ; consulté le 2026-11-19). D'après les connaissances établies, la céfuroxime est une céphalosporine de deuxième génération, bactéricide, qui inhibe la synthèse de la paroi bactérienne. Son efficacité est reconnue dans les infections respiratoires, ORL et d'autres infections bactériennes.

Pour l'**infection urinaire**, le lien mécanistique est solide : la céfuroxime est active sur de nombreuses entérobactéries responsables d'infections urinaires et a été utilisée en clinique pour la pyélonéphrite. Il s'agit donc d'une confirmation ou d'une extension de l'usage antibactérien existant, et non d'un repositionnement au sens strict.

Pour la **prédiction de rang 1 (hyperamylasémie)** et la plupart des autres prédictions de tête (syndrome d'hyperviscosité polyclonale, analbuminémie congénitale, maladies hématologiques prémalignes, etc.), aucun lien plausible n'a été identifié. Deux autres prédictions (otite moyenne suppurée, infection à *Peptostreptococcus*) sont mécanistiquement plausibles mais reposent sur des preuves indirectes ; la première recoupe d'ailleurs l'indication d'origine.

## Preuves d'Essais Cliniques

(Infection urinaire)

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT04616352](https://clinicaltrials.gov/study/NCT04616352) | N/A (non interventionnel) | Terminé | 973 | Effet d'un traitement inapproprié par céfuroxime chez des adultes hospitalisés pour pyélonéphrite ; pertinence élevée (grade A) |
| [NCT01507974](https://clinicaltrials.gov/study/NCT01507974) | N/A | Terminé | 220 | Antibiothérapie préventive en post-partum chez des femmes enceintes avec infections urinaires récidivantes ; schéma non spécifique à la céfuroxime |
| [NCT05577273](https://clinicaltrials.gov/study/NCT05577273) | N/A | Inconnu | 1000 | Antibioprophylaxie lors du retrait de sonde urinaire ; antibiotique non confirmé comme étant la céfuroxime |
| [NCT02789579](https://clinicaltrials.gov/study/NCT02789579) | Phase 1 précoce | Inconnu | 150 | Prévention de l'infection urinaire par antibiotiques une semaine avant lithotritie mini-invasive ; rôle de la céfuroxime peu clair |
| [NCT02009098](https://clinicaltrials.gov/study/NCT02009098) | Phase 4 | Retiré | 0 | Prophylaxie des infections post-césarienne ; aucun patient inclus, donc aucune preuve |

## Preuves de la Littérature

(Infection urinaire ; sélection des publications les plus pertinentes)

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [2689345](https://pubmed.ncbi.nlm.nih.gov/2689345/) | 1989 | ECR | Infection | Comparaison randomisée aztréonam vs céfuroxime dans les infections urinaires hautes à Gram négatif |
| [41693075](https://pubmed.ncbi.nlm.nih.gov/41693075/) | 2026 | Revue systématique | Pharmacotherapy | β-lactamines orales dans les infections urinaires compliquées, comparées au TMP/SMX et aux fluoroquinolones |
| [38215770](https://pubmed.ncbi.nlm.nih.gov/38215770/) | 2024 | ECR | Lancet Infect Dis | Désescalade à partir des β-lactamines antipseudomonas dans les bactériémies à entérobactéries (non spécifique à la céfuroxime) |
| [8799689](https://pubmed.ncbi.nlm.nih.gov/8799689/) | 1996 | Revue | Drugs | Activité antibactérienne, pharmacocinétique et efficacité thérapeutique de la céfuroxime axétil |
| [18611587](https://pubmed.ncbi.nlm.nih.gov/18611587/) | 1994 | Revue | Int J Antimicrob Agents | Céfuroxime axétil : sensibilité des principaux pathogènes respiratoires |
| [6349019](https://pubmed.ncbi.nlm.nih.gov/6349019/) | 1983 | Revue | Ther Drug Monit | Activité antimicrobienne, pharmacologie et efficacité clinique de la céfuroxime |
| [6344037](https://pubmed.ncbi.nlm.nih.gov/6344037/) | 1983 | Revue | Pharmacotherapy | Mécanisme d'action, pharmacocinétique, effets indésirables et indications de la céfuroxime |
| [39005695](https://pubmed.ncbi.nlm.nih.gov/39005695/) | 2024 | Cohorte/microbiologie | Infect Dis Clin Microbiol | Micro-organismes des infections urinaires communautaires et facteurs de risque de BLSE |

Les autres publications retrouvées sont surtout des études de sensibilité ou de résistance (infections urinaires de l'enfant, entérocoques, etc.) ou portent sur d'autres antibiotiques, sans valeur démonstrative pour la céfuroxime.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63992335 | CEFUROXIME ZENTIVA 250 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 61068069 | ZINNAT 125 mg/5 ml ENFANTS ET NOURRISSONS, granulés pour suspension buvable en flacon | Granulés pour suspension buvable | SANDOZ | Active |
| 64731103 | CEFUROXIME SANDOZ 500 mg, comprimé enrobé | Comprimé enrobé | SANDOZ | Active |
| 67104586 | CEFUROXIME VIATRIS 250 mg, comprimé enrobé | Comprimé enrobé | VIATRIS SANTE | Active |
| 62818698 | CEFUROXIME CRISTERS 250 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 64744218 | CEFUROXIME VIATRIS 750 mg, poudre pour solution injectable (IV) et suspension injectable… | Poudre pour solution pour perfusion | VIATRIS SANTE | Active |
| 64292072 | ZINNAT 1,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | SANDOZ | Active |
| 65694469 | CEFUROXIME ARROW 250 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 69501597 | CEFUROXIME PANPHARMA 1,5 g, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PANPHARMA | Active |
| 67941295 | CEFUROXIME PANPHARMA 750 mg, poudre pour solution injectable (IM-IV) | Poudre pour solution injectable | PANPHARMA | Active |
| 66147392 | CEFUROXIME BIOGARAN 250 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 67082734 | CEFUROXIME ARROW 50 mg, poudre pour solution injectable | Poudre pour solution injectable | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 69166063 | CEFUROXIME BIOGARAN 500 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 63424838 | ZINNAT 125 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 66169467 | CEFUROXIME SANDOZ 250 mg, comprimé enrobé | Comprimé enrobé | SANDOZ | Active |
| 68297693 | CEFUROXIME ARROW 500 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 68943502 | ZINNAT 250 mg, poudre pour solution injectable (I.M., I.V.) | Poudre pour solution injectable | SANDOZ | Active |
| 62562672 | ZINNAT 750 mg, poudre pour solution injectable (I.M., I.V.) | Poudre pour solution injectable | SANDOZ | Active |
| 69634836 | ZINNAT 250 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 60378168 | APROKAM 50 mg, poudre pour solution injectable | Poudre pour solution injectable | THEA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cefuroxime-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de APROKAM 50 mg, poudre pour solution injectable (code CIS 60378168), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Antibioprophylaxie des endophtalmies post-opératoires après une chirurgie de la cataracte (voir rubrique 5.1).
> Il convient de tenir compte des recommandations officielles concernant l'utilisation appropriée des antibactériens, incluant celles sur l’antibioprophylaxie en chirurgie oculaire.

Source : [APROKAM 50 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60378168/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60378168 ; date d'AMM : 2012-09-26 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cefuroxime-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie rénale, pyourètre, maladie hépatique, maladie de la vésicule biliaire, troubles de la coagulation, colite à *Clostridium difficile*, entérocolite nécrosante périnatale, déficit congénital en prothrombine.
- **Interactions médicamenteuses** : 143 interactions recensées. Les 20 premières sont de niveau modéré et concernent surtout :
  - les antiacides et les médicaments réduisant l'acidité gastrique (famotidine, ranitidine, cimétidine, nizatidine, oméprazole, ésoméprazole, lansoprazole, dexlansoprazole, pantoprazole, rabéprazole, hydroxyde d'aluminium, carbonate de calcium, sels de magnésium, magaldrate) ;
  - les aminosides (kanamycine, néomycine) ;
  - le balsalazide.

Les mises en garde et contre-indications issues de la notice officielle ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction de rang 1 (hyperamylasémie) et la plupart des prédictions de tête n'ont aucun support clinique ni mécanistique (niveau L5).

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications), car l'absence de ces données bloque le passage à l'étape de criblage de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Vérifier la pertinence réelle de l'indication infection urinaire par rapport aux indications déjà approuvées et à la disponibilité de produits commercialisés.
- Si l'infection urinaire est retenue, rechercher des essais comparatifs spécifiques à la céfuroxime et examiner les profils de résistance actuels.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de APROKAM 50 mg, poudre pour solution injectable est citée | Section sourcée ajoutée | [APROKAM 50 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60378168/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

