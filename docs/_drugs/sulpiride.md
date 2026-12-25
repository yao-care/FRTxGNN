---
layout: default
title: Sulpiride
parent: Prédiction du modèle uniquement (L5)
nav_order: 723
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "SULPIRIDE"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia X-linked", "congenital disorder of glycosylation with defective fucosylation", "myopia 26, X-linked, female-limited", "syndromic myopia", "atypical glycine encephalopathy"]
description: "Sulpiride : nouvelle indication prédite, Dystrophie rétinienne avec ou sans anomalies extraoculaires (retinal dystrophy with or without extraocular anomalies) (niveau de preuve L5). Indication d'orig…"
---

# Sulpiride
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

## Sulpiride: Dystrophie rétinienne avec ou sans anomalies extraoculaires (retinal dystrophy with or without extraocular anomalies)
{: .text-alpha }

## Résumé en Une Phrase

Le sulpiride est un antagoniste sélectif des récepteurs dopaminergiques D2/D3, initialement utilisé pour le traitement de la schizophrénie.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **dystrophie rétinienne avec ou sans anomalies extraoculaires**,
mais **aucun essai clinique** n'est enregistré et seules **2 publications précliniques** (modèle de rat) soutiennent actuellement cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Dystrophie rétinienne avec ou sans anomalies extraoculaires (retinal dystrophy with or without extraocular anomalies) |
| Score de Prédiction TxGNN | 0.9995 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 8) |
| Nombre d'AMM | 8 (valides : 5) |
| Décision Recommandée | Hold (question de recherche) |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Le sulpiride est un antagoniste sélectif des récepteurs dopaminergiques D2 et D3, avec une faible affinité pour le récepteur D4. Les données compilées indiquent également une interaction avec plusieurs anhydrases carboniques (CA1, CA7, CA12), dont la portée clinique n'est pas précisée. Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Sulpiride est (traduction non officielle) : « Antagoniste des récepteurs dopaminergiques D2 ». Texte original en anglais : "Dopamine D2 receptor antagonist" ([ChEMBL CHEMBL26 (sulpiride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL26), CC BY-SA 3.0 ; consulté le 2026-11-19).

La dopamine module les réponses lumineuses des cellules ganglionnaires de la rétine. Dans le modèle de rat P23H de rétinite pigmentaire, les antagonistes D2 (dont le sulpiride) semblent améliorer les réponses visuelles de ces cellules, en augmentant leur sensibilité à la lumière et en transformant des cellules ON anormales à latence longue en cellules OFF. Le lien avec l'indication d'origine est donc pharmacologique (blocage D2) et non une similarité de maladie : la schizophrénie et la dystrophie rétinienne n'ont pas de parenté clinique.

Cette preuve reste préclinique et indirecte. Elle montre que le blocage D2 modifie la signalisation rétinienne, mais pas qu'il ralentit la dégénérescence ni qu'il améliore la vision chez le patient. Le score TxGNN très élevé est une prédiction computationnelle uniquement.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [27788033](https://pubmed.ncbi.nlm.nih.gov/27788033/) | 2016 | Préclinique (électrophysiologie animale) | J Ocul Pharmacol Ther | Étude des effets de l'halopéridol et de la clozapine sur les réponses visuelles des cellules ganglionnaires dans le modèle de rat P23H ; le résumé rappelle que le sulpiride et l'éticlopride semblent les améliorer |
| [26717015](https://pubmed.ncbi.nlm.nih.gov/26717015/) | 2015 | Préclinique (électrophysiologie animale) | PLoS One | Effets des antagonistes D2 sur les réponses lumineuses des cellules ganglionnaires dans les rétines de rats sauvages et P23H |

## Informations de Marché en France

Le texte d'indication approuvée n'est pas renseigné.

<!-- review:begin fr-lic-20261106-sulpiride-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les six AMM sont annulées ; le texte d'indication approuvée n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sulpiride-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61055303 | SULPIRIDE TEVA 50 mg, gélule | Gélule | TEVA SANTE | Active |
| 64285722 | DOGMATIL 0,5 g/100 ml SANS SUCRE, solution buvable édulcorée au cyclamate de sodium | Solution buvable | NEURAXPHARM FRANCE | Active |
| 67208161 | DOGMATIL 200 mg, comprimé sécable | Comprimé sécable | NEURAXPHARM FRANCE | Active |
| 62344129 | DOGMATIL 50 mg, gélule | Gélule | NEURAXPHARM FRANCE | Active |
| 66241856 | SULPIRIDE TEVA 200 mg, comprimé sécable | Comprimé sécable | TEVA SANTE | Active |
| 62227318 | SULPIRIDE SANDOZ 50 mg, gélule | Gélule | SANDOZ | Archivée |
| 67215405 | SULPIRIDE VIATRIS 200 mg, comprimé sécable | Comprimé sécable | VIATRIS SANTE | Abrogée |
| 69649845 | SULPIRIDE VIATRIS 50 mg, gélule | Gélule | VIATRIS SANTE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-sulpiride-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SULPIRIDE TEVA 50 mg, gélule (code CIS 61055303), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement symptomatique de courte durée de l'anxiété de l'adulte en cas d'échec des thérapeutiques habituelles.
> · Troubles graves du comportement (agitation, automutilations, stéréotypies) chez l'enfant de plus de 6 ans notamment dans le cadre des syndromes autistiques.

Source : [SULPIRIDE TEVA 50 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61055303/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61055303 ; date d'AMM : 1993-12-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sulpiride-1 -->

## Considérations de Sécurité

- **Interactions et cibles pharmacologiques** : le sulpiride cible les récepteurs D2 et D3 (effet recherché) et interagit avec les anhydrases carboniques 1, 7 et 12. Aucune interaction médicamenteuse avec niveau de gravité n'est disponible.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold (question de recherche)**

**Justification :**
- Seules deux études précliniques sur le rat, indirectes, soutiennent l'hypothèse ; aucune donnée clinique n'existe et l'effet sur la dégénérescence ou la vision est inconnu. Le médicament est commercialisé en France : 5 AMM valides sur 6.
- Les autres prédictions (hydranencéphalie, polymicrogyrie, Charcot-Marie-Tooth 1G, formes de myopie, anomalies de glycosylation, encéphalopathie à glycine atypique) n'ont aucune preuve ; pour les myopies, l'antagonisme D2 pourrait même être défavorable.

**Pour avancer, les éléments suivants sont nécessaires :**
- Mises en garde et contre-indications issues de la notice ANSM (bloquant pour le criblage de sécurité)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Études précliniques supplémentaires (autres modèles, effet sur la survie des photorécepteurs et la fonction visuelle)
- Évaluation de la voie d'administration et de la sécurité oculaire/systémique avant toute étude clinique

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es six AMM sont annulées ; l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL26 (sulpiride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL26) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SULPIRIDE TEVA 50 mg, gélule est citée | Section sourcée ajoutée | [SULPIRIDE TEVA 50 mg, gélule — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61055303/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

