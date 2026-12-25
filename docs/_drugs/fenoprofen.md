---
layout: default
title: Fenoprofen
parent: Prédiction du modèle uniquement (L5)
nav_order: 321
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "fenoprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "pseudoachondroplasia", "WHIM syndrome", "ankylosing spondylitis"]
description: "Fenoprofen : nouvelle indication prédite, Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) (niveau de preuve L5). Indication d'origine : Non renseigné…"
---

# Fenoprofen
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

## Fenoprofen: Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## Résumé en Une Phrase

Le fénoprofène est un anti-inflammatoire non stéroïdien (AINS) utilisé à l'origine contre la polyarthrite rhumatoïde et l'arthrose.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **dysplasie acromésomélique de type Hunter-Thompson**, une maladie génétique rare du squelette.
**Aucun essai clinique ni aucune publication** ne soutient cette prédiction, qui reste purement théorique.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Dysplasie acromésomélique de type Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) |
| Score de Prédiction TxGNN | 1.0000 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Fenoprofen (traduction non officielle) : « Le fénoprofène possède des propriétés analgésiques, anti-inflammatoires et antipyrétiques. Le mécanisme d'action de FENOPRON TM, comme celui des autres AINS, n'est pas complètement élucidé, mais implique une inhibition de la cyclo-oxygénase (COX-1 et COX-2). » Texte original en anglais : "Fenoprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of FENOPRON TM, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Fenopron Tm (fenoprofen calcium) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ed1a69a-2375-4cc8-ac2f-1201d7e0b9d0), version du 2026-02-16 ; consulté le 2026-11-19). Le fénoprofène appartient à la classe des AINS, dérivés de l'acide propionique. C'est un inhibiteur non sélectif des cyclo-oxygénases (COX-1 et COX-2), qui réduit la production de prostaglandines et donc l'inflammation et la douleur. Son efficacité est établie dans les rhumatismes inflammatoires et dégénératifs.

**Pour cette prédiction précise, aucun lien mécanistique plausible n'a été identifié.** La dysplasie acromésomélique de type Hunter-Thompson est une maladie génétique due à une perte de fonction de la voie CDMP1/GDF5, un facteur de croissance impliqué dans le développement du squelette. Un inhibiteur de COX peut soulager des symptômes inflammatoires, mais il n'est pas censé corriger un défaut de signalisation développemental.

Le score TxGNN élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre des maladies musculo-squelettiques apparentées, et non une preuve biologique. Cette prédiction doit donc être considérée comme un artefact probable du modèle.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Autre Indication Prédite Mieux Documentée : la Spondylarthrite Ankylosante

Parmi les 10 indications prédites, une seule dispose de preuves publiées : la **spondylarthrite ankylosante** (score TxGNN de 0,9994, niveau de preuve **L3**). C'est une extension logique des indications rhumatologiques existantes du fénoprofène, et non un nouveau mécanisme : les AINS sont le traitement de première intention des spondylarthrites. La littérature disponible comprend :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [7010512](https://pubmed.ncbi.nlm.nih.gov/7010512/) | 1980 | ECR croisé en double aveugle | Rheumatology and Rehabilitation | Fénoprofène 600 mg × 3/j vs phénylbutazone chez 30 patients. La phénylbutazone améliore significativement la raideur matinale, la douleur et la VS ; pour le fénoprofène, seule l'expansion thoracique est mentionnée dans le résumé disponible |
| [6996071](https://pubmed.ncbi.nlm.nih.gov/6996071/) | 1980 | ECR croisé en double aveugle | Rheumatology and Rehabilitation | Comparaison indométacine, fénoprofène et placebo dans la spondylarthrite ankylosante (résumé non disponible) |
| [7026817](https://pubmed.ncbi.nlm.nih.gov/7026817/) | 1981 | Étude comparative randomisée en double aveugle (classée revue) | JAMA | Dans la spondylarthrite ankylosante, le naproxène, l'indométacine et le fénoprofène calcique figurent parmi les agents les plus efficaces (32 patients) |
| [324748](https://pubmed.ncbi.nlm.nih.gov/324748/) | 1977 | Revue | Drugs | Revue des propriétés pharmacologiques et de l'efficacité du fénoprofène dans les maladies rhumatismales, dont la spondylarthrite ankylosante |
| [300118](https://pubmed.ncbi.nlm.nih.gov/300118/) | 1977 | Revue | JAMA | Le fénoprofène pourrait être utile dans la spondylarthrite ankylosante, mais les données étaient jugées insuffisantes pour établir efficacité et posologies |

Ces essais sont petits, anciens et de conception croisée, d'où le niveau L3. Aucun essai de phase 3 de grande taille n'est disponible.

<!-- review:begin fr-lic-20261106-fenoprofen-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Aucun essai de phase 3 de grande taille n'est disponible. De plus, le fénoprofène n'est plus commercialisé en France, et de nombreux AINS mieux documentés restent disponibles, ce qui limite l'intérêt d'un repositionnement. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fenoprofen-1 -->

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68362550 | NALGESIC 300 mg, comprimé pelliculé | Comprimé pelliculé | SCIENCEX | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-fenoprofen-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de NALGESIC 300 mg, comprimé pelliculé (code CIS 68362550), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement symptomatique des douleurs d'intensité légère à modérée

Source : [NALGESIC 300 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68362550/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 68362550 ; date d'AMM : 1997-12-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-fenoprofen-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ANSM ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

- **Maladies associées à une contre-indication dans le graphe de connaissances** (relations médicament-maladie, et non texte de notice) :
  - Cardiovasculaire : hypertension, insuffisance cardiaque congestive, infarctus du myocarde, thrombose coronaire, accident vasculaire cérébral, infarctus cérébral, maladies cérébrovasculaires, maladies thrombotiques, maladies cardiovasculaires et cardiaques.
  - Rénal : maladie rénale, nécrose papillaire rénale (aiguë), pyo-uretère.
  - Digestif et hépatique : ulcère gastroduodénal actif, atteinte hépatique d'origine médicamenteuse.
  - Hématologique : troubles de la coagulation, anémies (dont macrocytaire), hémoglobinopathies.
  - Sensoriel : troubles de la vision, cécité, troubles de l'audition, maladies du système auditif.
  - Autre : abus ou dépendance aux substances.

- **Interactions médicamenteuses** : 159 interactions sont répertoriées. Parmi celles affichées dans les données compilées :
  - Niveau modéré : acide acétylsalicylique, corticoïdes (hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide), metformine, sulfamides hypoglycémiants (glimépiride, chlorpropamide), mésalazine, balsalazide, citrate et bicarbonate de potassium, préparations laxatives (acide picosulfurique, sulfate de sodium, polyéthylène glycol avec électrolytes).
  - Niveau mineur : famotidine, ranitidine, cimétidine, linaclotide.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction principale (dysplasie acromésomélique de type Hunter-Thompson) repose uniquement sur le score du modèle, sans essai, sans publication et sans lien mécanistique plausible.
- Les neuf autres prédictions sont également au niveau L5 (aucune étude), à l'exception de la spondylarthrite ankylosante (L3). Pour celle-ci, le gain potentiel reste limité par l'ancienneté des données et la disponibilité d'AINS mieux documentés.

<!-- review:begin fr-lic-20261106-fenoprofen-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction principale (dysplasie acromésomélique de type Hunter-Thompson) repose uniquement sur le score du modèle, sans essai, sans publication et sans lien mécanistique plausible. Le fénoprofène n'est plus commercialisé en France. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-fenoprofen-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), qui bloque toute évaluation de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank).
- Réorienter l'évaluation vers la spondylarthrite ankylosante si un intérêt existe, avec une revue comparative face aux AINS actuellement disponibles.
- Abandonner la piste de la dysplasie acromésomélique, sauf apparition de données biologiques ou cliniques nouvelles.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, le fénoprofène n'est plus commercialisé en France, et de nombreux AINS mieux documentés restent disponibles, ce qui limite l'intérê » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Le fénoprofène n'est plus commercialisé en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Fenopron Tm (fenoprofen calcium) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ed1a69a-2375-4cc8-ac2f-1201d7e0b9d0) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de NALGESIC 300 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [NALGESIC 300 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/68362550/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

