---
layout: default
title: Ribociclib
parent: Preuves modérées (L3-L4)
nav_order: 664
evidence_level: L4
indication_count: 4
last_modified_at: 2026-12-25
description: "Ribociclib : nouvelle indication prédite, Leucémie myéloïde (niveau de preuve L4). Indication d'origine : Non disponible dans les données d'AMM (texte d'indication vide)"
monitor_inn: "ribociclib"
predicted_indications: ["myeloid leukemia", "thrombocytopenia", "marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets"]
---

# Ribociclib
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **4** 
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

## Ribociclib : Du Cancer du Sein HR+/HER2- à la Leucémie Myéloïde
{: .text-alpha }

## Résumé en Une Phrase

Le ribociclib (Kisqali) est un inhibiteur de CDK4/6. Les données réglementaires compilées pour ce rapport ne précisent pas son indication originale ; la littérature le associe au cancer du sein métastatique HR+/HER2-.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **leucémie myéloïde**, mais cette prédiction repose sur **aucun essai clinique** et seulement **2 publications** peu pertinentes (une étude préclinique et un rapport de cas hors sujet).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non disponible dans les données d'AMM (texte d'indication vide) |
| Nouvelle Indication Prédite | Leucémie myéloïde |
| Score de Prédiction TxGNN | 0,9935 |
| Niveau de Preuve | L4 (études précliniques uniquement) |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ribociclib (traduction non officielle) : « Le ribociclib est un inhibiteur des kinases dépendantes des cyclines (CDK) 4 et 6. Ces kinases sont activées lors de leur liaison aux cyclines D et se situent en aval de voies de signalisation conduisant à la progression du cycle cellulaire et à la prolifération cellulaire. » Texte original en anglais : "Ribociclib is an inhibitor of cyclin-dependent kinase (CDK) 4 and 6. These kinases are activated upon binding to D-cyclins and are downstream of signaling pathways which lead to cell cycle progression and cellular proliferation." ([DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8), version du 2026-07-01 ; consulté le 2026-11-19). Sur la base des connaissances générales, le ribociclib est un inhibiteur sélectif de CDK4/6, des kinases qui contrôlent la transition de la phase G1 à la phase S du cycle cellulaire. Son efficacité a été établie dans le cancer du sein HR+/HER2- avancé ou métastatique, en association avec un traitement endocrinien.

Dans la leucémie myéloïde aiguë (LMA), les cellules leucémiques peuvent dépendre de la signalisation CDK4/6 pour leur prolifération, ce qui donne un rationnel plausible. Une étude préclinique *in vitro* (2020) suggère de plus que les inhibiteurs de CDK4/6 pourraient contrecarrer la résistance pharmacocinétique (transporteurs ABCB1 et ABCG2) des cellules de LMA, ce qui ouvre une piste indirecte pour des associations.

Ce lien reste toutefois hypothétique : le score élevé de TxGNN est une prédiction computationnelle, et aucune donnée clinique ne la confirme. Il s'agit à ce stade d'une question de recherche.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [32560251](https://pubmed.ncbi.nlm.nih.gov/32560251/) | 2020 | Préclinique (in vitro) | Cancers | Les inhibiteurs de CDK4/6 pourraient contrer la résistance pharmacocinétique des cellules de LMA liée aux transporteurs ABCB1/ABCG2 |
| [41641105](https://pubmed.ncbi.nlm.nih.gov/41641105/) | 2026 | Rapport de cas | Frontiers in Oncology | Adénocarcinome vulvaire de type mammaire associé à un cancer du sein : non pertinent pour la LMA |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68343525 | KISQALI 200 mg, comprimé pelliculé | Comprimé pelliculé | NOVARTIS EUROPHARM (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-ribociclib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de KISQALI 200 mg, comprimé pelliculé (code CIS 68343525), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Cancer du sein précoce
> Kisqali est indiqué en association avec un inhibiteur de l’aromatase chez les patients dans le traitement adjuvant du cancer du sein au stade précoce avec récepteurs hormonaux (RH) positifs et récepteurs du facteur de croissance épidermique humain 2 (human epidermal growth factor receptor 2 \[HER2\]) négatifs, à haut risque de rechute (voir rubrique 5.1 pour les critères de sélection).

Source : [KISQALI 200 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/kisqali-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 68343525 ; date d'AMM : 2017-08-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ribociclib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de kinases CDK4/6) |
| Risque de Myélosuppression | Élevé : neutropénie, leucopénie et thrombopénie rapportées de façon récurrente dans la littérature sur les inhibiteurs de CDK4/6 |
| Classification d'Émétogénicité | Données non disponibles ; nausées, vomissements et diarrhées rapportés parmi les effets indésirables |
| Éléments de Surveillance | NFS (avec formule), fonction hépatique, ECG (allongement de l'intervalle QT rapporté pour cette classe) |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

## Considérations de Sécurité

**Interactions médicamenteuses** : 579 interactions ont été recensées. Parmi les principales :
- **Majeures** : clarithromycine, dolasétron
- **Modérées** : famotidine, hydrocortisone, métformine, pioglitazone, alosétron, lopéramide, aprépitant, dexaméthasone, cimétidine, saxagliptine, entre autres

**Effets indésirables rapportés dans la littérature** : myélosuppression (neutropénie, thrombopénie), pneumopathie, hallucinations visuelles.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la leucémie myéloïde repose sur un score computationnel élevé et une seule étude préclinique, sans aucun essai clinique. Le profil myélosuppresseur du ribociclib est en outre une préoccupation majeure dans une hémopathie maligne.

<!-- review:begin fr-lic-20261106-ribociclib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le profil myélosuppresseur du ribociclib est en outre une préoccupation majeure dans une hémopathie maligne. L'AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ribociclib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action
- Mises en garde et contre-indications issues de la notice de l'ANSM (nécessaires pour le criblage de sécurité)
- Études précliniques complémentaires dans la LMA (modèles *in vivo*, associations)
- Évaluation de la tolérance hématologique dans une population leucémique avant tout essai clinique

---

### Note sur les autres prédictions

Les autres indications prédites (thrombopénie, macrothrombopénie avec insuffisance mitrale, thrombopénie héréditaire à plaquettes normales) ne sont **pas recommandées** (Hold, niveau L5). La littérature décrit la thrombopénie comme un **effet indésirable** du ribociclib, et non comme un effet thérapeutique. Ces scores élevés proviennent du modèle TxGNN (apprentissage profond) et peuvent refléter des similitudes apprises par le modèle entre maladies apparentées, et non une preuve biologique. Utiliser un médicament myélosuppresseur pour traiter un trouble plaquettaire serait mécanistiquement inapproprié.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « L'AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Kisqali (ribociclib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aaeaef94-f3f5-4367-8ea2-b181d7be2da8) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de KISQALI 200 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [KISQALI 200 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/kisqali-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

