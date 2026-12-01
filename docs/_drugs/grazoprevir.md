---
layout: default
title: Grazoprevir
parent: Prédiction du modèle uniquement (L5)
nav_order: 372
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "grazoprevir"
predicted_indications: ["HIV infectious disease", "hepatitis B virus infection", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Grazoprevir : nouvelle indication prédite, Infection par le VIH (HIV infectious disease) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Grazoprevir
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

## Grazoprevir: Infection par le VIH (HIV infectious disease)
{: .text-alpha }

## Résumé en Une Phrase

Le grazoprevir est un inhibiteur de la protéase NS3/4A du virus de l'hépatite C, qui figure dans la BDPM en association fixe avec l'élbasvir (Zepatier).
Le modèle TxGNN prédit qu'il pourrait être utile pour l'**infection par le VIH (HIV infectious disease)**, mais les données compilées concernent le traitement de l'hépatite C chez des patients co-infectés VIH/VHC, et non le traitement du VIH lui-même.
Le niveau de preuve pour cette prédiction est **L5** (prédiction du modèle uniquement).

<!-- review:begin fr-lic-20261201s-grazoprevir-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « commercialisé en association fixe avec l'élbasvir (Zepatier). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-grazoprevir-1 -->

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Infection par le VIH (HIV infectious disease) |
| Score de Prédiction TxGNN | 0.9973 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles dans les données compilées pour ce rapport. D'après les informations connues, le grazoprevir inhibe la protéase NS3/4A du VHC, une enzyme indispensable à la réplication de ce virus. Il n'a pas d'activité directe connue contre la protéase du VIH ni contre d'autres cibles du VIH.

Le score élevé du modèle reflète probablement une proximité de réseau entre médicaments antiviraux et entités liées au VIH, plutôt qu'un lien pharmacologique démontré. Les essais et publications disponibles portent sur la guérison de l'hépatite C et sur les interactions avec les antirétroviraux chez les personnes co-infectées : il s'agit d'une extension de population, et non d'un véritable repositionnement vers le VIH.

Cette prédiction doit donc être considérée comme une hypothèse, sans soutien clinique direct à ce stade.

---

## Preuves d'Essais Cliniques

Aucun de ces essais n'étudie le VIH comme maladie cible : ils évaluent la guérison de l'hépatite C chez des patients co-infectés. Ils sont listés à titre de contexte.

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02105662](https://clinicaltrials.gov/study/NCT02105662) | Phase 3 | Terminé | 218 | Grazoprevir + élbasvir chez des patients VHC co-infectés par le VIH, naïfs de traitement ; critère : réponse virologique soutenue (RVS12) |
| [NCT02897596](https://clinicaltrials.gov/study/NCT02897596) | Phase 3 | Inconnu | 62 | Efficacité et tolérance de 8 ou 12 semaines de traitement dans l'hépatite C chronique précoce chez des patients co-infectés VIH/VHC |
| [NCT02600325](https://clinicaltrials.gov/study/NCT02600325) | Phase 3 | Terminé | 80 | Traitement de l'hépatite C aiguë de génotype 1/4 chez des patients infectés par le VIH |
| [NCT02785666](https://clinicaltrials.gov/study/NCT02785666) | Phase 3 | Terminé | 150 | Stratégie « traiter, conseiller, guérir » chez des hommes ayant des rapports sexuels avec des hommes, co-infectés VIH/VHC |
| [NCT02252016](https://clinicaltrials.gov/study/NCT02252016) | Phase 3 | Terminé | 159 | Grazoprevir/élbasvir dans l'hépatite C avec maladies hématologiques héréditaires, avec ou sans co-infection VIH |
| [NCT03098121](https://clinicaltrials.gov/study/NCT03098121) | Phase 4 | Terminé | 40 | Efficacité et tolérance chez des patients co-infectés VIH/VHC de génotype 1 déjà traités par peginterféron et ribavirine |
| [NCT03823911](https://clinicaltrials.gov/study/NCT03823911) | Phase 4 | Terminé | 87 | Risque cardiovasculaire après éradication du VHC chez des patients VIH/VHC |
| [NCT04048850](https://clinicaltrials.gov/study/NCT04048850) | Non applicable | Terminé | 25 | Traitement du VHC par élbasvir/grazoprevir chez des patients mono-infectés ou co-infectés VIH avec usage de substances |
| [NCT03407703](https://clinicaltrials.gov/study/NCT03407703) | Non applicable | Inconnu | 50 | Effet du traitement par élbasvir/grazoprevir sur la fonction rénale, avec ou sans infection VIH |
| [NCT02057003](https://clinicaltrials.gov/study/NCT02057003) | Non applicable | Inconnu | 1000 | Cohorte en vie réelle des antiviraux à action directe chez des patients co-infectés VIH/VHC |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [26423374](https://pubmed.ncbi.nlm.nih.gov/26423374/) | 2015 | Essai non randomisé, ouvert | Lancet HIV | Étude C-EDGE CO-INFECTION : efficacité, sécurité et tolérance du grazoprevir + élbasvir chez des patients co-infectés VHC/VIH |
| [32246857](https://pubmed.ncbi.nlm.nih.gov/32246857/) | 2020 | Revue systématique et méta-analyse en réseau | J Gastroenterol Hepatol | Efficacité et sécurité des schémas d'antiviraux à action directe dans la co-infection VHC/VIH |
| [28689442](https://pubmed.ncbi.nlm.nih.gov/28689442/) | 2017 | Revue | Expert Opin Drug Metab Toxicol | Interactions médicamenteuses entre antiviraux anti-VHC et antirétroviraux chez les patients infectés par le VIH |
| [30541077](https://pubmed.ncbi.nlm.nih.gov/30541077/) | 2019 | Étude d'interactions | J Antimicrob Chemother | Potentiel d'interaction entre élbasvir/grazoprevir et les inhibiteurs d'intégrase raltégravir et dolutégravir |
| [30745392](https://pubmed.ncbi.nlm.nih.gov/30745392/) | 2019 | Étude pharmacocinétique | Antimicrob Agents Chemother | Interactions pharmacocinétiques avec les inhibiteurs de protéase du VIH (ritonavir, atazanavir, lopinavir, darunavir) chez des volontaires sains |
| [32910788](https://pubmed.ncbi.nlm.nih.gov/32910788/) | 2020 | Étude de cohorte | Antiviral Therapy | Efficacité d'élbasvir/grazoprevir dans le VHC de génotype 1 avec ou sans infection VIH |
| [28417245](https://pubmed.ncbi.nlm.nih.gov/28417245/) | 2017 | Revue | Drugs | Revue d'élbasvir/grazoprevir dans l'hépatite C chronique de génotypes 1 et 4 |
| [27603877](https://pubmed.ncbi.nlm.nih.gov/27603877/) | 2016 | Revue | Expert Rev Clin Pharmacol | Mécanisme d'action, pharmacocinétique, efficacité et sécurité d'élbasvir/grazoprevir |

Ces publications traitent de l'hépatite C (y compris chez des personnes vivant avec le VIH) et des interactions avec les antirétroviraux ; aucune n'étudie un effet du grazoprevir sur le VIH.

---

## Informations de Marché en France

Le grazoprevir est présent dans la BDPM (ZEPATIER). Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261201s-grazoprevir-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le grazoprevir est commercialisé en France. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-grazoprevir-2 -->

<!-- review:begin fr-lic-20261201s-grazoprevir-3 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Une AMM valide est enregistrée. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-grazoprevir-3 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66198173 | ZEPATIER 50 mg/100 mg, comprimé pelliculé | Comprimé pelliculé | MERCK SHARP & DOHME (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

## Considérations de Sécurité

**Interactions médicamenteuses** : 53 interactions sont recensées dans les données compilées. Parmi les principales :

- **Majeures** : clarithromycine, dexaméthasone, éluxadoline, acide obéticholique, rosuvastatine, simvastatine, cobicistat, eltrombopag, artésunate
- **Modérées** : aprépitant, cimétidine, clotrimazole, miconazole, troglitazone, déférasirox, ticagrélor, ivacaftor, zafirlukast, chloramphénicol, érythromycine

Veuillez consulter la notice pour les mises en garde et contre-indications.

---

## Conclusion et Prochaines Etapes

**Décision : Hold**

**Justification :**
- Le niveau de preuve est L5 : aucune étude citée n'examine directement le VIH comme maladie cible, et le grazoprevir n'a pas d'activité connue contre le VIH. Le score élevé (0,9973) ne repose sur aucun lien pharmacologique démontré.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données in vitro d'activité antivirale du grazoprevir contre le VIH
- Données détaillées sur le mécanisme d'action
- Texte complet de la notice (mises en garde et contre-indications)
- En cas d'activité démontrée, un essai évaluant un critère propre au VIH (charge virale VIH), et non l'hépatite C

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-12-01 | « commercialisé en association (Zepatier) » → figure dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « commercialisé en France » → présent dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « une AMM valide » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

