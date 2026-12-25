---
layout: default
title: Dienogest
parent: Prédiction du modèle uniquement (L5)
nav_order: 238
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Dienogest : nouvelle indication prédite, Aménorrhée (niveau de preuve L5). Indication d'origine : Non renseignée dans les AMM françaises (texte d'indication vide)"
monitor_inn: "dienogest"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest : De l'endométriose à l'aménorrhée (prédiction à interpréter avec prudence)
{: .text-alpha }

## Résumé en une phrase

La dienogest est un progestatif de synthèse (dérivé de la 19-nortestostérone), utilisé dans le traitement de l'endométriose. Le modèle TxGNN la prédit comme potentiellement efficace pour l'**aménorrhée**, mais cette prédiction semble refléter un effet pharmacologique connu du médicament plutôt qu'un bénéfice thérapeutique réel. Les données compilées pour ce rapport font état de **0 essai clinique** et de **7 publications** (dont une seule revue systématique), aucune ne démontrant un bénéfice dans cette indication.

---

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les AMM françaises (texte d'indication vide) ; usage connu : endométriose |
| Nouvelle indication prédite | Aménorrhée |
| Score de prédiction TxGNN | 0,9971 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 11 sur 11) |
| Nombre d'AMM | 11 (valides : 11) |
| Décision recommandée | Hold |

---

## Pourquoi cette prédiction est-elle raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Dienogest est (traduction non officielle) : « Inconnu ». Texte original en anglais : "Unknown" ([ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, la dienogest est un progestatif de type 19-nortestostérone, doté d'une forte activité progestative et antiovulatoire et d'un effet antiandrogénique léger. Elle freine la production ovarienne d'estradiol et induit une décidualisation puis une atrophie de l'endomètre.

L'aménorrhée est un effet pharmacologique bien connu de ce traitement dans l'endométriose : c'est un résultat attendu sur le profil de saignements, voire un effet indésirable, et non la preuve d'un bénéfice contre l'aménorrhée en tant que maladie. L'aménorrhée hypo-œstrogénique pourrait même être aggravée par la suppression hormonale.

Le score élevé du modèle TxGNN (apprentissage profond) peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Cette prédiction doit être considérée comme une question de recherche, non comme une piste de repositionnement validée.

---

## Preuves d'essais cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la littérature

Les publications ci-dessous concernent surtout l'endométriose et la sécurité de la dienogest ; aucune ne démontre un bénéfice dans l'aménorrhée.

| PMID | Année | Type | Revue | Résultats principaux |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | Revue systématique / méta-analyse bayésienne | BMC Pharmacol Toxicol | Synthèse des événements indésirables de la dienogest et de leur prévalence chez les patientes atteintes d'endométriose ou d'adénomyose |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Revue | Rev Endocr Metab Disord | Bases endocrines des traitements hormonaux de l'endométriose (dépendance aux œstrogènes, résistance à la progestérone) |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | Étude clinique/pharmacodynamique | Eur J Contracept Reprod Health Care | Taux d'inhibition et indice de transformation élevés de la dienogest 2 mg, en faveur de son usage dans l'endométriose |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | Étude de cohorte rétrospective | Reprod Sci | Efficacité et sécurité d'un usage prolongé (>12 mois) chez 514 femmes avec endométriome ovarien |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Revue (indirecte) | J Pediatr Adolesc Gynecol | Visualisation avancée des anomalies müllériennes pour le diagnostic et la planification chirurgicale |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | Rapport de cas | Medicine | Tumeur de la granulosa de l'ovaire chez une patiente atteinte du syndrome des ovaires polykystiques |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | Rapport de cas | JCEM Case Reports | Hyperparathyroïdie primaire démasquée après modification de la dynamique œstrogénique sous dienogest |

---

## Informations de marché en France

Le médicament est commercialisé en France : voir l'Aperçu rapide et le tableau des informations de marché pour le statut des AMM. Les textes d'indication ne sont pas renseignés.

<!-- review:begin fr-lic-20261124-dienogest-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « 10 AMM valides sur 10. » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-dienogest-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63308748 | VISANNE 2 mg, comprimé | Comprimé | BAYER HEALTHCARE | Active |
| 62271624 | ENDOVELA 2 mg, comprimé | Comprimé | EXELTIS HEALTHCARE (ESPAGNE) | Active |
| 69875342 | DIENOGEST LABORATOIRES MAJORELLE 2 mg, comprimé | Comprimé | LABORATOIRES MAJORELLE | Active |
| 66165262 | ERYNJA 2 mg, comprimé | Comprimé | THERAMEX IRELAND (IRLANDE) | Active |
| 69497597 | SAWIS 2 mg, comprimé | Comprimé | DIFARMED (ESPAGNE) | Active |
| 69304991 | SAWIS 2 mg, comprimé | Comprimé | GEDEON RICHTER | Active |
| 66987336 | DIMETRUM 2 mg, comprimé | Comprimé | BESINS HEALTHCARE FRANCE | Active |
| 66942259 | MISOLFA 2 mg/0,03 mg, comprimé pelliculé | Comprimé pelliculé | LABORATOIRE CCD | Active |
| 64091062 | OEDIEN 2 mg/0,03 mg, comprimé pelliculé | Comprimé pelliculé et comprimé pelliculé | LABORATOIRES BAILLEUL (LUXEMBOURG) | Active |
| 67361246 | QLAIRA, comprimé pelliculé | Comprimé(s) | BAYER HEALTHCARE | Active |
| 66399945 | JEZTIQ 2 mg/0,02 mg, comprimé à libération prolongée | Comprimé à libération prolongée et comprimé pelliculé | EXELTIS SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-dienogest-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ENDOVELA 2 mg, comprimé (code CIS 62271624), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement de l’endométriose.

Source : [ENDOVELA 2 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62271624/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62271624 ; date d'AMM : 2020-01-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dienogest-1 -->

## Considérations de sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie du graphe, et non texte de notice) : hypertension, épilepsie, troubles anxieux, porphyries, maladies rénales, hépatiques et de la vésicule biliaire, hypothyroïdie, lupus érythémateux systémique, asthme, diabète (dont acidocétose), hypertriglycéridémie, hypercalcémie et troubles du métabolisme phosphocalcique, carcinome mammaire féminin, thrombophlébite.
- **Interactions médicamenteuses** : 37 interactions recensées, dont plusieurs de niveau majeur : sugammadex, griséofulvine, bexarotène, brigatinib, dabrafénib, encorafénib. D'autres sont de niveau modéré (par ex. linaclotide, métréleptine, prucalopride, miltéfosine, adalimumab, anakinra, cladribine) ou mineur (éthanol).
- **Signal de cas rapporté** : un rapport de cas décrit une hyperparathyroïdie primaire démasquée sous dienogest (lien causal non établi).

Veuillez consulter la notice pour les mises en garde et contre-indications officielles, qui n'ont pas pu être obtenues.

---

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- La prédiction repose sur un effet pharmacologique connu (induction d'aménorrhée) et non sur un bénéfice thérapeutique ; il n'existe aucun essai clinique ni publication démontrant un intérêt dans cette indication (niveau L4).
- Les données de sécurité officielles manquent ; le statut des AMM françaises figure dans l'Aperçu rapide.

<!-- review:begin fr-lic-20261124-dienogest-2 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « les 10 AMM françaises sont toutes valides. » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-dienogest-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir les mises en garde et contre-indications de la notice ANSM (bloquant pour le criblage de sécurité).
- Obtenir les données détaillées sur le mécanisme d'action.
- Clarifier si l'« aménorrhée » visée relève d'un bénéfice recherché (par ex. contrôle des saignements) ou d'un simple effet pharmacologique ; sinon, abandonner cette piste.
- Les autres indications prédites (insuffisance ovarienne primaire, maladie fibrokystique du sein, etc.) sont de niveau L4-L5 et sans lien mécanistique convaincant ; seule la maladie fibrokystique du sein dispose d'une publication indirecte (étude pilote de 2009), insuffisante pour justifier une progression.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ENDOVELA 2 mg, comprimé est citée | Section sourcée ajoutée | [ENDOVELA 2 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62271624/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

