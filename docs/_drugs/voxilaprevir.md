---
layout: default
title: Voxilaprevir
parent: Preuves modérées (L3-L4)
nav_order: 823
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "voxilaprevir"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "chronic hepatitis B virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
description: "Voxilaprevir : nouvelle indication prédite, Infection par le virus de l'hépatite B (hepatitis B virus infection) (niveau de preuve L4). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Voxilaprevir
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

## Voxilaprevir: Infection par le virus de l'hépatite B (hepatitis B virus infection)
{: .text-alpha }

## Résumé en Une Phrase

Voxilaprevir est un inhibiteur de la protéase NS3/4A du virus de l'hépatite C (VHC). Il figure dans la BDPM en association avec le sofosbuvir et le velpatasvir (VOSEVI) et était initialement utilisé pour traiter l'infection chronique par le VHC.
Le modèle TxGNN prédit qu'il pourrait être efficace contre l'**infection par le virus de l'hépatite B**, mais **aucun essai clinique** n'est associé à cette indication. Les **9 publications** retrouvées portent toutes sur l'hépatite C (retraitement, résistance, prix, épidémiologie) et ne testent pas le voxilaprevir contre le VHB.

<!-- review:begin fr-lic-20261201s-voxilaprevir-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Il est commercialisé en association avec le sofosbuvir et le velpatasvir (VOSEVI) » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-voxilaprevir-1 -->

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Infection par le virus de l'hépatite B (hepatitis B virus infection) |
| Score de Prédiction TxGNN | 0.9984 |
| Niveau de Preuve | L4 (selon l'évaluation compilée ; aucune étude ne teste le voxilaprevir contre le VHB, ce qui correspond en pratique à une prédiction seule) |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Voxilaprevir est (traduction non officielle) : « Inhibiteur de la sérine protéase NS3/NS4A du virus de l'hépatite C ». Texte original en anglais : "Hepatitis C virus serine protease, NS3/NS4A inhibitor" ([ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les connaissances générales, le voxilaprevir est un inhibiteur de la protéase NS3/4A du VHC. Son efficacité dans l'hépatite C chronique est établie, notamment en retraitement après échec d'autres antiviraux à action directe.

Le lien mécanistique avec l'hépatite B est faible. Le VHB est un virus à ADN qui se réplique par transcription inverse et ne possède aucune protéase de type NS3/4A. Il n'existe donc pas de cible commune évidente.

Le score très élevé de TxGNN reflète probablement la proximité, dans le réseau de connaissances, entre les antiviraux et les maladies hépatiques virales, plutôt qu'une plausibilité pharmacologique. Cette prédiction doit être considérée comme une hypothèse de recherche et non comme une piste thérapeutique étayée.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Les neuf publications retrouvées concernent l'hépatite C. Aucune ne teste le voxilaprevir contre le VHB ; ce dernier n'apparaît que comme sujet associé (prix, enquêtes sur les infections hématogènes).

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [35248212](https://pubmed.ncbi.nlm.nih.gov/35248212/) | 2022 | Étude de cohorte (essai à bras unique) | Lancet Gastroenterol Hepatol | Retraitement par sofosbuvir-velpatasvir-voxilaprevir de l'hépatite C après échec d'un antiviral à action directe au Rwanda (SHARED-3) |
| [36535062](https://pubmed.ncbi.nlm.nih.gov/36535062/) | 2022 | Étude de cohorte | J Gastrointestin Liver Dis | Efficacité et sécurité en vie réelle chez des patients roumains de génotype 1b non répondeurs aux antiviraux |
| [40611935](https://pubmed.ncbi.nlm.nih.gov/40611935/) | 2025 | Étude de cohorte | J Clin Exp Hepatol | Substitutions associées à la résistance et facteurs prédictifs d'échec dans une cohorte d'élimination du VHC |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Revue | Semin Liver Dis | Retraitement des patients en échec des antiviraux à action directe |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Revue | Clin Pharmacokinet | Considérations pharmacocinétiques et pharmacodynamiques du traitement de l'hépatite C (mise à jour 2019) |
| [29369303](https://pubmed.ncbi.nlm.nih.gov/29369303/) | 2018 | Revue (compte rendu de congrès) | AIDS Rev | Compte rendu de la conférence internationale sur les hépatites virales 2017 |
| [30964552](https://pubmed.ncbi.nlm.nih.gov/30964552/) | 2019 | Étude de mécanisme | Hepatology | Voies évolutives de persistance des variants du VHC résistants aux inhibiteurs de protéase |
| [40414600](https://pubmed.ncbi.nlm.nih.gov/40414600/) | 2025 | Étude transversale | Ann Hepatol | Comparaison mondiale des prix des traitements des hépatites B et C |
| [41570233](https://pubmed.ncbi.nlm.nih.gov/41570233/) | 2025 | Étude de cohorte | Vopr Virusol | Prévalence des marqueurs du VIH, du VHB et du VHC chez des patients en cabinet dentaire |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61932485 | VOSEVI 400 mg/100 mg/100 mg, comprimé pelliculé | Comprimé pelliculé | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

**Interactions médicamenteuses** : 19 interactions ont été identifiées, dont 3 de niveau majeur et 16 de niveau modéré.

- **Majeures** : rosuvastatine, edoxaban, ciclosporine.
- **Modérées** : éluxadoline, acide obéticholique, cobicistat, apixaban, eltrombopag, artésunate, afatinib, bosutinib, cobimétinib, éthinylestradiol, idélalisib, lapatinib, lenvatinib, olaparib, pazopanib, tériflunomide.

Pour les mises en garde et les contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Aucune cible commune plausible n'existe entre la protéase NS3/4A du VHC et le VHB, et aucun essai ni aucune publication ne teste le voxilaprevir contre l'hépatite B. Le score élevé de TxGNN reflète vraisemblablement une proximité dans le réseau de connaissances.

<!-- review:begin fr-lic-20261106-voxilaprevir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le score élevé de TxGNN reflète vraisemblablement une proximité dans le réseau de connaissances. / La seule AMM française est annulée, ce qui limite aussi la faisabilité d'un repositionnement en France. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-voxilaprevir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action du voxilaprevir
- Données de sécurité issues de la notice (mises en garde et contre-indications)
- Données précliniques (activité in vitro contre le VHB) avant tout essai clinique
- Vérification du statut réglementaire actuel du produit en France

**Autres pistes prédites (pour information) :** les autres indications prédites (hépatite E, hépatite A, fièvre hémorragique d'Omsk, maladie de la forêt de Kyasanur, VIH, hépatite B chronique, VIS, SIDA félin) reposent sur la prédiction seule ou sur une littérature qui ne démontre aucune activité contre la maladie ciblée. Elles ne justifient pas, en l'état, de recommandation autre que « Hold ». Pour le VIH, la littérature concerne le traitement du VHC chez des patients co-infectés, et non une activité anti-VIH.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « La seule AMM française est annulée, ce qui limite aussi la faisabilité d'un repositionnement en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372) |
| 2026-12-01 | « commercialisé en association (VOSEVI) » → figure dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

