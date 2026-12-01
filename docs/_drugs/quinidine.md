---
layout: default
title: Quinidine
parent: Prédiction du modèle uniquement (L5)
nav_order: 644
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "quinidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
description: "Quinidine : nouvelle indication prédite, Syndrome néphrogénique d'antidiurèse inappropriée (nephrogenic syndrome of inappropriate antidiuresis) (niveau de preuve L5). Indication d'origine : Non rense…"
---

# Quinidine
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

## Quinidine: Syndrome néphrogénique d'antidiurèse inappropriée (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Résumé en Une Phrase

La quinidine est un antiarythmique de classe Ia, initialement utilisé pour la fibrillation auriculaire et le paludisme.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **syndrome néphrogénique d'antidiurèse inappropriée (SNAI)**,
mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome néphrogénique d'antidiurèse inappropriée (nephrogenic syndrome of inappropriate antidiuresis) |
| Score de Prédiction TxGNN | 0.9927 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Quinidine (traduction non officielle) : « Chez les patients atteints de paludisme, la quinidine agit principalement comme schizonticide intra-érythrocytaire, avec peu d'effet sur les sporozoïtes ou sur les parasites pré-érythrocytaires. La quinidine est gamétocide pour Plasmodium vivax et P. malariae, mais pas pour P. falciparum. » Texte original en anglais : "In patients with malaria, quinidine acts primarily as an intra-erythrocytic schizonticide, with little effect upon sporozites or upon pre-erythrocytic parasites. Quinidine is gametocidal to Plasmodium vivax and P. malariae, but not to P. falciparum." ([DailyMed: quinidine gluconate prescribing information, Golden State Medical Supply](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ad2ad985-cca2-25b5-e053-2995a90a402f), version du 2024-08-27 ; consulté le 2026-11-19). D'après les connaissances générales, la quinidine est un antiarythmique de classe Ia qui bloque les canaux sodiques et potassiques, avec une activité anticholinergique et alpha-adrénergique bloquante. Son efficacité dans la fibrillation auriculaire et le paludisme est connue.

Le SNAI est causé par des mutations gain de fonction du récepteur V2 de la vasopressine (AVPR2), entraînant une rétention d'eau et une hyponatrémie indépendamment de la vasopressine. Aucune voie établie ne relie les actions pharmacologiques de la quinidine à la signalisation d'AVPR2 ou à la gestion rénale de l'eau. Le lien mécanistique reste donc purement spéculatif.

Le score élevé (0.9927) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre des maladies apparentées, et non une preuve biologique. Il doit être considéré comme un signal générateur d'hypothèses et non comme une preuve d'efficacité.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66182379 | QUINIMAX 500 mg/4 ml, solution injectable | Solution injectable | SANOFI WINTHROP INDUSTRIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie du graphe, et non texte de la notice) : syndrome du QT long (y compris familial), torsades de pointes, insuffisance rénale, maladie hépatique, maladie de la vésicule biliaire, thrombocytopénie, carence en potassium, psoriasis et parapsoriasis, hypotension, myasthénie grave (y compris de l'adulte) et maladies de la jonction neuromusculaire, bloc auriculo-ventriculaire, bloc de branche gauche, bloc cardiaque familial progressif, insuffisance cardiaque, intoxication digitalique, emphysème pulmonaire, dyskinésie de l'œsophage, pyourètre.
- **Interactions médicamenteuses** : 345 interactions recensées. Parmi celles affichées, les interactions **majeures** concernent : clarithromycine, lopéramide, dolasétron, palonosétron, éliglustat, acide picosulfurique et polyéthylène glycol (3350 avec électrolytes). Des interactions **modérées** concernent notamment : famotidine, ranitidine, cimétidine, metformine, aprépitant, acide acétylsalicylique, bisacodyl, glycopyrronium, chlorpropamide, citrate de potassium, éluxadoline, glimépiride et trospium.

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être consultées : veuillez vous référer à la notice pour les informations de sécurité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et sans lien mécanistique plausible avec la physiopathologie du SNAI.

<!-- review:begin fr-lic-20261106-quinidine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et sans lien mécanistique plausible avec la physiopathologie du SNAI. De plus, la seule AMM française est annulée et le profil de sécurité (risque de QT long, nombreuses interactions majeures) est préoccupant. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-quinidine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (par ex. via DrugBank)
- Mises en garde et contre-indications officielles issues de la notice de l'ANSM (bloquant pour le criblage de sécurité)
- Études précliniques ou de mécanisme évaluant un effet sur le récepteur V2 ou la gestion rénale de l'eau
- Revue de la littérature pour identifier d'éventuels rapports de cas ou données in vitro
- Évaluation de la compatibilité des voies d'administration et de la similarité avec les indications d'origine

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la seule AMM française est annulée et le profil de sécurité (risque de QT long, nombreuses interactions majeures) est préoccupant » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: quinidine gluconate prescribing information, Golden State Medical Supply](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ad2ad985-cca2-25b5-e053-2995a90a402f) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

