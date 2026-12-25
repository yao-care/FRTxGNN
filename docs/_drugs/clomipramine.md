---
layout: default
title: Clomipramine
parent: Preuves élevées (L1-L2)
nav_order: 186
evidence_level: L1
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "CLOMIPRAMINE"
predicted_indications: ["anxiety disorder", "benign paroxysmal torticollis of infancy", "histrionic personality disorder (disease)", "schizoid personality disorder", "paranoid personality disorder", "schizotypal personality disorder", "agoraphobia", "attention deficit-hyperactivity disorder"]
description: "Clomipramine : nouvelle indication prédite, Trouble anxieux (anxiety disorder) (niveau de preuve L1). En France, AMM dans la BDPM : 10 (valides : 9)"
---

# Clomipramine
{: .fs-9 }

Niveau de preuve: **L1** | Indications prédites: **8** 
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

## Clomipramine: Trouble anxieux (anxiety disorder)
{: .text-alpha }

## Resume en Une Phrase

Clomipramine est un antidepresseur tricyclique, initialement utilise pour le traitement du trouble obsessionnel compulsif (TOC).
Le modele TxGNN predit qu'il pourrait etre efficace pour le **trouble anxieux** (en pratique, surtout le trouble panique et l'agoraphobie),
avec **8 essais cliniques** et **20 publications** retenus dans les donnees compilees pour cette indication. Ces essais portent presque exclusivement sur le TOC et non sur les troubles anxieux eux-memes.

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Predite | Trouble anxieux (anxiety disorder) |
| Score de Prediction TxGNN | 0.9993 |
| Niveau de Preuve | L1 (selon l'evaluation des donnees compilees ; a nuancer, voir ci-dessous) |
| Statut de Marché en France | Commercialisé (autorisations valides : 9 sur 10) |
| Nombre d'AMM | 10 (valides : 9) |
| Decision Recommandee | Proceed with Guardrails |

**Nuance sur le niveau de preuve :** le niveau L1 est attribue dans les donnees compilees, mais les essais listes sont majoritairement centres sur le TOC, et la plupart ne sont pas des essais directs dans les troubles anxieux. Le soutien le plus solide provient de meta-analyses et de recommandations portant sur le trouble panique. Une lecture prudente situerait la preuve directe entre L2 et L3.

## Pourquoi Cette Prediction est-elle Raisonnable ?

Actuellement, les donnees detaillees sur le mecanisme d'action ne sont pas disponibles dans les donnees compilees. Sur la base des informations connues, la clomipramine est un puissant inhibiteur de la recapture de la serotonine, avec une activite noradrenergique via son metabolite actif, la desmethylclomipramine. Son efficacite dans le TOC est etablie.

Le TOC a longtemps ete classe parmi les troubles anxieux, et il partage avec le trouble panique et l'agoraphobie des voies serotoninergiques et noradrenergiques. Le transfert du TOC vers les troubles anxieux est donc mecanistiquement plausible. Des reseaux de meta-analyses et les recommandations de la WFSBP placent la clomipramine parmi les agents efficaces dans le trouble panique.

Deux limites : les essais enregistres utilisent surtout la clomipramine comme comparateur ou comme base d'augmentation dans le TOC, et la tolerance (effets anticholinergiques, conduction cardiaque, seuil convulsif) la place derriere les ISRS.

Parmi les autres predictions, **l'agoraphobie** (niveau L2, etudes anciennes et de petite taille, dont un essai en medecine generale contre diazepam et des essais dans le trouble panique) et la **depression majeure** (niveau L1, meta-analyses) sont les mieux soutenues. Les predictions pour les troubles de la personnalite (histrionique, schizoide, paranoide, schizotypique) et la torticolis paroxystique benin du nourrisson ne reposent que sur le modele (L4-L5, decision Hold). Pour le TDAH, la question reste a l'etude (niveau L3).

## Preuves d'Essais Cliniques

| Numero d'Essai | Phase | Statut | Inscription | Resultats Principaux |
|---------|------|------|------|---------|
| [NCT00466609](https://clinicaltrials.gov/study/NCT00466609) | Phase 4 | Termine | 54 | Strategies d'augmentation dans le TOC non repondeur : fluoxetine seule, fluoxetine + quetiapine, fluoxetine + clomipramine |
| [NCT00004310](https://clinicaltrials.gov/study/NCT00004310) | Phase 2 | Inconnu | 76 | Clomipramine intraveineuse vs orale dans le TOC |
| [NCT00564564](https://clinicaltrials.gov/study/NCT00564564) | Phase 4 | Termine | 21 | Augmentation par quetiapine vs clomipramine des ISRS dans le TOC resistant |
| [NCT00074815](https://clinicaltrials.gov/study/NCT00074815) | Phase 3 | Termine | 124 | TCC associee a un inhibiteur de la recapture de la serotonine dans le TOC pediatrique (reponse partielle) |
| [NCT05737511](https://clinicaltrials.gov/study/NCT05737511) | Phase 4 | Pas encore en recrutement | 80 | Hydroxyzine vs traitement habituel dans le trouble panique (essai pilote) |
| [NCT01404871](https://clinicaltrials.gov/study/NCT01404871) | Non applicable | Termine | 26 | Prediction de la reponse clomipramine vs escitalopram dans le TOC |
| [NCT00254735](https://clinicaltrials.gov/study/NCT00254735) | Phase 3 | Termine | 44 | Augmentation par quetiapine dans le TOC severe (sur fond ISRS/clomipramine) |
| [NCT02374567](https://clinicaltrials.gov/study/NCT02374567) | Phase 3 | Termine prematurement | 407 | Pharmacovigilance en gerontopsychiatrie ; contexte de securite uniquement |

## Preuves de la Litterature

| PMID | Annee | Type | Revue | Resultats Principaux |
|------|-----|------|------|---------|
| [38014714](https://pubmed.ncbi.nlm.nih.gov/38014714/) | 2023 | Meta-analyse en reseau | Cochrane Database Syst Rev | Traitements pharmacologiques du trouble panique de l'adulte |
| [40788541](https://pubmed.ncbi.nlm.nih.gov/40788541/) | 2026 | Meta-analyse en reseau | Eur Arch Psychiatry Clin Neurosci | Efficacite et acceptabilite comparees des anxiolytiques |
| [40946318](https://pubmed.ncbi.nlm.nih.gov/40946318/) | 2026 | Revue systematique | Psychother Psychosom | Options therapeutiques dans les troubles anxieux resistants |
| [35900217](https://pubmed.ncbi.nlm.nih.gov/35900217/) | 2023 | Recommandations | World J Biol Psychiatry | Recommandations WFSBP pour l'anxiete, le TOC et le TSPT |
| [6373161](https://pubmed.ncbi.nlm.nih.gov/6373161/) | 1984 | ECR | Curr Med Res Opin | Clomipramine vs diazepam dans l'agoraphobie et la phobie sociale en medecine generale (33 patients analyses) |
| [22290995](https://pubmed.ncbi.nlm.nih.gov/22290995/) | 1993 | ECR | J Psychopharmacol | Effets psychomoteurs et cognitifs de la clomipramine, imipramine et placebo actif dans le trouble panique (54 patients) |
| [2651491](https://pubmed.ncbi.nlm.nih.gov/2651491/) | 1989 | Cohorte (essai ouvert) | J Clin Psychopharmacol | Clomipramine a faible dose : arret complet des attaques de panique chez 13 patients sur 17 |
| [11277602](https://pubmed.ncbi.nlm.nih.gov/11277602/) | 2001 | Etude de recherche de dose | J Psychopharmacol | Remission complete chez 70,3 % des 81 patients ; aucune rechute pendant l'entretien |
| [9585709](https://pubmed.ncbi.nlm.nih.gov/9585709/) | 1998 | Essai controle | Am J Psychiatry | Exercice aerobie, clomipramine et placebo dans le trouble panique |
| [18849910](https://pubmed.ncbi.nlm.nih.gov/18849910/) | 2008 | Revue | CNS Spectrums | Traitement medical du TOC et de l'anxiete ; clomipramine efficace mais plus d'effets indesirables |

## Informations de Marche en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69281119 | ANAFRANIL 25 mg/2 ml, solution injectable | Solution injectable | ALFASIGMA FRANCE | Active |
| 69273510 | ANAFRANIL 10 mg, comprimé enrobé | Comprimé enrobé | ALFASIGMA FRANCE | Active |
| 61426025 | ANAFRANIL 75 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ALFASIGMA FRANCE | Active |
| 60528874 | CLOMIPRAMINE SANDOZ 75 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 60887980 | CLOMIPRAMINE SANDOZ 10 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 61649829 | CLOMIPRAMINE SANDOZ 25 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 63066063 | CLOMIPRAMINE VIATRIS 75 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | VIATRIS SANTE | Active |
| 68837972 | CLOMIPRAMINE VIATRIS 25 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 69235342 | ANAFRANIL 25 mg, comprimé enrobé | Comprimé enrobé | ALFASIGMA FRANCE | Active |
| 68990612 | CLOMIPRAMINE (CHLORHYDRATE) MYLAN 10 mg, comprimé pelliculé | Comprimé pelliculé | MYLAN SAS | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-clomipramine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CLOMIPRAMINE SANDOZ 75 mg, comprimé pelliculé sécable (code CIS 60528874), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · épisodes dépressifs majeurs (c'est-à-dire caractérisés),
> · troubles obsessionnels compulsifs,
> · prévention des attaques de panique avec ou sans agoraphobie,
> · certains états dépressifs apparaissant lors des schizophrénies, en association avec un traitement neuroleptique,

Source : [CLOMIPRAMINE SANDOZ 75 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60528874/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60528874 ; date d'AMM : 2003-04-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-clomipramine-1 -->

## Considerations de Securite

Les informations de la notice (mises en garde, contre-indications) ne sont pas disponibles dans les donnees compilees. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : epilepsie, trouble bipolaire de type maniaque, maladie hepatique, maladie de la vesicule biliaire, abus ou dependance a des substances, hyperthermie maligne, phaeochromocytome, paragangliome sympathique, cancers (duodenum, intestin grele, coeur, surrenale), neuroblastome, glaucome, hyperthyroidie (maladie de Basedow, thyreotoxicose).
- **Interactions medicamenteuses** : 100 interactions recensees. Interactions majeures notamment avec l'epinephrine, le bupropion, la lorcaserine, le citrate de potassium et le cisapride. Interactions moderees avec, entre autres, la famotidine, la cimetidine, la clarithromycine, la morphine, l'acide acetylsalicylique, ainsi que des anticholinergiques (atropine, hyoscyamine, glycopyrronium, clidinium) et le lopéramide.
- **Points de vigilance rapportes dans la litterature** : effets anticholinergiques, effets cardiaques, abaissement du seuil convulsif, dysfonction sexuelle, rare toxicite hematologique (pancytopenie), toxicite en cas de surdosage et risque suicidaire chez les sujets jeunes. Une initiation a faible dose et une titration lente sont recommandees en raison de l'agitation initiale.

## Conclusion et Prochaines Etapes

**Decision : Proceed with Guardrails**

**Justification :**
- Les meta-analyses et recommandations dans le trouble panique, ainsi que plusieurs etudes cliniques anciennes dans le trouble panique et l'agoraphobie, soutiennent un benefice plausible. Toutefois, les essais enregistres sont centres sur le TOC. Le niveau L1 est donc a interpreter avec prudence.

<!-- review:begin fr-lic-20261106-clomipramine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Toutefois, les essais enregistres sont centres sur le TOC, et les AMM francaises sont toutes annulees. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-clomipramine-1 -->

**Pour avancer, les elements suivants sont necessaires :**
- Les mises en garde et contre-indications officielles de la notice ANSM (lacune bloquante pour le criblage de securite)
- Les donnees detaillees sur le mecanisme d'action (DrugBank)
- Des essais controles contemporains de la clomipramine dans les troubles anxieux (trouble panique), versus ISRS
- Verification du statut reglementaire en France
- Un plan de surveillance cardiaque, hematologique et du risque suicidaire, avec precaution pour les patients presentant les contre-indications listees

<!-- review:begin fr-lic-20261106-clomipramine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Verification du statut reglementaire en France, toutes les AMM etant annulees, y compris la voie d'acces possible » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-clomipramine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et les AMM francaises sont toutes annulees » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « toutes les AMM etant annulees, y compris la voie d'acces possible » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CLOMIPRAMINE SANDOZ 75 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [CLOMIPRAMINE SANDOZ 75 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60528874/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

