---
layout: default
title: Upadacitinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 797
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "upadacitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
description: "Upadacitinib : nouvelle indication prédite, Syndrome de microphtalmie colobomateuse avec dysplasie rhizomélique (colobomatous microphthalmia-rhizomelic dysplasia s… (niveau de preuve L5). Indication …"
---

# Upadacitinib
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **2** 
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

## Upadacitinib: Syndrome de microphtalmie colobomateuse avec dysplasie rhizomélique (colobomatous microphthalmia-rhizomelic dysplasia syndrome)
{: .text-alpha }

## Résumé en Une Phrase

Upadacitinib (RINVOQ) était à l'origine utilisé pour le traitement de la polyarthrite rhumatoïde.
Le modèle TxGNN le prédit comme potentiellement efficace pour le **syndrome de microphtalmie colobomateuse avec dysplasie rhizomélique**, mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction issue du seul modèle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome de microphtalmie colobomateuse avec dysplasie rhizomélique (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| Score de Prédiction TxGNN | 0.9961 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 3) |
| Nombre d'AMM | 3 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Upadacitinib (traduction non officielle) : « L'upadacitinib est un inhibiteur de Janus kinase (JAK). Les JAK sont des enzymes intracellulaires qui transmettent des signaux issus des interactions entre les cytokines ou les facteurs de croissance et leurs récepteurs sur la membrane cellulaire afin d'influencer les processus cellulaires de l'hématopoïèse et la fonction des cellules immunitaires. » Texte original en anglais : "Upadacitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function." ([DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095), version du 2026-06-30 ; consulté le 2026-11-19). D'après les connaissances générales, l'upadacitinib est un inhibiteur sélectif de JAK1, qui module la signalisation des cytokines et l'inflammation immunitaire. Son efficacité dans la polyarthrite rhumatoïde repose sur ce mécanisme.

La nouvelle indication prédite est un syndrome congénital rare affectant le développement oculaire et squelettique. Aucun lien mécanistique ne peut être établi à partir des données compilées : rien ne relie la voie JAK-STAT à la physiopathologie de ce syndrome, et un modulateur de la signalisation immunitaire n'a pas de justification évidente pour corriger une malformation structurelle du développement.

Le score élevé (0,9961) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, non une preuve biologique. Cette prédiction doit être considérée comme une hypothèse à explorer, non comme un argument en faveur d'un usage thérapeutique.

La seconde prédiction du modèle, le syndrome de brachydactylie-syndactylie (score 0,9958), présente la même limite : malformation congénitale fixe, sans cible évidente pour un traitement immunomodulateur, et sans aucune preuve associée.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66709721 | RINVOQ 45 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 62457931 | RINVOQ 30 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 65852428 | RINVOQ 15 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Le titulaire de ces AMM est ABBVIE DEUTSCHLAND (Allemagne).

<!-- review:begin fr-lsmpc-20261225-upadacitinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RINVOQ 30 mg, comprimé à libération prolongée (code CIS 62457931), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Polyarthrite rhumatoïde
> RINVOQ est indiqué dans le traitement de la polyarthrite rhumatoïde active modérée à sévère chez les patients adultes qui ont présenté une réponse inadéquate ou une intolérance à un ou plusieurs traitements de fond (DMARDs). RINVOQ peut être utilisé en monothérapie ou en association avec le méthotrexate.

Source : [RINVOQ 30 mg, comprimé à libération prolongée — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/rinvoq-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62457931 ; date d'AMM : 2021-08-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-upadacitinib-1 -->

## Considérations de Sécurité

**Interactions médicamenteuses** : 359 interactions ont été recensées. Parmi les principales :
- **Majeures** : corticoïdes (hydrocortisone, triamcinolone, dexaméthasone, béclométasone, bétaméthasone, budésonide, prednisone, prednisolone), clarithromycine, cobicistat, déférip­rone, iobenguane (I-131).
- **Modérées** : aprépitant, cimétidine, miconazole, déférasirox.
- **Mineures** : sels de zinc (sulfate, acétate, gluconate).

Veuillez consulter la notice pour les mises en garde et contre-indications.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication et sans lien mécanistique plausible avec une inhibition de JAK1. Par ailleurs, le médicament est commercialisé en France, avec 3 AMM valides sur 3.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (MOA), à compléter via DrugBank
- Mises en garde et contre-indications issues de la notice ANSM, indispensables avant tout examen de sécurité
- Preuves précliniques ou mécanistiques reliant la signalisation JAK-STAT à la physiopathologie du syndrome
- Clarification du statut réglementaire en France

<!-- review:begin fr-lic-20261106-upadacitinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-upadacitinib-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RINVOQ 30 mg, comprimé à libération prolongée est citée | Section sourcée ajoutée | [RINVOQ 30 mg, comprimé à libération prolongée — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/rinvoq-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

