---
layout: default
title: Brodalumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 117
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Brodalumab : nouvelle indication prédite, Strongyloïdose (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM"
monitor_inn: "BRODALUMAB"
predicted_indications: ["strongyloidiasis", "eye disease", "vitamin deficiency disorder", "von Hippel anomaly", "chronic relapsing inflammatory optic neuropathy", "optic perineuritis", "isolated optic neuritis", "recurrent idiopathic neuroretinitis", "episcleritis periodica fugax", "nodular episcleritis"]
---

# Brodalumab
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

## Brodalumab : De l'indication originale non documentée à la strongyloïdose
{: .text-alpha }

## Résumé en Une Phrase

Brodalumab est un anticorps monoclonal antagoniste du récepteur A de l'interleukine-17 (IL-17RA). Les données réglementaires compilées pour ce rapport ne précisent pas son indication originale.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **strongyloïdose**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette prédiction, et la direction biologique est douteuse.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM |
| Nouvelle Indication Prédite | Strongyloïdose |
| Score de Prédiction TxGNN | 0,9984 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Brodalumab bloque le récepteur IL-17RA, ce qui inhibe la signalisation de plusieurs cytokines de la famille IL-17. Cette voie participe à l'immunité des muqueuses et à la défense contre certains pathogènes, y compris les helminthes.

Cependant, la prédiction paraît peu plausible sur le plan biologique. Le contrôle de *Strongyloides* repose surtout sur la réponse Th2 (IL-4, IL-5, IL-13, éosinophiles). Bloquer IL-17RA ne devrait pas traiter l'infection et pourrait même altérer modestement la défense de l'hôte. Le score élevé vient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ; il n'a aucun appui clinique ni bibliographique. Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Brodalumab (traduction non officielle) : « Le brodalumab est un anticorps monoclonal humain de type IgG2 qui se lie sélectivement à l'IL-17RA humain et inhibe ses interactions avec les cytokines IL-17A, IL-17F, IL-17C, l'hétérodimère IL-17A/F et IL-25. L'IL-17RA est une protéine exprimée à la surface cellulaire et constitue un composant indispensable des complexes récepteurs utilisés par de multiples cytokines de la famille IL-17. » Texte original en anglais : "Brodalumab is a human monoclonal IgG2 antibody that selectively binds to human IL-17RA and inhibits its interactions with cytokines IL-17A, IL-17F, IL-17C, IL-17A/F heterodimer, and IL-25. IL-17RA is a protein expressed on the cell surface and is a required component of receptor complexes utilized by multiple IL-17 family cytokines." ([DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688), version du 2026-05-28 ; consulté le 2026-11-19). La relation avec l'indication originale n'a pas pu être évaluée, celle-ci n'étant pas renseignée.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour la strongyloïdose.

À titre informatif, pour la deuxième prédiction (« maladie oculaire »), trois publications ont été retrouvées, sans soutien d'une efficacité :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [42576218](https://pubmed.ncbi.nlm.nih.gov/42576218/) | 2026 | Préclinique (modèle animal) | J Transl Med | Le blocage d'IL-17R par brodalumab limite la parodontite expérimentale (non oculaire) |
| [41770262](https://pubmed.ncbi.nlm.nih.gov/41770262/) | 2026 | Rapport de cas | Rheumatol Int | Maladie de Behçet survenue comme réaction paradoxale après l'initiation de brodalumab |
| [41916603](https://pubmed.ncbi.nlm.nih.gov/41916603/) | 2026 | Analyse de pharmacovigilance | Can J Ophthalmol | Analyse des uvéites rapportées avec des médicaments systémiques, suggérant un signal de sécurité plutôt qu'un bénéfice |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65620419 | KYNTHEUM 210 mg, solution injectable en seringue préremplie | Solution injectable | LEO PHARMA A/S (DANEMARK) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-brodalumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de KYNTHEUM 210 mg, solution injectable en seringue préremplie (code CIS 65620419), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Kyntheum est indiqué dans le traitement du psoriasis en plaques modéré à sévère chez l’adulte qui nécessite un traitement systémique.

Source : [KYNTHEUM 210 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/kyntheum-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65620419 ; date d'AMM : 2017-07-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-brodalumab-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie de Crohn, maladie inflammatoire chronique de l'intestin, colite de Crohn.
- **Interactions médicamenteuses** : 68 interactions recensées. Parmi celles listées :
  - **Majeures** : adalimumab, baricitinib, certolizumab pegol, vaccin BCG (souche Tice, vivant).
  - **Modérées** : roflumilast, alemtuzumab, anakinra, canakinumab, alefacept, ainsi que plusieurs vaccins ou agents vivants (anthrax, adénovirus type 4, choléra, *Candida albicans*, anatoxine tétanique, *Bifidobacterium longum infantis*).
  - **Mineures** : sels de zinc (acétate, gluconate, sulfate, chlorure).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, avec un mécanisme biologiquement douteux.
- Les autres prédictions du top 10 (maladie oculaire, névrites optiques, épisclérites, etc.) sont également en Hold : preuves absentes ou très faibles, certaines suggérant même un signal de sécurité.

<!-- review:begin fr-lic-20261106-brodalumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, avec un mécanisme biologiquement douteux. De plus, l'AMM française est annulée et le profil de sécurité n'est pas documenté. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-brodalumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Indication originale documentée
- Données précliniques ou cliniques spécifiques à la strongyloïdose, ou choix d'une indication plus plausible sur le plan mécanistique
- Évaluation de la compatibilité des voies d'administration et de la similarité avec l'indication originale

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée et le profil de sécurité n'est pas documenté » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de KYNTHEUM 210 mg, solution injectable en seringue préremplie est citée | Section sourcée ajoutée | [KYNTHEUM 210 mg, solution injectable en seringue préremplie — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/kyntheum-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

