---
layout: default
title: Elbasvir
parent: Preuves modérées (L3-L4)
nav_order: 274
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-24
description: "Elbasvir : nouvelle indication prédite, Infection par le virus de l'hépatite B (niveau de preuve L4). Indication d'origine : Infection chronique par le virus de l'hépatite C"
monitor_inn: "ELBASVIR"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Elbasvir
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **10** 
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

## Elbasvir : De l'hépatite C chronique à l'infection par le virus de l'hépatite B
{: .text-alpha }

## Résumé en Une Phrase

Elbasvir est un inhibiteur de la protéine virale NS5A, initialement utilisé dans le traitement de l'infection chronique par le virus de l'hépatite C, en association avec le grazoprévir.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**infection par le virus de l'hépatite B**, mais cette prédiction repose sur **2 essais cliniques** et **17 publications**, qui portent tous sur l'hépatite C et n'apportent aucune preuve directe pour l'hépatite B.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Infection chronique par le virus de l'hépatite C |
| Nouvelle Indication Prédite | Infection par le virus de l'hépatite B |
| Score de Prédiction TxGNN | 0,9971 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

Remarque : le texte de l'indication approuvée n'est pas renseigné dans l'AMM française. L'indication originale n'est donc pas disponible sur cette page.

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Elbasvir est (traduction non officielle) : « Inhibiteur de la protéine non structurale 5A ». Texte original en anglais : "Nonstructural protein 5A inhibitor" ([ChEMBL CHEMBL3039514 (elbasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039514), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances établies, elbasvir est un inhibiteur de la protéine NS5A du virus de l'hépatite C. Il est associé au grazoprévir (inhibiteur de la protéase NS3/4A) dans la spécialité Zepatier. Son efficacité dans l'hépatite C chronique est bien documentée.

Le lien mécanistique avec l'hépatite B est **faible** : le virus de l'hépatite B ne possède pas d'homologue de NS5A. Le score élevé du modèle reflète probablement la proximité, dans le réseau de connaissances, entre des virus à tropisme hépatique, plutôt qu'une raison pharmacologique précise.

À noter, d'autres pistes du même classement sont plus étayées. Pour l'**hépatite E**, une étude précliniq​ue in vitro de 2026 rapporte qu'elbasvir inhibe l'internalisation du virus et, associé à la ribavirine, obtient une suppression virale durable. C'est la seule donnée antivirale directe en dehors de l'hépatite C, mais il s'agit d'un rapport isolé, sans essai clinique, qui nécessite une réplication indépendante.

---

## Preuves d'Essais Cliniques

Les deux essais associés à l'hépatite B concernent l'hépatite C ou une autre pathologie. Ils n'évaluent pas elbasvir dans l'hépatite B et ne fournissent donc aucune preuve directe.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02940496](https://clinicaltrials.gov/study/NCT02940496) | Phase 2 | Terminé | 15 | Pembrolizumab en deuxième ligne dans le carcinome hépatocellulaire, chez des patients VHC positifs ou négatifs. Ne teste pas elbasvir. |
| [NCT02115321](https://clinicaltrials.gov/study/NCT02115321) | Phase 2/3 | Terminé | 40 | Association grazoprévir + elbasvir dans l'hépatite C de génotype 1, 4 ou 6 avec cirrhose et insuffisance hépatique Child-Pugh B. Porte sur le VHC, pas sur le VHB. |

---

## Preuves de la Littérature

Aucune publication retenue ne teste elbasvir contre le virus de l'hépatite B. Voici les plus pertinentes parmi les références associées.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [26904396](https://pubmed.ncbi.nlm.nih.gov/26904396/) | 2016 | Revue | Acta Pharm Sin B | Revue des antiviraux à action directe anti-VHC. Le VHB n'est cité que par comparaison. |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Revue | Clin Pharmacokinet | Considérations pharmacocinétiques et pharmacodynamiques des traitements de l'hépatite C. |
| [25529080](https://pubmed.ncbi.nlm.nih.gov/25529080/) | 2015 | Revue | Liver Int | Éradication du VHC et guérison du VHB. Aucun résumé disponible. |
| [34902265](https://pubmed.ncbi.nlm.nih.gov/34902265/) | 2022 | Cohorte | Antimicrob Agents Chemother | Grazoprévir/elbasvir chez des transplantés hépatiques ou rénaux avec VHC de génotype 1b. |
| [32039536](https://pubmed.ncbi.nlm.nih.gov/32039536/) | 2020 | Étude en vie réelle | J Viral Hepat | Expérience taïwanaise de grazoprévir/elbasvir, centrée sur les effets indésirables hépatiques et rénaux. |
| [30964552](https://pubmed.ncbi.nlm.nih.gov/30964552/) | 2019 | Préclinique/Virologie | Hepatology | Voies évolutives de la résistance du VHC aux inhibiteurs de protéase. |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66198173 | ZEPATIER 50 mg/100 mg, comprimé pelliculé | Comprimé pelliculé | MERCK SHARP & DOHME (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

## Cytotoxicité

Elbasvir est un antiviral et non un médicament antinéoplasique. Cette section est donc omise.

---

## Considérations de Sécurité

**Interactions Médicamenteuses** : 15 interactions ont été identifiées. Une est de niveau **majeur** et 14 sont de niveau modéré.

- **Majeure** : ozanimod
- **Modérées** : warfarine, dicoumarol, bétrixaban, lusutrombopag, metréleptine, griséofulvine, élagolix, somatrem, somatropine, alpélisib, aminoglutéthimide, binimétinib, ivosidénib, talazoparib

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations de sécurité.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour l'hépatite B repose uniquement sur le modèle : les essais et publications concernent l'hépatite C, et aucun lien mécanistique crédible n'existe (pas d'homologue de NS5A chez le VHB).

<!-- review:begin fr-lic-20261106-elbasvir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour l'hépatite B repose uniquement sur le modèle : les essais et publications concernent l'hépatite C, et aucun lien mécanistique crédible n'existe (pas d'homologue de NS5A chez le VHB). De plus, l'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-elbasvir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données de sécurité de la notice (mises en garde et contre-indications), qui bloquent l'étape de criblage de sécurité
- Les données détaillées sur le mécanisme d'action
- Des études précliniques in vitro du VHB pour tester l'activité d'elbasvir
- Une réplication indépendante de la piste hépatite E, puis une confirmation in vivo, si l'on souhaite explorer une indication alternative mieux étayée

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL3039514 (elbasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039514) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

