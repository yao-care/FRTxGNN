---
layout: default
title: Oxacillin
parent: Prédiction du modèle uniquement (L5)
nav_order: 562
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "oxacillin"
predicted_indications: ["epiglottitis", "laryngitis", "bacterial arthritis", "urinary tract infection (disease)"]
description: "Oxacillin : nouvelle indication prédite, Épiglottite (epiglottitis) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Oxacillin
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

## Oxacillin: Épiglottite (epiglottitis)
{: .text-alpha }

## Résumé en Une Phrase

L'oxacilline est une pénicilline résistante aux pénicillinases, initialement utilisée contre les infections à *Staphylococcus aureus* et d'autres infections staphylococciques (pharyngite, pneumonie staphylococcique, sinusite).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**épiglottite**, mais cette prédiction repose uniquement sur le modèle : **aucun essai clinique** et **aucune publication** ne la soutiennent actuellement.
Pour information, l'indication classée en 3e position, l'arthrite bactérienne, dispose de 20 publications indirectes (aucune étude contrôlée spécifique à l'oxacilline).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Épiglottite (epiglottitis) |
| Score de Prédiction TxGNN | 0.9990 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Oxacillin (traduction non officielle) : « Les pénicillines résistantes à la pénicillinase exercent une action bactéricide contre les micro-organismes sensibles à la pénicilline pendant la phase de multiplication active. Toutes les pénicillines inhibent la biosynthèse de la paroi cellulaire bactérienne. » Texte original en anglais : "Penicillinase-resistant penicillins exert a bactericidal action against penicillin susceptible microorganisms during the state of active multiplication. All penicillins inhibit the biosynthesis of the bacterial cell wall." ([DailyMed: oxacillin prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d893e45b-7f18-4c67-b10c-1e2e52a6b3ef), version du 2026-08-31 ; consulté le 2026-11-19). D'après les connaissances générales, l'oxacilline est une bêta-lactamine résistante aux pénicillinases qui inhibe la synthèse de la paroi bactérienne et est active sur les *S. aureus* sensibles à la méticilline.

L'épiglottite peut être provoquée par *S. aureus*, ce qui crée un lien plausible mais indirect avec l'indication d'origine. En revanche, les germes habituellement en cause (*Haemophilus influenzae* de type b, streptocoques) ne sont pas bien couverts par l'oxacilline.

Le score élevé de TxGNN (0,999) est une prédiction purement computationnelle. Il doit être interprété avec prudence en l'absence de toute donnée clinique ou bibliographique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour l'épiglottite.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64323500 | OXACILLINE PANPHARMA 1 g, poudre pour solution injectable (IV) | Poudre pour solution injectable | PANPHARMA | Active |
| 69443560 | ISTOPEN 1 g/5 ml, poudre et solvant pour solution injectable (IV) | Poudre et solvant pour solution injectable | LABORATOIRES DELBERT | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le texte de l'indication approuvée n'est pas renseigné pour ces deux AMM.

<!-- review:begin fr-lsmpc-20261225-oxacillin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ISTOPEN 1 g/5 ml, poudre et solvant pour solution injectable (IV) (code CIS 69443560), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ISTOPEN 1 g/5 ml, poudre et solvant pour solution injectable (IV) est indiqué chez l’adulte et chez l’enfant:
> · en traitement curatif
> o des infections dues à des staphylocoques sensibles (voir la rubrique 5.1):
> § infections respiratoires,

Source : [ISTOPEN 1 g/5 ml, poudre et solvant pour solution injectable (IV) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69443560/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 69443560 ; date d'AMM : 1983-02-01 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-oxacillin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : maladie rénale, pyo-uretère, colite à *Clostridium difficile*, entérocolite nécrosante périnatale, mononucléose infectieuse, syndrome d'infection chronique à virus d'Epstein-Barr.
- **Interactions médicamenteuses** : 41 interactions recensées. Les principales de niveau modéré concernent la doxycycline, la tétracycline, la minocycline, l'acide picosulfurique et l'iode I-131. La clarithromycine présente une interaction mineure. Plusieurs autres (morphine, oméprazole, vancomycine, prednisone, métronidazole, etc.) sont de niveau non classé.
- **Signal de sécurité dans la littérature** : un cas de syndrome DRESS induit par l'oxacilline (2017) et deux cas de leucopénie/granulocytopénie après un traitement intraveineux à forte dose (1977).

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour l'épiglottite repose uniquement sur le modèle (L5), sans essai ni publication. Le spectre de l'oxacilline couvre mal les principaux agents de cette infection.

<!-- review:begin fr-lic-20261106-oxacillin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le spectre de l'oxacilline couvre mal les principaux agents de cette infection, et les AMM françaises sont toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-oxacillin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle (mises en garde et contre-indications) sur le site de l'ANSM, un point bloquant pour le criblage de sécurité
- Obtenir les données sur le mécanisme d'action depuis DrugBank
- Rechercher des données microbiologiques et cliniques sur l'épiglottite à *S. aureus*
- Vérifier la disponibilité réelle du produit en France
- Piste à approfondir : l'arthrite bactérienne (score 0,9950, niveau L4), étroitement liée à l'indication staphylococcique existante, mérite d'être traitée comme question de recherche, tandis que la laryngite et l'infection urinaire (probabilité clinique limitée) restent en attente

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et les AMM françaises sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: oxacillin prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d893e45b-7f18-4c67-b10c-1e2e52a6b3ef) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ISTOPEN 1 g/5 ml, poudre et solvant pour solution injectable (IV) est citée | Section sourcée ajoutée | [ISTOPEN 1 g/5 ml, poudre et solvant pour solution injectable (IV) — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69443560/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

