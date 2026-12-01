---
layout: default
title: Glecaprevir
parent: Prédiction du modèle uniquement (L5)
nav_order: 364
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "glecaprevir"
predicted_indications: ["HIV infectious disease", "hepatitis B virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Glecaprevir : nouvelle indication prédite, Infection par le VIH (HIV infectious disease) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Glecaprevir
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

## Glecaprevir: Infection par le VIH (HIV infectious disease)
{: .text-alpha }

## Résumé en Une Phrase

Le glécaprévir est un inhibiteur de la protéase NS3/4A du virus de l'hépatite C, utilisé en association fixe avec le pibrentasvir (MAVIRET).
Le modèle TxGNN prédit qu'il pourrait être utile dans l'**infection par le VIH (HIV infectious disease)**, mais les données compilées pour ce rapport ne montrent aucune étude évaluant un effet sur le VIH lui-même : les essais et publications concernent l'hépatite C chez des patients co-infectés VIH/VHC. Le niveau de preuve est donc **L5**.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Infection par le VIH (HIV infectious disease) |
| Score de Prédiction TxGNN | 0.9987 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Glecaprevir est (traduction non officielle) : « Inhibiteur de la sérine protéase NS3/NS4A du virus de l'hépatite C ». Texte original en anglais : "Hepatitis C virus serine protease, NS3/NS4A inhibitor" ([ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le glécaprévir inhibe la protéase NS3/4A du VHC et est associé au pibrentasvir, un inhibiteur de NS5A.

Le lien mécanistique avec le VIH est faible. La protéase du VIH est une protéase aspartique distincte de la protéase à sérine NS3/4A du VHC, et aucune activité anti-VIH du glécaprévir n'est établie. Les essais cités incluent des patients co-infectés VIH/VHC, mais mesurent la guérison de l'hépatite C et non le traitement du VIH. Il s'agit donc d'une indication VHC chez une population co-infectée, et non d'un véritable repositionnement vers le VIH. Le score élevé reflète probablement la proximité dans le réseau entre antiviraux du VHC et du VIH plutôt qu'un effet antiviral direct sur le VIH.

---

## Preuves d'Essais Cliniques

Aucun de ces essais ne teste l'efficacité sur le VIH ; le critère principal est la réponse virologique soutenue pour le VHC.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02738138](https://clinicaltrials.gov/study/NCT02738138) | Phase 3 | Terminé | 153 | EXPEDITION-2 : glécaprévir/pibrentasvir dans l'hépatite C chronique avec co-infection VIH-1 ; critère VHC |
| [NCT03222583](https://clinicaltrials.gov/study/NCT03222583) | Phase 3 | Terminé | 546 | Étude contrôlée contre placebo chez des adultes asiatiques non cirrhotiques avec ou sans co-infection VIH |
| [NCT03235349](https://clinicaltrials.gov/study/NCT03235349) | Phase 3 | Terminé | 160 | Adultes asiatiques avec cirrhose compensée, avec ou sans co-infection VIH ; critère VHC |
| [NCT02634008](https://clinicaltrials.gov/study/NCT02634008) | Phase 3 | Terminé | 83 | Étude pilote d'antiviraux à action directe dans l'hépatite C récemment acquise, avec ou sans VIH |
| [NCT04042740](https://clinicaltrials.gov/study/NCT04042740) | Phase 2 | Terminé | 45 | PURGE-C : 4 semaines de glécaprévir/pibrentasvir dans l'hépatite C aiguë, avec ou sans VIH-1 |
| [NCT03823911](https://clinicaltrials.gov/study/NCT03823911) | Phase 4 | Terminé | 87 | Risque cardiovasculaire après éradication du VHC chez des patients VIH/VHC |
| [NCT07040319](https://clinicaltrials.gov/study/NCT07040319) | Phase 1/2 | En recrutement | 30 | Pharmacocinétique et sécurité pendant la grossesse chez des femmes avec hépatite C, avec ou sans VIH |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [37671831](https://pubmed.ncbi.nlm.nih.gov/37671831/) | 2023 | Cohorte | J Antimicrob Chemother | Réponse au glécaprévir/pibrentasvir en pratique clinique chez des patients co-infectés VIH/VHC |
| [39697370](https://pubmed.ncbi.nlm.nih.gov/39697370/) | 2024 | Cohorte | Clin Exp Hepatol | Efficacité et sécurité du glécaprévir/pibrentasvir chez des patients VIH/VHC sous bictégravir/emtricitabine/ténofovir alafénamide |
| [31504702](https://pubmed.ncbi.nlm.nih.gov/31504702/) | 2020 | Interactions médicamenteuses | J Infect Dis | Interactions du glécaprévir/pibrentasvir avec les antirétroviraux du VIH |
| [31284039](https://pubmed.ncbi.nlm.nih.gov/31284039/) | 2019 | Revue systématique / méta-analyse | Int J Antimicrob Agents | Efficacité et sécurité dans l'hépatite C chronique (génotypes 1-6) ; RVS12 globale de 97,8 % |
| [41297677](https://pubmed.ncbi.nlm.nih.gov/41297677/) | 2026 | Phase IIIb à bras unique | J Hepatol | Traitement de 8 semaines dans l'hépatite C aiguë |
| [30499343](https://pubmed.ncbi.nlm.nih.gov/30499343/) | 2019 | Revue | Future Microbiol | Glécaprévir/pibrentasvir dans l'hépatite C chronique |

---

## Informations de Marché en France

Le glécaprévir est commercialisé en France sous forme d'association fixe avec le pibrentasvir. Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261201s-glecaprevir-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Deux autorisations de mise sur le marché sont valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-glecaprevir-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62685529 | MAVIRET 50 mg/20 mg, granulés enrobés en sachet | Granulés enrobé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 63052124 | MAVIRET 100 mg/40 mg, comprimé pelliculé | Comprimé pelliculé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

## Considérations de Sécurité

**Interactions médicamenteuses** : 57 interactions sont recensées. Parmi les principales :
- **Majeures** : rosuvastatine, simvastatine, édoxaban
- **Modérées** : dexaméthasone, ésoméprazole, oméprazole, cobicistat, apixaban, bétrixaban, déférasirox, métréleptine, naldémédine, troglitazone, lusutrombopag, révéfénacine, griséofulvine
- **Mineures** : fidaxomicine, naloxégol, prucalopride, indacatérol

Veuillez consulter la notice pour les informations sur les mises en garde et contre-indications.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Aucune étude citée ne porte directement sur l'infection par le VIH : les essais et publications évaluent la guérison de l'hépatite C chez des patients co-infectés. Le niveau de preuve est L5 et il n'existe pas de lien mécanistique plausible entre un inhibiteur de la protéase NS3/4A du VHC et le VIH.

**Pour avancer, les éléments suivants sont nécessaires :**
- Des données précliniques *in vitro* démontrant une éventuelle activité antivirale sur le VIH
- Des données détaillées sur le mécanisme d'action
- Les mises en garde et contre-indications de la notice pour l'évaluation de sécurité
- Une évaluation des interactions avec les antirétroviraux chez les patients co-infectés

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363) |
| 2026-12-01 | « deux AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

