---
layout: default
title: Lorazepam
parent: Prédiction du modèle uniquement (L5)
nav_order: 464
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "lorazepam"
predicted_indications: ["trigeminal nerve neoplasm"]
description: "Lorazepam : nouvelle indication prédite, Tumeur du nerf trijumeau (trigeminal nerve neoplasm) (niveau de preuve L5). En France, AMM dans la BDPM : 8 (valides : 8)"
---

# Lorazepam
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Lorazepam: Tumeur du nerf trijumeau (trigeminal nerve neoplasm)
{: .text-alpha }

## Résumé en une phrase

Le lorazépam est une benzodiazépine, initialement utilisée dans l'anxiété, l'état de mal épileptique et plusieurs formes d'épilepsie.
Le modèle TxGNN (apprentissage profond) prédit en rang 1 qu'il pourrait être efficace pour la **tumeur du nerf trijumeau**, mais **aucun essai clinique ni publication** ne soutient cette prédiction, qui reflète très probablement des similarités apprises par le modèle entre maladies voisines, et non une preuve biologique.

---

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données locales |
| Nouvelle indication prédite | Tumeur du nerf trijumeau (trigeminal nerve neoplasm) |
| Score de prédiction TxGNN | 0.9987 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 8 sur 8) |
| Nombre d'AMM | 8 (valides : 8) |
| Décision recommandée | Hold |

---

## Pourquoi cette prédiction est-elle raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Lorazepam (traduction non officielle) : « Le lorazépam exerce son effet dans le traitement des troubles anxieux en se liant au site des benzodiazépines des récepteurs de l'acide gamma-aminobutyrique de type A (GABA A ) dans le cerveau et renforce l'inhibition synaptique médiée par le GABA. » Texte original en anglais : "Lorazepam exerts its effect for the treatment of anxiety disorders through binding to the benzodiazepine site of the gamma-aminobutyric acid-A (GABA A ) receptors in the brain and enhances GABA-mediated synaptic inhibition." ([DailyMed: Loreev Xr (lorazepam) prescribing information, Almatica Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=227734c1-bf01-9607-73ea-5a1f38a89bd9), version du 2025-10-08 ; consulté le 2026-11-19). D'après les connaissances générales, le lorazépam est un modulateur allostérique positif des récepteurs GABA-A : il renforce l'inhibition neuronale, d'où ses effets anxiolytique, sédatif, hypnotique et anticonvulsivant.

Pour la tumeur du nerf trijumeau, **aucun lien mécanistique plausible** n'apparaît entre cette modulation et le contrôle tumoral. Un éventuel usage ne pourrait être que symptomatique (anxiété, nausées), et non modificateur de la maladie. Le score très élevé (0,9987) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies voisines, et non une preuve biologique ou clinique.

À titre de comparaison, d'autres prédictions sont mieux étayées sur le plan mécanistique :
- **Insomnie** : l'effet sédatif-hypnotique du lorazépam est cohérent avec cette indication, et des études cliniques anciennes existent.
- **Crises réflexes** (lecture, sursaut, etc.) : la potentialisation GABAergique est plausible, dans la continuité des indications épileptiques d'origine.

---

## Preuves d'essais cliniques

Aucun essai clinique associé n'est enregistré actuellement pour la tumeur du nerf trijumeau (ni pour les autres indications prédites dans les données compilées).

---

## Preuves de la littérature

Aucune littérature associée n'est disponible actuellement pour la tumeur du nerf trijumeau.

| PMID | Année | Type | Revue | Résultats principaux |
|------|-----|------|------|---------|
| [10220122](https://pubmed.ncbi.nlm.nih.gov/10220122/) | 1999 | Étude clinique | Int Clin Psychopharmacol | Lorazépam 0,5 mg 3 fois/jour (traitement sur 24 h) comparé à 1,5 mg au coucher dans l'insomnie chronique primaire |
| [3280615](https://pubmed.ncbi.nlm.nih.gov/3280615/) | 1988 | Étude comparative croisée en double aveugle | J Clin Pharmacol | Lorazépam 2 mg plus performant que le flurazépam 30 mg sur la plupart des paramètres du sommeil chez 8 insomniaques chroniques |
| [30625122](https://pubmed.ncbi.nlm.nih.gov/30625122/) | 2018 | Revue | Med Lett Drugs Ther | Revue des médicaments de l'insomnie chronique |
| [35087274](https://pubmed.ncbi.nlm.nih.gov/35087274/) | 2022 | Revue | J Multidiscip Healthc | Efficacité, sécurité et interactions des traitements de l'insomnie chez les patients COVID-19 |
| [23330992](https://pubmed.ncbi.nlm.nih.gov/23330992/) | 2013 | Revue (pharmacocinétique) | Expert Opin Drug Metab Toxicol | Pharmacocinétique des anxiolytiques |

Les autres publications retrouvées pour l'insomnie sont indirectes (prescriptions, autres médicaments, modèle murin avec probiotique).

---

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67917629 | TEMESTA 1 mg, comprimé sécable | Comprimé sécable | NEURAXPHARM FRANCE | Active |
| 62505828 | LORAZEPAM VIATRIS 1 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | VIATRIS SANTE | Active |
| 67177709 | TEMESTA 2,5 mg, comprimé sécable | Comprimé sécable | NEURAXPHARM FRANCE | Active |
| 66720276 | LORAZEPAM XILMAC 4 mg/mL, solution injectable | Solution injectable | MACURE HEALTHCARE (MALTE) | Active |
| 63159891 | LORAZEPAM VIATRIS 2,5 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | VIATRIS SANTE | Active |
| 60642671 | LORAZEPAM ARROW 1 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |
| 63325765 | LORAZEPAM ARROW 0,5 mg, comprimé | Comprimé | ARROW GENERIQUES | Active |
| 67761799 | LORAZEPAM ARROW 2,5 mg, comprimé sécable | Comprimé sécable | ARROW GENERIQUES | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Des AMM sont valides (statut des AMM : voir l'Aperçu rapide) : le médicament est commercialisé.

<!-- review:begin fr-lic-20261124-lorazepam-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 5 AMM sur 5 sont valides : » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-lorazepam-1 -->

---

<!-- review:begin fr-lsmpc-20261225-lorazepam-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LORAZEPAM ARROW 1 mg, comprimé sécable (code CIS 60642671), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement symptomatique à court terme de l’anxiété et de l’insomnie causée par des troubles anxieux, lorsque les manifestations anxieuses sont sévères, invalidantes ou qu’elles entraînent une détresse intolérable pour le patient.
> · Prémédication avant les interventions chirurgicales ou avant les procédures de diagnostic.

Source : [LORAZEPAM ARROW 1 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60642671/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60642671 ; date d'AMM : 2025-05-27 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-lorazepam-1 -->

## Considérations de sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : insuffisance hépatique, maladie hépatique, encéphalopathie hépatique et coma hépatique, insuffisance respiratoire, syndrome d'apnée du sommeil (dont obstructif), syndrome d'hypoventilation centrale congénitale, glaucome à angle fermé et à angle ouvert, porphyries, maladie rénale, maladie de la vésicule biliaire, troubles liés à l'usage de substances (abus/dépendance).
- **Interactions médicamenteuses** : 265 interactions recensées. Parmi les principales, deux de niveau **majeur** : la morphine et la morphine liposomale (risque de dépression respiratoire et de sédation excessive). Des interactions de niveau modéré concernent notamment le bupropion, le dronabinol, le nabilone, le tédaglutide, le métoclopramide, l'opium et la sibutramine. Plusieurs antiacides (hydroxyde d'aluminium, carbonate de calcium, magaldrate, composés du magnésium) présentent des interactions mineures.
- **Signaux issus de la littérature** : risques de dépendance, de tolérance et d'altération des fonctions le lendemain (usage prolongé dans l'insomnie) ; toxicité du propylène glycol signalée avec les formulations parentérales.

Les mises en garde et contre-indications issues de la notice de l'ANSM n'ont pas pu être obtenues. Veuillez consulter la notice pour ces informations.

---

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- Pour la tumeur du nerf trijumeau, la prédiction repose uniquement sur le modèle (L5), sans essai, sans publication et sans lien mécanistique crédible. Le statut de marché complique en outre toute voie de repositionnement.

<!-- review:begin fr-lic-20261106-lorazepam-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le statut de marché (AMM toutes annulées) complique en outre toute voie de repositionnement. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lorazepam-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde, contre-indications), une lacune bloquante pour le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Clarifier la situation réglementaire
- Pour l'insomnie : évaluer le rapport bénéfice/risque (dépendance, interactions) par rapport aux alternatives actuelles, et rechercher des essais récents
- Pour la tumeur du nerf trijumeau : ne pas poursuivre, sauf apparition d'une justification biologique indépendante

<!-- review:begin fr-lic-20261106-lorazepam-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier la situation réglementaire (AMM annulées, raisons et possibilités de réactivation) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-lorazepam-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM toutes annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées, raisons et possibilités de réactivation) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Loreev Xr (lorazepam) prescribing information, Almatica Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=227734c1-bf01-9607-73ea-5a1f38a89bd9) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LORAZEPAM ARROW 1 mg, comprimé sécable est citée | Section sourcée ajoutée | [LORAZEPAM ARROW 1 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60642671/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

