---
layout: default
title: Lidocaine
parent: Prédiction du modèle uniquement (L5)
nav_order: 452
evidence_level: L5
indication_count: 10
monitor_inn: "lidocaine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "papillary conjunctivitis", "rosacea conjunctivitis", "exposure keratitis", "atopic conjunctivitis", "conjunctival disorder", "nephrotic syndrome", "non-human animal disease", "tinea corporis", "sporadic idiopathic steroid-resistant nephrotic syndrome"]
last_modified_at: 2026-12-25
description: "Lidocaine : nouvelle indication prédite, Kératoconjonctivite épithéliale ponctuée (niveau de preuve L5). Indication d'origine : Le texte d'indication des AMM n'est pas renseigné dans les données co…"
---

# Lidocaine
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

## Lidocaïne : De la douleur et des affections cutanées à la prédiction « Kératoconjonctivite ponctuée épithéliale »
{: .text-alpha }

## Résumé en Une Phrase

La lidocaïne est un anesthésique local, dont les relations enregistrées dans le graphe de connaissances concernent notamment la dermatite, les névralgies (dont la névralgie post-zostérienne), les hémorroïdes et la gale.
Le modèle TxGNN prédit en premier rang la **kératoconjonctivite épithéliale ponctuée**, mais sans aucune preuve réelle (**0 essai clinique**, **0 publication**) ; le sujet le mieux documenté parmi les prédictions est le **trouble de la conjonctive** (2 essais cliniques et de nombreuses publications, essentiellement indirects).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Le texte d'indication des AMM n'est pas renseigné dans les données compilées ; les usages connus proviennent uniquement de relations du graphe de connaissances (dermatite, névralgie, hémorroïdes, gale, etc.) |
| Nouvelle Indication Prédite | Kératoconjonctivite épithéliale ponctuée |
| Score de Prédiction TxGNN | 0,9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 18) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Lidocaine (traduction non officielle) : « Le chlorhydrate de lidocaïne exerce un effet antiarythmique en augmentant le seuil de stimulation électrique du ventricule pendant la diastole. Aux doses thérapeutiques habituelles, le chlorhydrate de lidocaïne ne produit aucune modification de la contractilité myocardique, de la pression artérielle systémique ou de la période réfractaire absolue. » Texte original en anglais : "Lidocaine hydrochloride exerts an antiarrhythmic effect by increasing the electrical stimulation threshold of the ventricle during diastole. In usual therapeutic doses, lidocaine hydrochloride produces no change in myocardial contractility, in systemic arterial pressure, or in absolute refractory period." ([DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0), version du 2026-02-20 ; consulté le 2026-11-19). Sur la base des informations connues, la lidocaïne est un anesthésique local de type bloqueur des canaux sodiques, ce qui peut soulager la douleur et la transmission sensitive à la surface de l'œil.

Le score de la prédiction provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ; la relation entre les usages connus (douleur neuropathique, dermatite, prurit) et la prédiction est au mieux symptomatique. La kératoconjonctivite épithéliale ponctuée est le plus souvent inflammatoire ou infectieuse (par exemple adénovirale) : la lidocaïne n'agirait pas sur la cause. Les anesthésiques topiques comportent en outre un risque de toxicité épithéliale cornéenne.

Le score très élevé du modèle reste une prédiction pure, sans étude pour la soutenir. Il en va de même pour les autres prédictions (conjonctivite papillaire, conjonctivite rosacée, syndrome néphrotique), dont plusieurs sont probablement des artefacts du modèle.

## Preuves d'Essais Cliniques

Aucun essai clinique n'est enregistré pour la kératoconjonctivite épithéliale ponctuée, indication prédite de rang 1.

À titre indicatif, voici les essais associés à la prédiction de rang 6 (trouble de la conjonctive). Ils concernent l'anesthésie procédurale et non le traitement d'une maladie conjonctivale :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT05978687](https://clinicaltrials.gov/study/NCT05978687) | Phase 4 | Terminé | 41 | Gel de lidocaïne versus injection sous-conjonctivale lors de l'exérèse de ptérygion |
| [NCT01350024](https://clinicaltrials.gov/study/NCT01350024) | Non applicable | Terminé | 34 | Comparaison de la douleur postopératoire avec deux types d'anesthésie locale en chirurgie du ptôsis |

## Preuves de la Littérature

Aucune littérature disponible pour la kératoconjonctivite épithéliale ponctuée. Pour la prédiction de rang 6, la littérature concerne surtout l'anesthésie en chirurgie oculaire et les céphalées SUNCT/SUNA (rapprochement fondé sur le seul nom) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [18989343](https://pubmed.ncbi.nlm.nih.gov/18989343/) | 2009 | Essai randomisé | Eye | Gel de lidocaïne versus collyre de tétracaïne comme seul anesthésique en chirurgie du ptérygion primaire |
| [29135709](https://pubmed.ncbi.nlm.nih.gov/29135709/) | 2018 | Étude pilote | Cornea | Injection sous-conjonctivale versus gel de lidocaïne à 2 % ou 5 % en chirurgie du ptérygion |
| [15799734](https://pubmed.ncbi.nlm.nih.gov/15799734/) | 2005 | Étude clinique | Acta Ophthalmol Scand | Efficacité du gel de lidocaïne à 2 % en chirurgie du ptérygion |
| [16954710](https://pubmed.ncbi.nlm.nih.gov/16954710/) | 2006 | Étude clinique | Ophthalmologica | Soulagement de la douleur après chirurgie du ptérygion avec lidocaïne visqueuse |
| [37819721](https://pubmed.ncbi.nlm.nih.gov/37819721/) | 2023 | Préclinique | JCI Insight | Association nerf–cellules caliciformes favorisant la conjonctivite allergique |
| [19250287](https://pubmed.ncbi.nlm.nih.gov/19250287/) | 2009 | Revue (sécurité) | Cephalalgia | Effets indésirables neuropsychiatriques de la lidocaïne dans les céphalées |

## Informations de Marché en France

La liste ci-dessous est partielle (au moins 20 AMM). Les textes d'indication ne sont pas renseignés dans les données compilées.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63572616 | MESOCAÏNE 50 mg/5 ml, solution injectable | Solution injectable | LABORATOIRES ETHYPHARM | Active |
| 66290522 | LIDOCAINE AGUETTANT 20 mg/ml SANS CONSERVATEUR, solution injectable | Solution injectable | AGUETTANT | Active |
| 65191044 | XYLOCONTACT, crème pour usage dentaire | Crème pour usage dentaire | PRODUITS DENTAIRES PIERRE ROLLAND | Active |
| 65538840 | VERSATIS 700 mg, emplâtre médicamenteux | Emplâtre médicamenteux(se) | LABORATOIRES GRUNENTHAL | Active |
| 61164434 | LIDOCAÏNE KABI 20 mg/ml, solution injectable | Solution injectable | FRESENIUS KABI FRANCE | Active |
| 68001023 | LIDOCAINE AGUETTANT 10 mg/ml SANS CONSERVATEUR, solution injectable | Solution injectable | AGUETTANT | Active |
| 65528593 | XYLOCARD 20 mg/ml INTRAVEINEUX, solution injectable | Solution injectable | ASPEN PHARMA TRADING (IRLANDE) | Active |
| 69452417 | LIDOCAINE CHLORHYDRATE RENAUDIN 20 mg/mL, solution pour injection/perfusion | Solution pour injection ou pour perfusion | LABORATOIRE RENAUDIN | Active |
| 62793992 | LIDOCAÏNE KABI 10 mg/mL, solution injectable | Solution injectable | FRESENIUS KABI FRANCE | Active |
| 68563133 | RYLIGENCY 20 mg/mL, solution injectable en seringue préremplie | Solution injectable | AGUETTANT | Active |
| 69937299 | LIDOCAINE AGUETTANT 5 mg/ml SANS CONSERVATEUR, solution injectable | Solution injectable | AGUETTANT | Active |
| 63794766 | ANESDERM 5 %, crème | Crème | PIERRE FABRE MEDICAMENT | Active |
| 63085761 | LIDOCAINE/PRILOCAINE AGUETTANT 5 %, crème | Crème | AGUETTANT | Active |
| 64746219 | LIDOCAINE/PRILOCAINE ZENTIVA 5 %, crème | Crème | ZENTIVA FRANCE | Active |
| 62227058 | LIDOCAÏNE 10 mg/ml ADRENALINE 0,005 mg/ml AGUETTANT, solution injectable | Solution injectable | AGUETTANT | Active |
| 68687526 | XOGEL 50 mg/1,5 mg par g, gel gingival | Gel | SEPTODONT | Active |
| 60832521 | XYLONOR, 50 mg/1,5 mg par mL, solution dentaire | Solution | SEPTODONT | Active |
| 65934455 | LIDOCAINE/PRILOCAINE ZENTIVA 5 %, pansement adhésif cutané | Pansement adhésif(ve) | ZENTIVA FRANCE | Active |
| 62631549 | LIDOCAINE ARROW 10 mg/ml SANS CONSERVATEUR, solution injectable | Solution injectable | EUGIA PHARMA (MALTA) (MALTE) | Archivée |
| 62471742 | LIDOCAINE ARROW 20 mg/ml SANS CONSERVATEUR, solution injectable | Solution injectable | EUGIA PHARMA (MALTA) (MALTE) | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-lidocaine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LIDOCAÏNE KABI 20 mg/ml, solution injectable (code CIS 61164434), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Anesthésie locale destinée à l’infiltration pariétale, l’anesthésie régionale (bloc nerveux mineur et majeur), pour les voies péridurales et caudales, l’anesthésie dentaire seule ou en combinaison avec l’adrénaline.

Source : [LIDOCAÏNE KABI 20 mg/ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61164434/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61164434 ; date d'AMM : 2018-06-29 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-lidocaine-1 -->

## Considérations de Sécurité

- **Contre-indications relevées dans le graphe de connaissances** (relations du graphe, et non texte de la notice) : hypertension, insuffisance hépatique, épilepsie, maladie rénale, cirrhose, glaucome à angle ouvert, insuffisance surrénalienne, hypothyroïdie, ostéoporose, troubles psychotiques, infections fongiques, gastrite, entre autres.
- **Interactions médicamenteuses** : 534 interactions recensées. Parmi les principales, le bupropion (majeure) ; l'aprépitant, la cimétidine, l'acide obéticholique, la morphine liposomale, le polyéthylène glycol avec électrolytes, l'acide picosulfurique et le sulfate de sodium (modérées).
- **Points de vigilance issus de la littérature** : risque de méthémoglobinémie en cas d'association d'anesthésiques topiques et de co-trimoxazole chez un enfant néphrotique ; modification de la fixation protéique en cas de maladie rénale ; effets neuropsychiatriques et cardiaques en administration intraveineuse ; toxicité épithéliale cornéenne potentielle des anesthésiques topiques oculaires.

Pour le reste, veuillez consulter la notice : les mises en garde et contre-indications issues des notices ne sont pas disponibles dans les données compilées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction de rang 1 (kératoconjonctivite épithéliale ponctuée) n'a ni essai clinique ni publication : le niveau de preuve est L5. Pour le trouble de la conjonctive, les études portent sur l'anesthésie procédurale et ne démontrent pas un traitement de la maladie.

**Pour avancer, les éléments suivants sont nécessaires :**
- Les mises en garde et contre-indications issues des notices (ANSM) pour mener le criblage de sécurité
- Les données détaillées sur le mécanisme d'action
- Des études directes de la lidocaïne dans la pathologie conjonctivo-cornéenne visée, avec évaluation de la tolérance épithéliale
- La vérification de la compatibilité des voies d'administration et des formes disponibles avec un usage ophtalmique

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LIDOCAÏNE KABI 20 mg/ml, solution injectable est citée | Section sourcée ajoutée | [LIDOCAÏNE KABI 20 mg/ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61164434/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

