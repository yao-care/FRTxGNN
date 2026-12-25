---
layout: default
title: Potassium
parent: Preuves élevées (L1-L2)
nav_order: 618
evidence_level: L1
indication_count: 5
last_modified_at: 2026-12-25
description: "Potassium : nouvelle indication prédite, Trouble hypertensif (hypertension artérielle) (niveau de preuve L1). Indication d'origine : Non renseignée dans les données d'AMM"
monitor_inn: "POTASSIUM"
predicted_indications: ["hypertensive disorder", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "malignant renovascular hypertension"]
---

# Potassium
{: .fs-9 }

Niveau de preuve: **L1** | Indications prédites: **5** 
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

## Potassium : D'un usage électrolytique sans indication renseignée au Trouble hypertensif (hypertension artérielle)
{: .text-alpha }

## Résumé en Une Phrase

Le potassium est un électrolyte essentiel utilisé en France sous de nombreuses formes (solutés de perfusion, sirops, comprimés), mais les données compilées pour ce rapport ne mentionnent aucune indication d'origine renseignée.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypertension artérielle (trouble hypertensif)**,
avec **23 essais cliniques** (dont seulement 2 testent directement le potassium comme agent actif en Phase 3) et **20 publications** associés, dont plusieurs méta-analyses d'essais randomisés.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM |
| Nouvelle Indication Prédite | Trouble hypertensif (hypertension artérielle) |
| Score de Prédiction TxGNN | 0,9916 |
| Niveau de Preuve | L1 (selon l'évaluation fournie ; voir réserve ci-dessous) |
| Statut de Marché en France | Commercialisé (autorisations valides : 19 sur 19) |
| Nombre d'AMM | 19 (valides : 19) |
| Décision Recommandée | Proceed with Guardrails |

> **Réserve sur le niveau de preuve :** le niveau L1 repose sur la présence d'essais de Phase 3 et de méta-analyses. Or, la plupart des essais de Phase 3 recensés concernent le losartan potassique, dans lequel le potassium n'est qu'un contre-ion. Seuls deux essais de Phase 3 (NCT00000509 et NCT03809884) testent réellement le potassium. L'un n'a pas d'effectif communiqué et l'autre ne comprend que 7 participants. Le niveau de preuve réel est donc plus proche de L3 (méta-analyses et revues) que d'un L1 strict.

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Potassium (traduction non officielle) : « L'ion potassium (K + ) est le principal cation intracellulaire de la plupart des tissus de l'organisme. Les ions potassium participent à un certain nombre de processus physiologiques essentiels, notamment le maintien de la tonicité intracellulaire, la transmission de l'influx nerveux, la contraction des muscles cardiaque, squelettiques et lisses, et le maintien d'une fonction rénale normale. » Texte original en anglais : "The potassium ion (K + ) is the principal intracellular cation of most body tissues. Potassium ions participate in a number of essential physiological processes including the maintenance of intracellular tonicity; the transmission of nerve impulse; the contraction of cardiac, skeletal and smooth muscle; and the maintenance of normal renal function." ([DailyMed: Potassium Chloride Extended-Release (potassium chloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bae6f0f-58ca-490f-a725-8ec4bc6ba514), version du 2026-11-03 ; consulté le 2026-12-01). Sur la base des connaissances physiologiques établies, le potassium est le principal cation intracellulaire. Il est indispensable au potentiel de membrane des cellules et à la fonction cardiaque, musculaire et rénale.

Un apport accru en potassium favorise l'élimination urinaire de sodium (natriurèse). Il induit une vasodilatation par hyperpolarisation endothéliale, via les canaux potassiques et la stimulation de la pompe Na⁺/K⁺-ATPase. Il réduit aussi le tonus sympathique et la sensibilité au sel. Ces mécanismes expliquent un effet hypotenseur. Des méta-analyses d'essais randomisés (dose-réponse, patients hypertendus) vont dans ce sens.

Aucune indication d'origine n'étant renseignée, la relation avec une indication initiale ne peut pas être établie. La prédiction repose donc sur la physiologie et sur la littérature, non sur une proximité thérapeutique avec un usage antérieur. Il faudrait aussi préciser quelle forme de potassium (sel, complément alimentaire, aliments riches en potassium, sel enrichi en potassium) serait visée.

## Preuves d'Essais Cliniques

Parmi les essais recensés, seuls ceux dont l'intervention est le potassium lui-même sont directement pertinents. Les autres portent sur des sels potassiques d'antihypertenseurs (losartan potassique, par exemple) et ne sont pas listés comme preuves.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT03809884](https://clinicaltrials.gov/study/NCT03809884) | Phase 3 | Terminé | 7 | Alimentation versus supplément pour augmenter l'apport en potassium ; effectif très faible |
| [NCT00000509](https://clinicaltrials.gov/study/NCT00000509) | Phase 3 | Terminé | Non communiqué | Réduction du sodium avec ou sans supplémentation en potassium chez des hommes hypertendus |
| [NCT02959931](https://clinicaltrials.gov/study/NCT02959931) | Non applicable | Terminé | 33 | Effets postprandiaux d'un repas riche en potassium sur la santé vasculaire de patients hypertendus |
| [NCT00949585](https://clinicaltrials.gov/study/NCT00949585) | Non applicable | Terminé | 29 | Deux niveaux d'apport en potassium dans l'insuffisance rénale chronique (bénéfices et sécurité) |
| [NCT02697708](https://clinicaltrials.gov/study/NCT02697708) | Phase 1/2 | Statut inconnu | 40 | Sources alimentaires de potassium (pommes de terre) : rétention, équilibre acido-basique, pression artérielle |
| [NCT00000501](https://clinicaltrials.gov/study/NCT00000501) | Phase 2 | Terminé | Non communiqué | Faisabilité de la prévention de l'hypertension (réduction du sodium avec ou sans apport accru en potassium) |
| [NCT01074918](https://clinicaltrials.gov/study/NCT01074918) | Phase 1/2 | Retiré | 0 | Citrate de potassium-magnésium versus chlorure de potassium ; aucun patient inclus |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [32500831](https://pubmed.ncbi.nlm.nih.gov/32500831/) | 2020 | Méta-analyse d'ECR | J Am Heart Assoc | Relation dose-réponse entre supplémentation en potassium et pression artérielle |
| [28024910](https://pubmed.ncbi.nlm.nih.gov/28024910/) | 2017 | Revue systématique et méta-analyse | Int J Cardiol | Effet de la supplémentation en potassium sur la pression artérielle des hypertendus |
| [23558164](https://pubmed.ncbi.nlm.nih.gov/23558164/) | 2013 | Revue systématique et méta-analyse | BMJ | Effet d'un apport accru en potassium sur les facteurs de risque et les maladies cardiovasculaires |
| [37772757](https://pubmed.ncbi.nlm.nih.gov/37772757/) | 2024 | Revue | Am J Hypertens | État des connaissances sur potassium et hypertension |
| [35045721](https://pubmed.ncbi.nlm.nih.gov/35045721/) | 2022 | Étude clinique | Hypertension | Natriurèse induite par le potassium chez des femmes ménopausées hypertendues, comparée à l'hydrochlorothiazide |
| [41263071](https://pubmed.ncbi.nlm.nih.gov/41263071/) | 2026 | Analyse d'essai | Hypertension | Cohérence de la réponse tensionnelle au sel enrichi en potassium (China Salt Substitute Study) |
| [26634368](https://pubmed.ncbi.nlm.nih.gov/26634368/) | 2016 | Revue | J Physiol Biochem | Rôle du potassium alimentaire dans l'hypertension et le diabète |
| [25398734](https://pubmed.ncbi.nlm.nih.gov/25398734/) | 2014 | Revue | Adv Nutr | Rapport sodium/potassium, pression artérielle et hypertension |
| [27455317](https://pubmed.ncbi.nlm.nih.gov/27455317/) | 2016 | Revue | Nutrients | Apport, biodisponibilité du potassium, hypertension et contrôle glycémique |
| [10979053](https://pubmed.ncbi.nlm.nih.gov/10979053/) | 2000 | Recommandations/revue | Arch Intern Med | Recommandations sur le remplacement du potassium en pratique clinique |

## Informations de Marché en France

Aucune n'a de texte d'indication renseigné.

<!-- review:begin fr-lic-20261106-potassium-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 19 AMM recensées sont annulées. Aucune n'a de texte d'indication renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-potassium-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63010506 | NATI-K 500 mg, comprimé gastro-résistant | Comprimé gastro-résistant(e) | DB PHARMA | Active |
| 61334096 | CHLORURE DE POTASSIUM LAVOISIER 20 % (0,20 g/ml) , solution à diluer pour perfusion | Solution à diluer pour perfusion | LABORATOIRES CHAIX ET DU MARAIS | Active |
| 63382862 | KALEORID LP 1000 mg, comprimé à libération prolongée | Comprimé pelliculé à libération prolongée | KARO PHARMA (SUEDE) | Active |
| 68081197 | CHLORURE DE POTASSIUM LAVOISIER 7,46 % (0,0746 g/ml) , solution à diluer pour perfusion | Solution à diluer pour perfusion | LABORATOIRES CHAIX ET DU MARAIS | Active |
| 68050732 | POTASSIUM H2 PHARMA 25 mg/mL, sirop | Sirop | LIBERTY PHARMA (LUXEMBOURG) | Active |
| 68393396 | POTASSIUM LIBERTY PHARMA 3 %, sirop | Sirop | LIBERTY PHARMA (LUXEMBOURG) | Active |
| 63084015 | LEVMENTIN 2 g/200 mg ADULTES, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | LABORATOIRES DELBERT | Active |
| 67557120 | CLAVENTIN 5 g/200 mg, poudre pour solution injectable (I.V.) | Poudre pour solution injectable | LABORATOIRES DELBERT | Active |
| 67951898 | CLAVENTIN 3 g/200 mg, poudre pour solution injectable (I.V.) | Poudre pour solution injectable | LABORATOIRES DELBERT | Active |
| 63571101 | POLYIONIQUE G 10 AGUETTANT, solution pour perfusion | Solution pour perfusion | AGUETTANT | Active |
| 68377958 | POLYIONIQUE G 5 AGUETTANT, solution pour perfusion | Solution pour perfusion | AGUETTANT | Active |
| 64413588 | BIONOLYTE G5, solution injectable pour perfusion | Solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 67181796 | BIONOLYTE G5, solution pour perfusion | Solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 63122811 | GLUCIDION G 10, solution pour perfusion | Solution pour perfusion | B BRAUN MEDICAL | Active |
| 68209693 | GLUCIDION G 5, solution pour perfusion | Solution pour perfusion | B BRAUN MEDICAL | Active |
| 66027553 | MACROGOL 3350 NORGINE ENFANTS 6,563g, poudre pour solution buvable en sachet-dose | Poudre pour solution buvable | NORGINE HEALTHCARE (PAYS-BAS) | Active |
| 62206181 | PLEGISOL, solution cardioplégique pour voie intracoronaire en poche | Solution cardioplégique | PFIZER HOLDING FRANCE | Active |
| 66148284 | RINGER LACTATE FRESENIUS KABI FRANCE, solution pour perfusion | Solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 67563080 | ARTISIAL, solution pour pulvérisation endo-buccale | Solution pour pulvérisation endo-buccal(e) | BIOCODEX | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-potassium-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CHLORURE DE POTASSIUM LAVOISIER 20 % (0,20 g/ml) , solution à diluer pour perfusion (code CIS 61334096), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Apports de potassium pour assurer les besoins quotidiens du malade lors de l’alimentation par voie parentérale.
> · Traitement d'une hypokaliémie et correction d'une déplétion potassique lors de désordres sévères ou lorsque les apports, par voie entérale, sont impossibles ou insuffisants.

Source : [CHLORURE DE POTASSIUM LAVOISIER 20 % (0,20 g/ml) , solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61334096/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61334096 ; date d'AMM : 1987-06-12 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-potassium-1 -->

## Considérations de Sécurité

Aucune donnée de sécurité issue de la notice n'est disponible (mises en garde, contre-indications), et aucune interaction médicamenteuse n'a été retrouvée dans les données compilées. Veuillez consulter la notice pour les informations de sécurité.

Les éléments suivants, issus de l'analyse des preuves, appellent une vigilance particulière :
- **Insuffisance rénale** : risque d'hyperkaliémie lors d'une supplémentation.
- **Associations avec des inhibiteurs du SRAA** (IEC, ARA II) ou des diurétiques épargneurs de potassium : risque accru d'hyperkaliémie.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Des méta-analyses d'essais randomisés soutiennent un effet hypotenseur d'un apport accru en potassium, avec un mécanisme physiologique plausible. En revanche, les essais directement centrés sur le potassium sont rares et de petite taille, et la plupart des essais d'hypertension recensés concernent des sels potassiques d'autres médicaments.
- Les autres indications prédites (hypertension pulmonaire, maladie rénale hypertensive maligne, hypertension rénovasculaire maligne) ne reposent que sur le score du modèle ou sur une littérature indirecte. Elles relèvent d'un statut **Hold**. La prudence est particulièrement de mise en cas d'atteinte rénale sévère, du fait du risque d'hyperkaliémie.

<!-- review:begin fr-lic-20261201s-potassium-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 19 AMM françaises sont toutes valides (19 sur 19) et le médicament est commercialisé. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-potassium-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications dans les notices de l'ANSM (donnée bloquante pour le criblage de sécurité).
- Obtenir les données détaillées sur le mécanisme d'action depuis DrugBank.
- Définir la forme de potassium visée (médicament, supplément, sel enrichi), la dose et la voie d'administration.
- Confirmer l'efficacité par des essais contrôlés de plus grande taille centrés sur le potassium.
- Établir un plan de surveillance de la kaliémie et de la fonction rénale, avec exclusion ou encadrement des patients sous inhibiteurs du SRAA ou diurétiques épargneurs de potassium.
- Tenir compte du fait que le médicament est commercialisé en France, avec 19 AMM valides sur 19.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 19 AMM recensées sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | phrase « 19 AMM toutes valides » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Potassium Chloride Extended-Release (potassium chloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bae6f0f-58ca-490f-a725-8ec4bc6ba514) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CHLORURE DE POTASSIUM LAVOISIER 20 % (0,20 g/ml) , solution à diluer pour perfusion est citée | Section sourcée ajoutée | [CHLORURE DE POTASSIUM LAVOISIER 20 % (0,20 g/ml) , solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61334096/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

