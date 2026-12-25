---
layout: default
title: Ipratropium
parent: Prédiction du modèle uniquement (L5)
nav_order: 411
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "IPRATROPIUM"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
description: "Ipratropium : nouvelle indication prédite, Nasal cavity disease (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Ipratropium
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

## Ipratropium: Nasal cavity disease
{: .text-alpha }

## Résumé en Une Phrase

L'ipratropium est un anticholinergique inhalé (antagoniste muscarinique), initialement utilisé pour la bronchopneumopathie chronique obstructive (BPCO), la bronchite, l'emphysème et certaines rhinites.
Cette indication recoupe toutefois largement les usages d'origine : il ne s'agit pas d'un repositionnement au sens strict, mais plutôt d'une validation du classement du modèle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Nasal cavity disease |
| Score de Prédiction TxGNN | 0.9986 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ipratropium (traduction non officielle) : « Le bromure d'ipratropium est un agent anticholinergique (parasympatholytique) qui, d'après des études chez l'animal, semble inhiber les réflexes à médiation vagale en antagonisant l'action de l'acétylcholine, l'agent transmetteur libéré au niveau des jonctions neuromusculaires dans le poumon. Les anticholinergiques empêchent les augmentations de la concentration intracellulaire de Ca++ provoquées par l'interaction de l'acétylcholine avec les récepteurs muscariniques du muscle lisse bronchique. » Texte original en anglais : "Ipratropium bromide is an anticholinergic (parasympatholytic) agent which, based on animal studies, appears to inhibit vagally-mediated reflexes by antagonizing the action of acetylcholine, the transmitter agent released at the neuromuscular junctions in the lung. Anticholinergics prevent the increases in intracellular concentration of Ca++ which is caused by interaction of acetylcholine with the muscarinic receptors on bronchial smooth muscle." ([DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884), version du 2025-11-05 ; consulté le 2026-11-19). D'après les informations connues et la littérature citée, l'ipratropium est un dérivé quaternaire de l'atropine : il bloque de façon compétitive les récepteurs muscariniques du muscle lisse bronchique, s'oppose à l'acétylcholine et interrompt la bronchoconstriction d'origine vagale.

La « maladie pulmonaire obstructive » englobe la BPCO, la bronchite chronique et l'emphysème, qui figurent déjà parmi les indications d'origine du médicament. La prédiction est donc mécanistiquement cohérente, mais elle est en grande partie circulaire : elle confirme le modèle plus qu'elle ne révèle un usage nouveau.

Les autres pistes prédites (rhinite/cavité nasale, pharyngite, trachée, anaphylaxie, etc.) sont beaucoup moins étayées ; elles sont brièvement évoquées dans la conclusion.

---

## Preuves d'Essais Cliniques

Parmi les 25 essais recensés, les plus pertinents sont présentés ci-dessous (certains sont retirés, terminés prématurément ou ne portent pas directement sur l'efficacité de l'ipratropium).

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02177253](https://clinicaltrials.gov/study/NCT02177253) | Phase 3 | Terminé | 1118 | Association ipratropium/salbutamol (Respimat) vs Combivent, ipratropium seul et placebo sur 12 semaines dans la BPCO : efficacité bronchodilatatrice et sécurité |
| [NCT01136421](https://clinicaltrials.gov/study/NCT01136421) | Phase 3 | Terminé | 124 | Sulfate de magnésium vs ipratropium (avec bêta-2 agoniste) dans l'exacerbation aiguë de BPCO |
| [NCT02172469](https://clinicaltrials.gov/study/NCT02172469) | Phase 3 | Terminé | 215 | Tiotropium vs Atrovent MDI chez des patients BPCO philippins |
| [NCT00239434](https://clinicaltrials.gov/study/NCT00239434) | Phase 3 | Terminé | 200 | Tiotropium une fois par jour vs Atrovent MDI quatre fois par jour dans la BPCO |
| [NCT02172404](https://clinicaltrials.gov/study/NCT02172404) | Phase 3 | Terminé | 160 | HandiHaler vs MDI : technique d'administration et facilité d'utilisation dans la BPCO (appui indirect) |
| [NCT01415518](https://clinicaltrials.gov/study/NCT01415518) | Phase 4 | Terminé | 581 | Symbicort ajouté à Atrovent + théophylline dans la BPCO sévère |
| [NCT00371527](https://clinicaltrials.gov/study/NCT00371527) | Non applicable | Terminé | 200 | Ipratropium vs placebo dans la bronchite aiguë sans maladie pulmonaire sous-jacente |
| [NCT02686086](https://clinicaltrials.gov/study/NCT02686086) | Non applicable | Terminé | 60 | Volumes pulmonaires et scores de symptômes après bronchodilatateur selon le type de nébuliseur dans la BPCO |
| [NCT02260011](https://clinicaltrials.gov/study/NCT02260011) | Phase 2 | Terminé | 41 | Ipratropium HFA-134a vs Atrovent CFC en dose unique dans la BPCO |
| [NCT04446637](https://clinicaltrials.gov/study/NCT04446637) | Phase 3 | Retiré | 0 | Association ipratropium/lévosalbutamol vs association libre dans la BPCO : aucune donnée d'efficacité |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [26391969](https://pubmed.ncbi.nlm.nih.gov/26391969/) | 2015 | Revue systématique | Cochrane Database Syst Rev | Comparaison tiotropium vs ipratropium dans la BPCO stable |
| [24043433](https://pubmed.ncbi.nlm.nih.gov/24043433/) | 2013 | Revue systématique | Cochrane Database Syst Rev | Version antérieure de la même comparaison tiotropium vs ipratropium |
| [35616126](https://pubmed.ncbi.nlm.nih.gov/35616126/) | 2022 | Revue systématique | Cochrane Database Syst Rev | Sulfate de magnésium dans les exacerbations aiguës de BPCO |
| [23170031](https://pubmed.ncbi.nlm.nih.gov/23170031/) | 2012 | Revue | Ann Pharmacother | Utilisation concomitante d'ipratropium et de tiotropium dans la BPCO |
| [20163324](https://pubmed.ncbi.nlm.nih.gov/20163324/) | 2010 | Revue | Expert Opin Drug Metab Toxicol | Albutérol/salbutamol, ipratropium et leur association dans la BPCO |
| [10565879](https://pubmed.ncbi.nlm.nih.gov/10565879/) | 1999 | Revue | Respir Care Clin N Am | Bronchodilatateurs anticholinergiques ; efficacité spirométrique de l'ipratropium seul ou avec l'albutérol |
| [2977109](https://pubmed.ncbi.nlm.nih.gov/2977109/) | 1988 | Revue | Clin Pharm | Pharmacologie, efficacité et effets indésirables de l'ipratropium dans la maladie pulmonaire obstructive |
| [15987237](https://pubmed.ncbi.nlm.nih.gov/15987237/) | 2005 | Revue | Treat Respir Med | Ipratropium en formulation HFA (propulseur sans CFC) |
| [25515181](https://pubmed.ncbi.nlm.nih.gov/25515181/) | 2015 | Recommandations | Basic Clin Pharmacol Toxicol | Recommandations finlandaises de diagnostic et de traitement de la BPCO stable |
| [38457591](https://pubmed.ncbi.nlm.nih.gov/38457591/) | 2024 | Étude rétrospective | Medicine | Probiotiques associés au budésonide et à l'ipratropium dans la BPCO |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66698997 | ATROVENT 20 microgrammes/dose, solution pour inhalation en flacon pressurisé | Solution pour inhalation | BOEHRINGER INGELHEIM FRANCE | Active |
| 61260984 | IPRATROPIUM VIATRIS 0,25 mg/ml ENFANTS, solution pour inhalation par nébuliseur en récipi… | Solution pour inhalation par nébuliseur | VIATRIS SANTE | Active |
| 69293057 | IPRATROPIUM VIATRIS 0,5 mg/2 ml ADULTES, solution pour inhalation par nébuliseur en récip… | Solution pour inhalation par nébuliseur | VIATRIS SANTE | Active |
| 60175716 | IPRATROPIUM AGUETTANT ADULTES 0,5 mg/2 ml, solution pour inhalation par nébuliseur en réc… | Solution pour inhalation par nébuliseur | AGUETTANT | Active |
| 60482665 | IPRATROPIUM ARROW 0,25 mg/mL ENFANTS, solution pour inhalation par nébuliseur en récipien… | Solution pour inhalation par nébuliseur | ARROW GENERIQUES | Active |
| 61267669 | ATROVENT ADULTES 0,5 mg/2 ml, solution pour inhalation par nébuliseur en récipient unidose | Solution pour inhalation par nébuliseur | BOEHRINGER INGELHEIM FRANCE | Active |
| 61783550 | IPRATROPIUM CRISTERS 0,50 mg/2 ml ADULTES, solution pour inhalation par nébuliseur en réc… | Solution pour inhalation par nébuliseur | CRISTERS | Active |
| 62298607 | IPRATROPIUM ZENTIVA 0,50 mg/2 ml ADULTES, solution pour inhalation par nébuliseur en réci… | Solution pour inhalation par nébuliseur | ZENTIVA FRANCE | Active |
| 62345380 | IPRATROPIUM TEVA 0,5 mg/2 ml ADULTES, solution pour inhalation par nébuliseur en récipien… | Solution pour inhalation par nébuliseur | TEVA SANTE | Active |
| 63281105 | IPRATROPIUM SANDOZ 0,25 mg/1 ml ENFANTS, solution pour inhalation par nébuliseur en récip… | Solution pour inhalation par nébuliseur | SANDOZ | Active |
| 65485665 | IPRATROPIUM ALMUS PHARMA 0,50 mg/2 ml ADULTES, solution pour inhalation par nébuliseur en… | Solution pour inhalation par nébuliseur | ALMUS FRANCE | Active |
| 65756091 | ATROVENT NASAL 0,03 POUR CENT, solution nasale en flacon pulvérisateur | Solution pour pulvérisation | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66661536 | IPRATROPIUM TEVA 0,25 mg/1 ml ENFANTS, solution pour inhalation par nébuliseur en récipie… | Solution pour inhalation par nébuliseur | TEVA SANTE | Active |
| 66871253 | ATROVENT ENFANTS 0,25 mg/2 ml, solution pour inhalation par nébuliseur en récipient unido… | Solution pour inhalation par nébuliseur | BOEHRINGER INGELHEIM FRANCE | Active |
| 67446853 | IPRATROPIUM ARROW ADULTES 0,5 mg/2 mL, solution pour inhalation par nébuliseur en récipie… | Solution pour inhalation par nébuliseur | ARROW GENERIQUES | Active |
| 67838060 | ATROVENT 0,25 mg/1 ml ENFANTS, solution pour inhalation par nébuliseur en récipient unido… | Solution pour inhalation par nébuliseur | BOEHRINGER INGELHEIM FRANCE | Active |
| 67887431 | IPRATROPIUM SANDOZ 0,50 mg/2 ml ADULTES, solution pour inhalation par nébuliseur en récip… | Solution pour inhalation par nébuliseur | SANDOZ | Active |
| 68568447 | IPRATROPIUM EG 0,50 mg/2 ml ADULTES, solution pour inhalation par nébuliseur en récipient… | Solution pour inhalation par nébuliseur | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 69720897 | ATROVENT 0,50 mg/1 ml ADULTES, solution pour inhalation par nébuliseur en récipient unido… | Solution pour inhalation par nébuliseur | BOEHRINGER INGELHEIM FRANCE | Active |
| 64708300 | IPRATROPIUM ZENTIVA 0,25 mg/1 ml ENFANTS, solution pour inhalation par nébuliseur en réci… | Solution pour inhalation par nébuliseur | ZENTIVA FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-ipratropium-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de IPRATROPIUM AGUETTANT ADULTES 0,5 mg/2 ml, solution pour inhalation par nébuliseur en récipient unidose (code CIS 60175716), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Traitement symptomatique des asthmes aigus graves et des poussées aiguës des bronchopneumopathies chroniques obstructives de l'adulte, en association avec un bêta-2-mimétique d'action rapide.

Source : [IPRATROPIUM AGUETTANT ADULTES 0,5 mg/2 ml, solution pour inhalation par nébuliseur en récipient unidose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60175716/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60175716 ; date d'AMM : 2002-12-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ipratropium-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hypertension, syndrome du QT long (y compris familial), arrêt cardiaque soudain, maladie de la conduction cardiaque, ischémie myocardique, coronaropathie, épilepsie, carence en potassium, diabète et acidocétose diabétique, acidose (dont acidose métabolique), hyperplasie bénigne de la prostate, obstruction du col vésical, hypertension oculaire, glaucome à angle fermé, hyperthyroïdie (maladie de Basedow, thyrotoxicose).
- **Interactions médicamenteuses** : 100 interactions recensées ; les 20 présentées sont toutes de niveau modéré, principalement avec d'autres anticholinergiques (hyoscyamine, atropine, glycopyrronium, clidinium, dicyclomine, scopolamine, trospium, aclidinium, etc.), ainsi qu'avec la prométhazine, la chlorphéniramine, l'élukadoline, la prucalopride et l'insuline humaine inhalée.
- **Signaux de sécurité rapportés dans la littérature** : cas d'anaphylaxie sévère après inhalation d'ipratropium (Chest, 1993) et cas de mydriasis unilatérale chez un nourrisson après inhalation (2025).

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Plusieurs essais de Phase 3 terminés, dont un grand essai de 1118 patients, soutiennent l'efficacité bronchodilatatrice de l'ipratropium dans l'obstruction bronchique, mais l'indication recoupe celle d'origine : il ne s'agit pas d'un véritable repositionnement.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice officielle (mises en garde et contre-indications) auprès de l'ANSM ; cette lacune est bloquante pour le criblage de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank).
- Mettre en place une surveillance particulière pour les patients présentant les contre-indications relevées (glaucome à angle fermé, rétention urinaire/hyperplasie prostatique, troubles du rythme cardiaque).

<!-- review:begin fr-lic-20261106-ipratropium-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Obtenir les données détaillées sur le mécanisme d'action (DrugBank). / Clarifier les raisons de l'annulation des AMM et le statut de commercialisation actuel en France. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ipratropium-1 -->

**Autres pistes prédites (non recommandées à ce stade) :**
- Maladie de la cavité nasale : niveau de preuve L4, question de recherche seulement ; l'ipratropium nasal est mécanistiquement plausible pour la rhinorrhée, mais la littérature retrouvée est tangentielle.
- Pharyngite, laryngopharyngite aiguë, malformation respiratoire, conjonctivite papillaire, syndrome de Rienhoff, maladie trachéale, anaphylaxie et anaphylaxie induite par l'effort dépendante de l'alimentation : **Hold**. Les preuves sont absentes, précliniques ou indirectes ; pour l'anaphylaxie, un signal de sécurité défavorable existe.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Clarifier les raisons de l'annulation des AMM et le statut de commercialisation actuel en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de IPRATROPIUM AGUETTANT ADULTES 0,5 mg/2 ml, solution pour inhalation par nébuliseur en récipient unidose est citée | Section sourcée ajoutée | [IPRATROPIUM AGUETTANT ADULTES 0,5 mg/2 ml, solution pour inhalation par nébuliseur en récipient unidose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60175716/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

