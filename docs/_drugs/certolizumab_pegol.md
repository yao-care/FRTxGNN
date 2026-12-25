---
layout: default
title: Certolizumab Pegol
parent: Prédiction du modèle uniquement (L5)
nav_order: 156
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "certolizumab pegol"
predicted_indications: ["hypermobility of coccyx", "Kummell disease", "vertebral disease"]
description: "Certolizumab Pegol : nouvelle indication prédite, Hypermobility of coccyx (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Certolizumab Pegol
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Certolizumab Pegol: Hypermobility of coccyx
{: .text-alpha }

## Résumé en Une Phrase

Certolizumab pegol est un anti-TNF-alpha pégylé (fragment Fab), initialement utilisé dans la maladie de Crohn, la polyarthrite rhumatoïde, le rhumatisme psoriasique et la spondylarthrite ankylosante.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **vascularite rhumatoïde** (score élevé), mais sans aucun essai clinique et avec seulement **7 publications**, dont la plupart sont des cas cliniques, et plusieurs décrivent la vascularite comme un effet indésirable du médicament.
Les données compilées pour ce rapport montrent aussi que les autres prédictions les mieux classées sont soit déjà des indications existantes (spondylopathie inflammatoire), soit sans aucune preuve clinique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hypermobility of coccyx |
| Score de Prédiction TxGNN | 0.9975 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Certolizumab Pegol (traduction non officielle) : « Le certolizumab pegol se lie au TNFα humain avec une KD de 90pM. Le TNFα est une cytokine pro-inflammatoire clé jouant un rôle central dans les processus inflammatoires. Le certolizumab pegol neutralise sélectivement le TNFα (CI 90 de 4 ng/mL pour l'inhibition du TNFα humain dans le test de cytotoxicité in vitro sur fibrosarcome murin L929), mais ne neutralise pas la lymphotoxine α (TNFβ). » Texte original en anglais : "Certolizumab pegol binds to human TNFα with a KD of 90pM. TNFα is a key pro-inflammatory cytokine with a central role in inflammatory processes. Certolizumab pegol selectively neutralizes TNFα (IC 90 of 4 ng/mL for inhibition of human TNFα in the in vitro L929 murine fibrosarcoma cytotoxicity assay) but does not neutralize lymphotoxin α (TNFβ)." ([DailyMed: Cimzia (certolizumab pegol) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4c2c9dc-a0bb-4d64-a667-a67ebe88392d), version du 2026-10-29 ; consulté le 2026-11-19). Sur la base des informations connues, certolizumab pegol est un fragment d'anticorps humanisé pégylé qui neutralise le TNF-alpha. Son efficacité dans la polyarthrite rhumatoïde a été démontrée et, mécanistiquement, il pourrait être applicable à une complication de cette maladie.

La vascularite rhumatoïde est une complication de la polyarthrite rhumatoïde sévère, et le TNF-alpha est un moteur inflammatoire commun. Ce lien est plausible sur le papier.

Cependant, la littérature disponible est dominée par des cas cliniques, et quatre d'entre eux (PMID 28405087, 31990069, 32687015, 41158918) décrivent une vascularite ou une atteinte immunologique apparue **sous** anti-TNF, dont le certolizumab. Ce signal paradoxal s'oppose à un lien thérapeutique simple. Un seul cas (PMID 34786446) rapporte un bénéfice, sur des ulcères de jambe. Le score élevé du modèle n'est donc pas soutenu par des preuves cliniques.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est actuellement enregistré pour la vascularite rhumatoïde.

À titre de contexte, pour la 3ᵉ prédiction (spondylopathie inflammatoire, chevauchant des indications existantes), plusieurs essais de phase 3 randomisés sont disponibles (par exemple NCT01087788, NCT01087762, NCT02552212, NCT02505542), de même qu'un essai de phase 3 en ouvert dans l'arthrite juvénile idiopathique polyarticulaire (NCT01550003, 193 patients). Ils ne concernent pas la vascularite rhumatoïde.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [34786446](https://pubmed.ncbi.nlm.nih.gov/34786446/) | 2021 | Cas clinique | JAAD Case Reports | Traitement par certolizumab d'ulcères de jambe dus à une vascularite rhumatoïde (seul signal de bénéfice) |
| [36597972](https://pubmed.ncbi.nlm.nih.gov/36597972/) | 2022 | Étude observationnelle multicentrique (indirecte) | RMD Open | Efficacité et sécurité à long terme du certolizumab dans l'uvéite d'origine immuno-inflammatoire (80 patients) |
| [36418084](https://pubmed.ncbi.nlm.nih.gov/36418084/) | 2022 | Revue / analyse de sécurité | RMD Open | Comparaison du profil infectieux des immunomodulateurs d'après les RCP |
| [28405087](https://pubmed.ncbi.nlm.nih.gov/28405087/) | 2017 | Cas clinique (effet indésirable) | Proc (Baylor Univ Med Cent) | Vascularite leucocytoclasique liée au certolizumab |
| [31990069](https://pubmed.ncbi.nlm.nih.gov/31990069/) | 2020 | Cas clinique (effet indésirable) | J Clin Pharm Ther | Vascularite urticarienne hypocomplémentémique sous certolizumab pour polyarthrite rhumatoïde |
| [32687015](https://pubmed.ncbi.nlm.nih.gov/32687015/) | 2021 | Cas clinique (effet indésirable) | Mod Rheumatol Case Rep | Glomérulonéphrite rapidement progressive après introduction du certolizumab |
| [41158918](https://pubmed.ncbi.nlm.nih.gov/41158918/) | 2025 | Cas clinique (effet indésirable) | Cureus | Vascularite des vaisseaux de moyen calibre liée aux anti-TNF |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64386835 | CIMZIA 200 mg, solution injectable en stylo prérempli | Solution injectable | UCB PHARMA BELGIQUE | Active |
| 66661714 | CIMZIA 200 mg solution pour injection en seringue préremplie | Solution injectable | UCB PHARMA BELGIQUE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-certolizumab_pegol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CIMZIA 200 mg, solution injectable en stylo prérempli (code CIS 64386835), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Polyarthrite rhumatoïde
> Cimzia, en association au méthotrexate (MTX), est indiqué dans :
> • le traitement de la polyarthrite rhumatoïde (PR) active, modérée à sévère, de l’adulte, lorsque la réponse aux traitements de fond (DMARDs), y compris le MTX, est inadéquate. Cimzia peut être administré en monothérapie en cas d’intolérance au MTX ou lorsque la poursuite du traitement par le MTX est inadaptée.
> • le traitement de la polyarthrite rhumatoïde sévère, active et évolutive chez les adultes non précédemment traités par le MTX ou les autres traitements de fond (DMARDs).

Source : [CIMZIA 200 mg, solution injectable en stylo prérempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cimzia-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 64386835 ; date d'AMM : 2016-09-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-certolizumab_pegol-1 -->

## Considérations de Sécurité

- **Interactions médicamenteuses** : 354 interactions sont recensées. Les principales, de niveau majeur, concernent :
  - les corticoïdes (hydrocortisone, prednisone, prednisolone, dexaméthasone, bétaméthasone, budésonide, triamcinolone) ;
  - la défériprone ;
  - des radiopharmaceutiques (ibritumomab tiuxétan, iobenguane I-131, tositumomab I-131).

  Des interactions de niveau modéré concernent notamment le métronidazole, le tinidazole, la rosuvastatine, la simvastatine et la pégvaliase ; le zinc (acétate, gluconate, sulfate) est de niveau mineur.
- **Précautions générales des anti-TNF** : surveillance des infections, dépistage de la tuberculose et vigilance vis-à-vis des maladies démyélinisantes.
- **Signal spécifique** : plusieurs cas cliniques décrivent des vascularites induites par le certolizumab ou d'autres anti-TNF, ce qui est directement pertinent pour l'indication évaluée.

Veuillez consulter la notice pour les mises en garde et contre-indications détaillées.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la vascularite rhumatoïde repose sur un score élevé du modèle, sans essai clinique, avec un seul cas clinique favorable et plusieurs cas de vascularite induite par le médicament. Le niveau de preuve est L4.
- Parmi les autres prédictions : la spondylopathie inflammatoire (L1, « Proceed with Guardrails ») correspond surtout à des indications déjà existantes et ne constitue pas un véritable repositionnement ; l'arthrite juvénile polyarticulaire (L3) repose sur un essai de phase 3 en ouvert, sans bras contrôle ; les autres prédictions (hypermobilité du coccyx, maladie de Kümmell, maladie vertébrale) n'ont aucune preuve et aucun mécanisme TNF plausible.

<!-- review:begin fr-lic-20261106-certolizumab_pegol-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le niveau de preuve est L4 et le statut réglementaire en France est « annulé » pour les deux AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-certolizumab_pegol-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action.
- Mises en garde et contre-indications issues de la notice ANSM (lacune bloquante pour le dépistage de sécurité).
- Vérification du statut réglementaire et de la disponibilité du produit en France.
- Revue systématique des cas de vascularite sous anti-TNF pour distinguer bénéfice et effet paradoxal, puis, si pertinent, une étude exploratoire contrôlée.
- Revue des 354 interactions médicamenteuses, en priorité celles avec les corticoïdes.

<!-- review:begin fr-lic-20261106-certolizumab_pegol-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Vérification du statut réglementaire et de la disponibilité du produit en France (AMM annulées). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-certolizumab_pegol-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et le statut réglementaire en France est « annulé » pour les deux AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cimzia (certolizumab pegol) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4c2c9dc-a0bb-4d64-a667-a67ebe88392d) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CIMZIA 200 mg, solution injectable en stylo prérempli est citée | Section sourcée ajoutée | [CIMZIA 200 mg, solution injectable en stylo prérempli — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cimzia-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

