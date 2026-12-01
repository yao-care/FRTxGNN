---
layout: default
title: Cinchocaine
parent: Prédiction du modèle uniquement (L5)
nav_order: 171
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "cinchocaine"
predicted_indications: ["bronchitis", "acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "acne keloid", "hydroa vacciniforme, familial", "amyopathic dermatomyositis"]
description: "Cinchocaine : nouvelle indication prédite, Bronchite (bronchitis) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Cinchocaine
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Cinchocaine: Bronchite (bronchitis)
{: .text-alpha }

## Résumé en Une Phrase

La cinchocaïne (dibucaïne) est un anesthésique local de type amide, initialement utilisé pour le traitement de la dermatite (notamment sous forme de suppositoires).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **bronchite**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Bronchite (bronchitis) |
| Score de Prédiction TxGNN | 0.9977 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations connues, la cinchocaïne est un anesthésique local de type amide qui bloque les canaux sodiques voltage-dépendants, et son usage dermatologique et proctologique repose sur un soulagement symptomatique de la douleur et du prurit.

Un lien théorique avec la bronchite serait la suppression de l'activité des fibres sensitives des voies aériennes (réflexe de toux), comme avec d'autres anesthésiques locaux topiques. Ce raisonnement reste hypothétique, sans donnée à l'appui.

Il faut également noter que l'usage systémique ou inhalé de la cinchocaïne pose un problème de sécurité, sa toxicité étant élevée par rapport à d'autres anesthésiques locaux. Le score élevé du modèle reflète une association computationnelle et ne constitue pas une preuve d'efficacité.

D'autres indications prédites présentent le même niveau de preuve (L5, sans essai ni publication) : acrodermatite chronique atrophiante (0.9976), dermatomyosite néonatale (0.9972), pneumopathie interstitielle secondaire de l'enfant associée à une connectivite (0.9972), acné chéloïdienne (0.9967), hydroa vacciniforme familial (0.9966) et dermatomyosite amyopathique (0.9965). Pour la plupart, seul un soulagement symptomatique local serait concevable, sans mécanisme modifiant la maladie.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65569519 | DELIPROCT, suppositoire | Suppositoire | KARO PHARMA (SUEDE) | Active |
| 63394747 | ULTRAPROCT, suppositoire | Suppositoire | KARO PHARMA (SUEDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM du tableau ci-dessus sont détenues par KARO PHARMA (Suède) ; leur statut à jour figure dans l'Aperçu rapide et dans ce tableau.

<!-- review:begin fr-lic-20261201s-cinchocaine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les deux AMM sont valides (fabricant : KARO PHARMA, Suède) ; le médicament est commercialisé. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-cinchocaine-1 -->

## Considérations de Sécurité

Les données de sécurité issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour les informations de sécurité.

À titre indicatif, le graphe de connaissances associe la cinchocaïne à des contre-indications pour les affections suivantes (il ne s'agit pas du texte de la notice) :
- **Neurologiques et neuromusculaires** : épilepsie, myasthénie grave (dont la forme de l'adulte), maladie de la jonction neuromusculaire
- **Cardiovasculaires** : arrêt cardiaque soudain, maladie de la conduction cardiaque, maladie cardiovasculaire, maladie cardiaque
- **Respiratoires** : insuffisance respiratoire
- **Hépatiques, rénales et biliaires** : maladie hépatique, maladie rénale, pyo-uretère, maladie de la vésicule biliaire
- **Métaboliques** : déficit en butyrylcholinestérase

Aucune interaction médicamenteuse n'a été retrouvée dans les données compilées. L'utilisation chez le nouveau-né ou l'enfant (dermatomyosite néonatale, pneumopathie interstitielle pédiatrique) soulève des préoccupations supplémentaires, notamment le risque de toxicité des anesthésiques locaux (méthémoglobinémie, absorption systémique). La contre-indication théorique en cas d'insuffisance respiratoire est également pertinente pour la bronchite.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique ni publication, mécanisme d'action non documenté. Les préoccupations de sécurité en cas d'usage inhalé ou systémique, ainsi que les données de sécurité manquantes (blocage au stade de dépistage), empêchent d'aller plus loin.

<!-- review:begin fr-lic-20261201s-cinchocaine-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « La prédiction repose uniquement sur le modèle (niveau L5) : aucun essai clinique ni publication, mécanisme d'action non documenté, alors que le médicament est commercialisé en France (2 AMM valides sur 2). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-cinchocaine-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération et analyse de la notice de l'ANSM (mises en garde et contre-indications)
- Données détaillées sur le mécanisme d'action (via DrugBank)
- Revue de la littérature préclinique sur les anesthésiques locaux dans la toux et les maladies des voies aériennes
- Évaluation de la compatibilité des voies d'administration (suppositoire vs voie respiratoire) et du profil de toxicité
- Clarification du statut réglementaire

<!-- review:begin fr-lic-20261106-cinchocaine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cinchocaine-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | « les deux AMM valides » → titulaire conservé, renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « alors que commercialisé, 2 AMM valides sur 2 » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

