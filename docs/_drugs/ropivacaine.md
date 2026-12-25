---
layout: default
title: Ropivacaine
parent: Preuves modérées (L3-L4)
nav_order: 680
evidence_level: L3
indication_count: 4
last_modified_at: 2026-12-25
description: "Ropivacaine : nouvelle indication prédite, Migraine (migraine disorder) (niveau de preuve L3). Indication d'origine : Non disponible (le texte de l'indication de l'AMM est vide)"
monitor_inn: "ropivacaine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "nephrogenic syndrome of inappropriate antidiuresis", "dysthymic disorder"]
---

# Ropivacaine
{: .fs-9 }

Niveau de preuve: **L3** | Indications prédites: **4** 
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

## Ropivacaïne : De l'anesthésie locale à la migraine
{: .text-alpha }

## Résumé en Une Phrase

La ropivacaïne est un anesthésique local de type amide à action prolongée, commercialisé en France notamment sous le nom NAROPEINE (solution injectable).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **migraine (migraine disorder)**,
avec **2 essais cliniques** et **3 publications** soutenant actuellement cette direction. Ces preuves restent limitées : petits effectifs, études observationnelles, et rien ne confirme que la ropivacaïne soit toujours l'agent étudié.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non disponible (le texte de l'indication de l'AMM est vide) |
| Nouvelle Indication Prédite | Migraine (migraine disorder) |
| Score de Prédiction TxGNN | 0,9965 |
| Niveau de Preuve | L3 |
| Statut de Marché en France | Commercialisé (autorisations valides : 13 sur 16) |
| Nombre d'AMM | 16 (valides : 13) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ropivacaine (traduction non officielle) : « La ropivacaïne appartient à la classe des anesthésiques locaux de type amino-amide et est fournie sous forme d'énantiomère S-(-) pur. Les anesthésiques locaux bloquent la génération et la conduction de l'influx nerveux, probablement en augmentant le seuil d'excitation électrique du nerf, en ralentissant la propagation de l'influx nerveux et en réduisant la vitesse de montée du potentiel d'action. » Texte original en anglais : "Ropivacaine is a member of the amino amide class of local anesthetics and is supplied as the pure S-(-)-enantiomer. Local anesthetics block the generation and the conduction of nerve impulses, presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential." ([DailyMed: Naropin (ropivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb6583ff-cde4-4280-aa5b-0bea2b844792), version du 2026-07-17 ; consulté le 2026-11-19). Sur la base des informations pharmacologiques connues, la ropivacaïne est un anesthésique local de type amide à action prolongée qui bloque les canaux sodiques voltage-dépendants. Son usage d'origine concerne l'anesthésie et l'analgésie locorégionales, mais l'indication officielle n'est pas renseignée.

Sur le plan mécanistique, bloquer la transmission nociceptive au niveau du ganglion sphénopalatin, du ganglion stellaire, du nerf grand occipital ou de points gâchettes cervicaux et crâniens pourrait réduire les afférences périphériques et la sensibilisation trigémino-vasculaire impliquées dans la migraine. Ce mécanisme est plausible, mais il n'est pas validé directement par les données disponibles.

Les autres prédictions (migraine avec aura du tronc cérébral, syndrome néphrogénique d'antidiurèse inappropriée, dysthymie) sont nettement moins étayées. Le score de la première provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées à la migraine, et non une preuve biologique. Pour le syndrome néphrogénique, aucun lien mécanistique plausible n'a été identifié et le score élevé, produit par le modèle TxGNN (apprentissage profond), peut refléter des similarités apprises entre maladies apparentées, et non une preuve biologique. Pour la dysthymie, tout lien serait spéculatif. Aucune de ces trois prédictions n'a d'essai ni de publication.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT03666663](https://clinicaltrials.gov/study/NCT03666663) | Phase 4 | Terminé | 10 | Essai randomisé, en double aveugle, contrôlé par placebo : blocs du ganglion sphénopalatin avec anesthésiques nasaux pour la prévention de la migraine chez l'adulte. Effectif très faible (étude sous-dimensionnée) ; l'utilisation de la ropivacaïne est déduite de la recherche. |
| [NCT00680823](https://clinicaltrials.gov/study/NCT00680823) | N/A | Terminé | 150 | Injection intramusculaire paraspinale de ropivacaïne pour les céphalées en urgences pédiatriques. Population de céphalées possiblement non limitée à la migraine ; plan d'étude non vérifiable. |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [17244105](https://pubmed.ncbi.nlm.nih.gov/17244105/) | 2007 | Cohorte | Pain Medicine | Efficacité de l'inactivation de points gâchettes par ropivacaïne en prophylaxie de la migraine sévère, sur 12 semaines |
| [35331152](https://pubmed.ncbi.nlm.nih.gov/35331152/) | 2022 | Cohorte (observationnelle) | BMC Anesthesiology | Bloc du ganglion stellaire échoguidé en temps réel pour soulager la douleur migraineuse et améliorer la qualité de vie |
| [24284858](https://pubmed.ncbi.nlm.nih.gov/24284858/) | 2013 | Série de cas | Pain Physician | Révision de la technique de bloc transnasal topique du ganglion sphénopalatin pour céphalées et douleurs faciales |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63602269 | NAROPEINE 7,5 mg/ml, solution injectable en ampoule | Solution injectable | SANDOZ | Active |
| 60105568 | ROPIVACAINE ALTAN 10 mg/mL, solution injectable | Solution injectable | ALTAN PHARMACEUTICALS (ESPAGNE) | Active |
| 60914235 | ROPIVACAINE NORIDEM 5 mg/mL, solution injectable | Solution injectable | NORIDEM | Active |
| 61118586 | ROPIVACAINE ALTAN 2 mg/mL, solution injectable | Solution injectable | ALTAN PHARMACEUTICALS (ESPAGNE) | Active |
| 61146240 | ROPIVACAINE NORIDEM 10 mg/mL, solution injectable | Solution injectable | NORIDEM | Active |
| 62856446 | ROPIVACAINE NORIDEM 7,5 mg/mL, solution injectable | Solution injectable | NORIDEM | Active |
| 63999931 | ROPIVACAINE ALTAN 7,5 mg/mL, solution injectable | Solution injectable | ALTAN PHARMACEUTICALS (ESPAGNE) | Active |
| 64576012 | ROPIVACAINE ALTAN 2 mg/mL, solution pour perfusion | Solution pour perfusion | ALTAN PHARMACEUTICALS (ESPAGNE) | Active |
| 65025364 | ROPIVACAINE NORIDEM 2 mg/mL, solution pour perfusion | Solution pour perfusion | NORIDEM | Active |
| 66104277 | ROPIVACAINE B.BRAUN 2 mg/ml, solution injectable/pour perfusion | Solution injectable ou pour perfusion | B BRAUN MELSUNGEN | Active |
| 67245028 | NAROPEINE 10 mg/ml, solution injectable en ampoule | Solution injectable | SANDOZ | Active |
| 67582006 | ROPIVACAINE NORIDEM 2 mg/mL, solution injectable | Solution injectable | NORIDEM | Active |
| 68674482 | ROPIVACAINE B BRAUN 7,5 mg/ml, solution injectable en ampoule | Solution injectable | B BRAUN MELSUNGEN | Active |
| 66101975 | NAROPEINE 5 mg/ml, solution injectable | Solution injectable | ASPEN PHARMA TRADING (IRLANDE) | Abrogée |
| 66370559 | NAROPEINE 2 mg/ml, solution injectable en poche | Solution injectable | ASPEN PHARMA TRADING (IRLANDE) | Abrogée |
| 67480631 | NAROPEINE 2 mg/ml, solution injectable en ampoule | Solution injectable | ASPEN PHARMA TRADING (IRLANDE) | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-ropivacaine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ROPIVACAINE NORIDEM 5 mg/mL, solution injectable (code CIS 60914235), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ROPIVACAINE NORIDEM 5 mg/mL, solution injectable est indiqué chez l’adulte :
> · en administration rachidienne (intrathécale) pour anesthésie chirurgicale.
> Chez les nourrissons à partir de 1 an et les enfants jusqu’à 12 ans inclus pour la prise en charge de la douleur aiguë (per et post opératoire) :
> · Bloc nerveux périphérique unique.

Source : [ROPIVACAINE NORIDEM 5 mg/mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60914235/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60914235 ; date d'AMM : 2019-04-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ropivacaine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : bronchopneumopathie chronique obstructive, insuffisance respiratoire, cœur pulmonaire, asthme, maladies cardiovasculaires et cardiaques, maladie rénale, maladie hépatique, maladies des voies biliaires et ictère obstructif, myasthénie grave et maladies de la jonction neuromusculaire, déficit en butyrylcholinestérase, iléus paralytique, occlusion intestinale, maladie inflammatoire de l'intestin, hyperplasie bénigne de la prostate, rétrécissement urétral, hypertension intracrânienne, troubles liés à l'usage de substances. Ces éléments sont indicatifs et doivent être confirmés par la notice.
- **Interactions médicamenteuses** : 64 interactions recensées. Parmi celles listées, les interactions de niveau **modéré** concernent l'acide obéticholique, la morphine (liposomale), le déférasirox et le fostamatinib. Les autres sont mineures (aprépitant, cimétidine, clarithromycine, miconazole, clotrimazole, caféine, cobicistat, hyaluronidase, ticagrélor) ou de niveau non classé (oméprazole, atropine, triamcinolone, simvastatine, épinéphrine, iohexol, héparine).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves se limitent à des études observationnelles et à deux petits essais de pertinence moyenne (niveau L3). Aucun essai de phase 3 n'étaye la migraine.

<!-- review:begin fr-lic-20261106-ropivacaine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Aucun essai de phase 3 n'étaye la migraine. De plus, la seule AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque le passage au criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ropivacaine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde et contre-indications), lacune bloquante
- Compléter les données sur le mécanisme d'action (par exemple via DrugBank)
- Confirmer l'agent réellement utilisé dans les essais NCT03666663 et NCT00680823
- Obtenir des essais randomisés contrôlés de plus grande taille pour la migraine (blocs nerveux ou injections de points gâchettes)
- Définir la voie d'administration et la formulation adaptées, la compatibilité étant à ce stade non évaluée
- Les trois autres indications prédites restent au niveau L5 (Hold) et ne justifient pas d'investigation à ce stade

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la seule AMM française est annulée et les données de sécurité de la notice sont absentes, ce qui bloque le passage au criblage de s » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Naropin (ropivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb6583ff-cde4-4280-aa5b-0bea2b844792) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ROPIVACAINE NORIDEM 5 mg/mL, solution injectable est citée | Section sourcée ajoutée | [ROPIVACAINE NORIDEM 5 mg/mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60914235/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

