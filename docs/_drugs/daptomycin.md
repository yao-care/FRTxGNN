---
layout: default
title: Daptomycin
parent: Prédiction du modèle uniquement (L5)
nav_order: 215
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Daptomycin : nouvelle indication prédite, Arthrose (osteoarthritis) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées (les textes d'indicat…"
monitor_inn: "daptomycin"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "gout", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia-amelogenesis imperfecta syndrome"]
---

# Daptomycin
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

## Daptomycine : De l'infection bactérienne à Gram positif à l'arthrose (prédiction peu étayée)
{: .text-alpha }

## Résumé en Une Phrase

La daptomycine est un antibiotique lipopeptidique cyclique administré par voie intraveineuse, utilisé contre les infections à bactéries Gram positif (infections cutanées, bactériémies, endocardites droites). Le modèle TxGNN la prédit comme potentiellement efficace pour l'**arthrose** (score élevé), mais **aucun essai clinique** n'est enregistré et la littérature disponible concerne des infections ostéo-articulaires bactériennes, et non l'arthrose dégénérative. Cette prédiction repose donc essentiellement sur le modèle seul.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées (les textes d'indication sont vides) |
| Nouvelle Indication Prédite | Arthrose (osteoarthritis) |
| Score de Prédiction TxGNN | 0,9986 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Daptomycin (traduction non officielle) : « La daptomycine est un médicament antibactérien. […] La daptomycine se lie aux membranes cellulaires bactériennes et provoque une dépolarisation rapide du potentiel de membrane. Cette perte du potentiel de membrane entraîne une inhibition de la synthèse de l'ADN, de l'ARN et des protéines, ce qui entraîne la mort de la cellule bactérienne. » Texte original en anglais : "Daptomycin is an antibacterial drug. […] Daptomycin binds to bacterial cell membranes and causes a rapid depolarization of membrane potential. This loss of membrane potential causes inhibition of DNA, RNA, and protein synthesis, which results in bacterial cell death." ([DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8), version du 2022-01-25 ; consulté le 2026-11-19). Sur la base des informations connues, la daptomycine est un lipopeptide cyclique dont l'activité antibactérienne vise les bactéries Gram positif (action sur la membrane bactérienne). Son efficacité est établie dans les infections cutanées, les bactériémies et les endocardites droites, mais elle n'a pas de mécanisme connu sur l'arthrose dégénérative.

L'examen des données montre que le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. Les publications retrouvées portent sur des infections de prothèses articulaires, des arthrites septiques et des ostéomyélites à Gram positif : il s'agit d'un usage antibactérien, non d'un traitement de l'arthrose.

Parmi les autres prédictions, la **polyarthrite rhumatoïde** (2e rang, score 0,9984) présente un signal plus intéressant : une étude préclinique de 2025 (PMID 39571268) rapporte que la daptomycine atténue l'arthrite induite par le collagène chez l'animal, via la suppression des cytokines inflammatoires et de la voie NF-κB. Cela reste une hypothèse, sans donnée humaine. Les autres prédictions (goutte, dysplasies squelettiques, brachyolmie, etc.) ne reposent sur aucune base mécanistique plausible ; pour la goutte, la seule publication décrit un effet indésirable (rhabdomyolyse induite par la daptomycine compliquée d'une crise de goutte).

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Publications relatives à l'arthrose (aucune ne démontre un effet sur l'arthrose dégénérative) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [23519823](https://pubmed.ncbi.nlm.nih.gov/23519823/) | 2013 | Cohorte | International Orthopaedics | Sécurité et efficacité de la daptomycine à forte dose avec rifampicine dans les infections ostéo-articulaires à Gram positif |
| [17999973](https://pubmed.ncbi.nlm.nih.gov/17999973/) | 2008 | Cohorte | J Antimicrob Chemother | Évolution des infections ostéo-articulaires associées à une bactériémie à *S. aureus* : daptomycine vs traitement standard |
| [22511636](https://pubmed.ncbi.nlm.nih.gov/22511636/) | 2012 | Cohorte | J Antimicrob Chemother | Expérience clinique de la daptomycine dans les infections de prothèses de hanche et de genou |
| [26235888](https://pubmed.ncbi.nlm.nih.gov/26235888/) | 2015 | Cohorte | Int J Antimicrob Agents | Daptomycine à forte dose (>6 mg/kg) dans les infections osseuses et articulaires complexes |
| [21477701](https://pubmed.ncbi.nlm.nih.gov/21477701/) | 2010 | Cohorte | Medicina Clínica | Données espagnoles du registre EU-CORE sur l'usage de la daptomycine |
| [22854340](https://pubmed.ncbi.nlm.nih.gov/22854340/) | 2012 | In vitro | J Antibiot | Sensibilité de *S. aureus* et *S. epidermidis* isolés d'infections de prothèses articulaires |
| [23312602](https://pubmed.ncbi.nlm.nih.gov/23312602/) | 2013 | Enquête | Int J Antimicrob Agents | Pratiques de prise en charge des infections de prothèses articulaires |
| [25650692](https://pubmed.ncbi.nlm.nih.gov/25650692/) | 2015 | Cohorte | Surg Infect | Profil microbiologique des staphylocoques dans les infections ostéo-articulaires |
| [32206362](https://pubmed.ncbi.nlm.nih.gov/32206362/) | 2020 | Cas clinique | Case Rep Orthop | Arthrite septique chronique à *Corynebacterium striatum* chez un patient arthrosique |
| [41853106](https://pubmed.ncbi.nlm.nih.gov/41853106/) | 2026 | Cas clinique | ASM Case Reports | Arthrite septique à *Corynebacterium propinquum* sur articulation native |

Publication préclinique la plus pertinente, pour la polyarthrite rhumatoïde :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39571268](https://pubmed.ncbi.nlm.nih.gov/39571268/) | 2025 | Préclinique (modèle animal) | Int Immunopharmacol | La daptomycine atténue l'arthrite induite par le collagène en réduisant les cytokines inflammatoires et la voie NF-κB |
| [40923559](https://pubmed.ncbi.nlm.nih.gov/40923559/) | 2025 | Préclinique (animal/in vitro) | J Med Chem | Nouveaux lipopeptides cycliques dérivés de la daptomycine, actifs contre l'inflammation cellulaire et l'arthrite chez la souris |

---

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné.

<!-- review:begin fr-lic-20261106-daptomycin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont toutes **annulées** ; le texte d'indication approuvée n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-daptomycin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66921973 | DAPTOMYCINE MEDAC 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | MEDAC | Active |
| 69064891 | DAPTOMYCINE ACCORDPHARMA 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 65858420 | DAPTOMYCINE ACCORDPHARMA 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 65568538 | DAPTOMYCINE HIKMA PHARMA 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 69024555 | DAPTOMYCINE MEDAC 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | MEDAC | Active |
| 67823902 | DAPTOMYCINE REDDY PHARMA 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | REDDY PHARMA | Active |
| 64369031 | DAPTOMYCINE REDDY PHARMA 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | REDDY PHARMA | Active |
| 68298553 | DAPTOMYCINE HOSPIRA 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 61183947 | DAPTOMYCINE ACCORD 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 62442395 | CUBICIN 500 mg, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | MERCK SHARP & DOHME (PAYS-BAS) | Active |
| 60618229 | DAPTOMYCINE XELLIA 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | XELLIA HARMACEUTICALS (DANEMARK) | Active |
| 69119067 | DAPTOMYCINE TILLOMED 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | TILLOMED PHARMA (ALLEMAGNE) | Active |
| 67604335 | DAPTOMYCINE HIKMA PHARMA 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 62523160 | DAPTOMYCINE HIKMA 350 mg, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 69082149 | DAPTOMYCINE ACCORD 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | ACCORD HEALTHCARE FRANCE | Active |
| 69811090 | CUBICIN 350 mg, poudre pour solution injectable ou pour perfusion | Poudre pour solution injectable ou pour perfusion | MERCK SHARP & DOHME (PAYS-BAS) | Active |
| 62594905 | DAPTOMYCINE XELLIA 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | XELLIA HARMACEUTICALS (DANEMARK) | Active |
| 61118764 | DAPTOMYCINE NORIDEM 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | NORIDEM ENTREPRISES LIMITED (CHYPRE) | Active |
| 62815606 | DAPTOMYCINE TILLOMED 350 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | TILLOMED PHARMA (ALLEMAGNE) | Active |
| 68583470 | DAPTOMYCINE HOSPIRA 500 mg, poudre pour solution injectable/pour perfusion | Poudre pour solution injectable ou pour perfusion | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-daptomycin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DAPTOMYCINE XELLIA 500 mg, poudre pour solution injectable/pour perfusion (code CIS 60618229), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> DAPTOMYCINE XELLIA est indiqué dans le traitement des infections suivantes (voir rubriques 4.4 et 5.1).
> · Chez l’adulte et l’enfant (âgé de 1 à 17 ans) présentant des infections compliquées de la peau et des tissus mous (IcPTM).

Source : [DAPTOMYCINE XELLIA 500 mg, poudre pour solution injectable/pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60618229/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60618229 ; date d'AMM : 2018-08-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-daptomycin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations du graphe TxGNN/PrimeKG, et non le texte de la notice) : myopathie, maladie musculaire, maladie du muscle squelettique, paralysie périodique familiale, maladies diarrhéiques, colite à *Clostridium difficile*, entérocolite nécrosante périnatale, pneumonie à éosinophiles, éosinophilie pulmonaire, neuropathie périphérique, maladie du système nerveux périphérique.
- **Signal de sécurité musculaire** : élévation des CPK et myopathie, avec un cas publié de rhabdomyolyse induite par la daptomycine compliquée d'une crise de goutte (PMID 36693494). Ce point est particulièrement limitant pour un usage chronique.
- **Interactions médicamenteuses** (12 interactions recensées) :
  - Modérées : acide picosulfurique, rosuvastatine, simvastatine, iobenguane (I-131), ibuprofène, diclofénac, éthinylestradiol, célécoxib, ciclosporine, acide mycophénolique.
  - Mineures : dicoumarol, warfarine.
  - Les interactions avec les statines sont à souligner en raison du risque musculaire cumulé ; les AINS et les antiarthrosiques courants figurent aussi parmi les médicaments concernés.

Les mises en garde et contre-indications issues de la notice n'ont pas pu être obtenues : veuillez consulter la notice pour les informations de securité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Pour l'arthrose, le score provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises entre maladies apparentées, et non une preuve biologique ; il n'existe ni essai clinique ni preuve de bénéfice. De plus, la daptomycine est un antibiotique intraveineux dont le profil de risque musculaire est peu compatible avec un traitement chronique.
- La polyarthrite rhumatoïde constitue une piste plus plausible (« question de recherche »), mais uniquement préclinique.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération de la notice (mises en garde et contre-indications) auprès de l'ANSM, ainsi que des indications approuvées, absentes des données compilées
- Données détaillées sur le mécanisme d'action (MOA)
- Pour la polyarthrite rhumatoïde : confirmation de l'effet anti-inflammatoire dans d'autres modèles précliniques, évaluation de la faisabilité (voie IV, durée de traitement) et de la sécurité musculaire
- Clarification du statut commercial en France

<!-- review:begin fr-lic-20261201s-daptomycin-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Clarification du statut commercial en France (médicament commercialisé, 20 AMM valides) » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-daptomycin-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es 20 AMM recensées sont toutes **annulées** ; l » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8) |
| 2026-12-01 | prémisse « 20 AMM valides » retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DAPTOMYCINE XELLIA 500 mg, poudre pour solution injectable/pour perfusion est citée | Section sourcée ajoutée | [DAPTOMYCINE XELLIA 500 mg, poudre pour solution injectable/pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60618229/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

