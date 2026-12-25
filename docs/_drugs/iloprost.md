---
layout: default
title: Iloprost
parent: Prédiction du modèle uniquement (L5)
nav_order: 390
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "ILOPROST"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "pulmonary arteriovenous malformation (disease)", "diffuse alopecia areata"]
description: "Iloprost : nouvelle indication prédite, Hypotrichose simplex du cuir chevelu (hypotrichosis simplex of the scalp) (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 3)"
---

# Iloprost
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Iloprost: Hypotrichose simplex du cuir chevelu (hypotrichosis simplex of the scalp)
{: .text-alpha }

## Résumé en Une Phrase

Iloprost est un analogue de la prostacycline, initialement utilisé pour le traitement de l'hypertension artérielle pulmonaire (HTAP).
Le modèle TxGNN prédit en première position qu'il pourrait être efficace pour l'**hypotrichose simplex du cuir chevelu**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette prédiction.
En revanche, des sous-groupes de l'HTAP (notamment l'HTAP associée aux cardiopathies congénitales et aux connectivites) disposent de publications, ce qui en fait des pistes plus crédibles.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hypotrichose simplex du cuir chevelu (hypotrichosis simplex of the scalp) |
| Score de Prédiction TxGNN | 0.9945 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Iloprost (traduction non officielle) : « L'iloprost est un analogue synthétique de la prostacycline PGI 2. L'iloprost est un vasodilatateur et inhibe l'agrégation plaquettaire. » Texte original en anglais : "Iloprost is a synthetic analog of prostacyclin PGI 2. Iloprost is a vasodilator and inhibits platelet aggregation." ([DailyMed: Aurlumyn (iloprost) prescribing information, BTG International Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34036fc0-6832-d066-e063-6394a90a18a4), version du 2026-08-13 ; consulté le 2026-11-19). D'après les connaissances générales, l'iloprost est un analogue stable de la prostacycline : il active les récepteurs IP, augmente l'AMPc, provoque une vasodilatation, inhibe l'agrégation plaquettaire et exerce des effets antiprolifératifs. C'est la base de son usage dans l'HTAP.

Pour l'hypotrichose simple du cuir chevelu, **aucun lien mécanistique direct n'est établi**. Il s'agit d'un trouble génétique du follicule pileux (variants de CDSN, APCDD1, RPL21). Une amélioration théorique de la perfusion du cuir chevelu ne suffit pas à justifier un effet sur une maladie d'origine génétique. Le score élevé (0.9945) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, non une preuve biologique ou clinique.

Les autres prédictions à score élevé se répartissent en deux groupes :
- **Sous-groupes de l'HTAP** (cardiopathies congénitales, connectivites, schistosomiase, VIH, anémie hémolytique chronique) : mécanisme plausible, mais il s'agit davantage d'une extension de sous-population que d'un véritable repositionnement.
- **Affections non vasculaires** (hypotrichose congénitale avec milia, alopécie areata diffuse, malformation artérioveineuse pulmonaire) : aucun mécanisme soutenu. Pour la malformation artérioveineuse pulmonaire, un vasodilatateur pourrait même aggraver le shunt ou l'hypoxémie.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement pour l'hypotrichose simplex du cuir chevelu.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour l'hypotrichose simplex du cuir chevelu.

À titre de comparaison, les prédictions en HTAP disposent de publications (indirectes pour la prédiction principale) :

| Indication prédite | Niveau de preuve | Publications notables |
|------|------|------|
| HTAP associée aux cardiopathies congénitales (rang 3) | L3 | Étude croisée en double aveugle contre placebo sur l'iloprost nébulisé dans le syndrome d'Eisenmenger ([31371115](https://pubmed.ncbi.nlm.nih.gov/31371115/), 2020, pilote) ; cohortes sur l'iloprost inhalé chez l'enfant ([29426959](https://pubmed.ncbi.nlm.nih.gov/29426959/), [24729548](https://pubmed.ncbi.nlm.nih.gov/24729548/)) ; effet sur la fonction ventriculaire droite ([27492657](https://pubmed.ncbi.nlm.nih.gov/27492657/)) |
| HTAP associée aux connectivites (rang 5) | L3 | Résultats à long terme de l'iloprost intraveineux à domicile ([27651181](https://pubmed.ncbi.nlm.nih.gov/27651181/), 2017, cohorte) ; revues ([37765060](https://pubmed.ncbi.nlm.nih.gov/37765060/), [18035518](https://pubmed.ncbi.nlm.nih.gov/18035518/)) ; étude préclinique sur la fibrose ventriculaire droite ([25261325](https://pubmed.ncbi.nlm.nih.gov/25261325/)) |
| HTAP associée à la schistosomiase (rang 6) | L4 | Une seule étude pédiatrique générale, non spécifique ([24729548](https://pubmed.ncbi.nlm.nih.gov/24729548/)) |
| HTAP associée au VIH (rang 7) | L4 | Revues générales sans données spécifiques à l'iloprost ([17195895](https://pubmed.ncbi.nlm.nih.gov/17195895/), [14720012](https://pubmed.ncbi.nlm.nih.gov/14720012/)) |

Aucun essai de phase 3 n'est identifié dans les données compilées pour ces sous-groupes.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69133241 | ILOPROST TEVA 100 microgrammes/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | TEVA (PAYS-BAS) | Active |
| 64341103 | ILOPROST ZENTIVA 100 microgrammes/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | ZENTIVA FRANCE | Active |
| 62386427 | ILOMEDINE 0,1 mg/1 ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | BAYER HEALTHCARE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-iloprost-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ILOMEDINE 100 microgrammes/mL, solution à diluer pour perfusion (code CIS 62386427), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement de l'ischémie chronique sévère des membres inférieurs chez les patients ayant un risque d'amputation et chez lesquels la revascularisation par chirurgie ou angioplastie a échoué ou n'est pas indiquée après confrontation médico-radio-chirurgicale.
> · Traitement des phénomènes de Raynaud sévères avec troubles trophiques en évolution.

Source : [ILOMEDINE 100 microgrammes/mL, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62386427/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62386427 ; date d'AMM : 1992-06-16 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-iloprost-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : insuffisance hépatique, bronchopneumopathie chronique obstructive (dont forme sévère à début précoce), troubles hypotenseurs, œdème pulmonaire, maladie bronchique.
- **Interactions médicamenteuses** : 100 interactions recensées. Les principales, de niveau modéré, concernent l'épinéphrine, l'acide acétylsalicylique, les inhibiteurs du SGLT2 (canagliflozine, dapagliflozine, empagliflozine, ertugliflozine), l'insuline humaine inhalée, le mannitol, l'éphédrine, la fenfluramine, la dexfenfluramine, la glycérine, la papavérine et la sibutramine. Quelques interactions de niveau inconnu concernent le calcitriol, le pantoprazole, la morphine, la metformine et l'oméprazole.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles, qui n'ont pas pu être obtenues.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction principale (hypotrichose simplex du cuir chevelu) repose uniquement sur le modèle (L5), sans essai, sans publication ni lien mécanistique plausible pour une maladie génétique du follicule pileux.
- Les pistes les plus défendables sont des sous-groupes de l'HTAP (cardiopathies congénitales et connectivites, niveau L3, recommandation « question de recherche »), qui relèvent d'une extension de l'indication d'origine plutôt que d'un repositionnement.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice officielle de l'ANSM (mises en garde, contre-indications), un manque bloquant pour toute évaluation de sécurité.
- Obtenir les données sur le mécanisme d'action (DrugBank).
- Vérifier le statut réglementaire.
- Pour l'HTAP associée aux cardiopathies congénitales ou aux connectivites : examiner la littérature en texte intégral et définir un protocole d'essai de phase 2/3.
- Évaluer la compatibilité des voies d'administration (perfusion disponible en France ; voie inhalée ou topique non documentée).

<!-- review:begin fr-lic-20261106-iloprost-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérifier le statut réglementaire, car les 3 AMM françaises sont annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-iloprost-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « car les 3 AMM françaises sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Aurlumyn (iloprost) prescribing information, BTG International Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34036fc0-6832-d066-e063-6394a90a18a4) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ILOMEDINE 100 microgrammes/mL, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [ILOMEDINE 100 microgrammes/mL, solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62386427/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

