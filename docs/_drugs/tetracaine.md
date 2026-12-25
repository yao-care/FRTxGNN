---
layout: default
title: Tetracaine
parent: Prédiction du modèle uniquement (L5)
nav_order: 749
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "tetracaine"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "bronchitis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "acne keloid", "hydroa vacciniforme, familial", "amyopathic dermatomyositis", "cauda equina syndrome", "irritable bowel syndrome"]
description: "Tetracaine : nouvelle indication prédite, Acrodermatite chronique atrophiante (acrodermatitis chronica atrophicans) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données local…"
---

# Tetracaine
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

## Tetracaine: Acrodermatite chronique atrophiante (acrodermatitis chronica atrophicans)
{: .text-alpha }

## Résumé en Une Phrase

La tétracaïne est un anesthésique local de type ester, présent en France sous forme de collyre. Dans la base de connaissances utilisée par le modèle, elle est associée à la dermatite.
Le modèle TxGNN la prédit comme potentiellement efficace pour l'**acrodermatite chronique atrophiante**, mais **aucun essai clinique ni aucune publication** ne soutient cette prédiction : elle repose uniquement sur le calcul du modèle.

<!-- review:begin fr-lic-20261106-tetracaine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La tétracaïne est un anesthésique local de type ester, présent en France sous forme de collyre (AMM aujourd'hui annulée). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tetracaine-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Acrodermatite chronique atrophiante (acrodermatitis chronica atrophicans) |
| Score de Prédiction TxGNN | 0.9993 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 9 sur 11) |
| Nombre d'AMM | 11 (valides : 9) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Tetracaine (traduction non officielle) : « La tétracaïne bloque les canaux ioniques sodiques nécessaires à l'initiation et à la conduction des influx nerveux, produisant ainsi une anesthésie locale. » Texte original en anglais : "Tetracaine blocks sodium ion channels required for the initiation and conduction of neuronal impulses thereby affecting local anesthesia." ([DailyMed: tetracaine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01fba5f8-a60a-444c-9abd-299540b8815a), version du 2026-08-28 ; consulté le 2026-11-19). Sur la base des informations connues, la tétracaïne est un anesthésique local de type ester, qui agit classiquement par blocage des canaux sodiques et inhibe ainsi la conduction nerveuse.

L'acrodermatite chronique atrophiante est une manifestation cutanée tardive de l'infection par *Borrelia* (maladie de Lyme), traitée par antibiotiques. La tétracaïne n'a aucune activité antimicrobienne ni anti-atrophique. **Aucun mécanisme plausible n'a donc été identifié.** Le score élevé (0,9993) provient du modèle TxGNN (apprentissage profond) et peut refléter des similitudes apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Ce constat vaut aussi pour les autres indications prédites (dermatomyosite néonatale, dermatomyosite amyopathique, bronchite, pneumopathie interstitielle de l'enfant associée à une connective, hydroa vacciniforme familial, syndrome de l'intestin irritable) : pour toutes, le score est élevé mais aucune donnée clinique ou bibliographique n'est disponible, et le niveau de preuve reste L5.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement pour l'acrodermatite chronique atrophiante.

À titre d'information, un essai porte sur une autre indication prédite (acné chéloïdienne de la nuque) :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02372786](https://clinicaltrials.gov/study/NCT02372786) | Phase 4 | Terminé | 30 | Comparaison en double aveugle d'une crème lidocaïne 7 %/tétracaïne 7 % et d'une crème lidocaïne/prilocaïne pour l'anesthésie locale lors d'un traitement laser (acné chéloïdienne de la nuque, détatouage). Il s'agit d'analgésie de procédure, non d'un traitement de la maladie. |

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement pour l'acrodermatite chronique atrophiante.

Pour mémoire, les publications recensées concernent d'autres indications prédites et illustrent surtout un signal de sécurité :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [27377616](https://pubmed.ncbi.nlm.nih.gov/27377616/) | 2017 | ECR | Br J Dermatol | Crème lidocaïne/tétracaïne vs lidocaïne/prilocaïne pour l'anesthésie locale lors de lasers (acné chéloïdienne de la nuque) : effet anesthésique de procédure uniquement |
| [11685003](https://pubmed.ncbi.nlm.nih.gov/11685003/) | 2001 | Cas clinique | Anesthesiology | Syndrome de la queue de cheval après tétracaïne intrarachidienne, suivi électromyographique à 20 ans |
| [30625770](https://pubmed.ncbi.nlm.nih.gov/30625770/) | 2009 | Cas clinique | Korean J Anesthesiol | Syndrome de la queue de cheval après rachianesthésie à la tétracaïne hyperbare |
| [20739341](https://pubmed.ncbi.nlm.nih.gov/20739341/) | 2010 | Cas clinique | Br J Radiol | Rehaussement de la queue de cheval à l'IRM après rachianesthésie combinée |
| [8982894](https://pubmed.ncbi.nlm.nih.gov/8982894/) | 1996 | Cas clinique | J Clin Anesth | Lésion du cône médullaire après rachianesthésie à la tétracaïne puis à la lidocaïne |
| [9033758](https://pubmed.ncbi.nlm.nih.gov/9033758/) | 1996 | Revue | Ann Fr Anesth Reanim | Neurotoxicité des agents administrés par voie intrathécale |
| [10876464](https://pubmed.ncbi.nlm.nih.gov/10876464/) | 2000 | Revue | AANA J | Symptômes neurologiques transitoires et rachianesthésie |
| [8017646](https://pubmed.ncbi.nlm.nih.gov/8017646/) | 1994 | Préclinique (nerf isolé) | Anesthesiology | Blocage de conduction irréversible à fortes concentrations d'anesthésiques locaux |
| [8024139](https://pubmed.ncbi.nlm.nih.gov/8024139/) | 1994 | Préclinique (animal) | Anesthesiology | Déficit sensitif sacré persistant après perfusion intrathécale chez le rat |

Ces travaux décrivent une relation **causale indésirable** (neurotoxicité) et non un potentiel thérapeutique.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61200510 | TETRACAINE 1 POUR CENT THEA, collyre en solution en récipient unidose | Collyre en solution | THEA | Active |
| 60539301 | DRILL MIEL ROSAT, pastille à sucer | Pastille | PIERRE FABRE MEDICAMENT | Active |
| 60665912 | DRILL SANS SUCRE ANIS MENTHE, pastille édulcorée à l'isomalt et à l'acésulfame de potassi… | Pastille | PIERRE FABRE MEDICAMENT | Active |
| 64626892 | DRILL SANS SUCRE, pastille édulcorée à l'aspartam et à l'isomalt | Pastille | PIERRE FABRE MEDICAMENT | Active |
| 67546088 | DRILL MIEL CITRON SANS SUCRE, pastille édulcorée à l'isomalt et à l'acésulfame potassique | Pastille | PIERRE FABRE MEDICAMENT | Active |
| 69635009 | DRILL, pastille à sucer | Pastille | PIERRE FABRE MEDICAMENT | Active |
| 60406856 | CANTALENE, comprimé à sucer | Comprimé à sucer | COOPER (ABRÉGÉ DE COOPERATION PHARMACEUTIQUE FRANCAISE) | Active |
| 63599951 | OTYLOL, solution pour instillation auriculaire | Solution pour instillation | BRIDOUX | Active |
| 64835493 | TRUE TEST 36, patch pour test épicutané | Patch(s) | SMARTPRACTICE DENMARK (DANEMARK) | Active |
| 63130270 | ELUDRIL, collutoire | Collutoire | PIERRE FABRE MEDICAMENT | Abrogée |
| 65558483 | DRILL CITRON MENTHE, pastille | Pastille | PIERRE FABRE MEDICAMENT | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-tetracaine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de TETRACAINE 1 POUR CENT THEA, collyre en solution en récipient unidose (code CIS 61200510), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Tous gestes nécessitant une anesthésie locale de la cornée et de la conjonctive, tels que :
> · tonométrie
> · examens par verre de contact
> · extraction des corps étrangers superficiels de la cornée et de la conjonctive.

Source : [TETRACAINE 1 POUR CENT THEA, collyre en solution en récipient unidose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61200510/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61200510 ; date d'AMM : 1977-10-06 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tetracaine-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations du modèle, et non texte de notice) : épilepsie, maladies rénales, hépatiques, de la vésicule biliaire, cardiaques et cardiovasculaires (dont arrêt cardiaque soudain et troubles de la conduction), insuffisance respiratoire, myasthénie grave et maladies de la jonction neuromusculaire, déficit en butyrylcholinestérase, hyperthyroïdie (maladie de Basedow, thyrotoxicose), ainsi que des affections oculaires (uvéite, maladies de l'iris et du corps ciliaire, panuvéite, infections oculaires, conjonctivite).
- **Interactions médicamenteuses** : 32 interactions recensées, dont deux de niveau majeur : l'acide nitreux et la bupivacaïne liposomale. Les interactions de niveau modéré concernent notamment :
  - d'autres anesthésiques locaux (lidocaïne, benzocaïne, cocaïne, proparacaïne, oxybuprocaïne, cinchocaïne) ;
  - des benzodiazépines (alprazolam, chlordiazépoxide, clobazam, clonazépam, acide clorazépique, diazépam, estazolam) ;
  - des sulfamides (sulfasalazine, sulfaméthoxazole).
  
  Une interaction mineure est signalée avec la hyaluronidase.
- **Signal de neurotoxicité** : syndrome de la queue de cheval et lésions du cône médullaire rapportés après administration intrathécale. L'absorption par les voies aériennes expose également à un risque de toxicité systémique.

Veuillez consulter la notice pour les informations de sécurité officielles : les mises en garde et contre-indications de la notice n'ont pas pu être obtenues.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et sans mécanisme plausible. Les données de sécurité de la notice manquent, ce qui bloque l'étape de criblage de sécurité.

<!-- review:begin fr-lic-20261106-tetracaine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La seule AMM française est annulée, et les données de sécurité de la notice manquent, ce qui bloque l'étape de criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tetracaine-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (ANSM) pour les mises en garde et contre-indications.
- Obtenir les données sur le mécanisme d'action (DrugBank).
- Établir un lien mécanistique crédible avec la nouvelle indication ou réorienter l'analyse vers un usage d'anesthésie de procédure en dermatologie, plus cohérent avec les données disponibles.
- Évaluer la compatibilité des voies d'administration (collyre disponible, voie cutanée requise).
- Traiter le signal de neurotoxicité intrathécale comme une alerte de sécurité et non comme une opportunité de repositionnement.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM aujourd'hui annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « a seule AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: tetracaine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01fba5f8-a60a-444c-9abd-299540b8815a) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de TETRACAINE 1 POUR CENT THEA, collyre en solution en récipient unidose est citée | Section sourcée ajoutée | [TETRACAINE 1 POUR CENT THEA, collyre en solution en récipient unidose — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61200510/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

