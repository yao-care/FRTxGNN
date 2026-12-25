---
layout: default
title: Degarelix
parent: Prédiction du modèle uniquement (L5)
nav_order: 222
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Degarelix : nouvelle indication prédite, Hypertrichose (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM compilées"
monitor_inn: "degarelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "malformation syndrome with odontal and/or periodontal component", "isolated genetic hair shaft abnormality", "allergic urticaria", "cold urticaria", "familial male-limited precocious puberty", "centra precocious puberty 1", "familial isolated trichomegaly"]
---

# Degarelix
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

## Dégarélix : D'un traitement hormonal à l'hypertrichose (prédiction non étayée)
{: .text-alpha }

## Résumé en Une Phrase

Le dégarélix (FIRMAGON) est un antagoniste du récepteur de la GnRH, qui freine la production d'hormones sexuelles par les gonades. Le détail de son indication d'origine n'est pas disponible dans les données compilées pour ce rapport.
Le modèle TxGNN le prédit comme potentiellement efficace pour l'**hypertrichose**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction issue du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM compilées |
| Nouvelle Indication Prédite | Hypertrichose |
| Score de Prédiction TxGNN | 0,9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Degarelix (traduction non officielle) : « Le dégarélix est un antagoniste des récepteurs de la GnRH. Il se lie de manière réversible aux récepteurs hypophysaires de la GnRH, réduisant ainsi la libération des gonadotrophines et, par conséquent, de la testostérone. » Texte original en anglais : "Degarelix is a GnRH receptor antagonist. It binds reversibly to the pituitary GnRH receptors, thereby reducing the release of gonadotropins and consequently testosterone." ([DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b), version du 2024-01-30 ; consulté le 2026-11-19). D'après les connaissances pharmacologiques générales, le dégarélix bloque le récepteur de la GnRH et réduit la sécrétion de LH et de FSH, ce qui diminue la production d'androgènes par les gonades.

Le lien avec l'hypertrichose est **faible et spéculatif**. Contrairement à l'hirsutisme, l'hypertrichose n'est généralement pas liée aux androgènes : freiner l'axe hormonal n'a donc pas de justification mécanistique claire. Le score très élevé (0,9999) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ; il ne s'appuie sur aucun appui clinique ni bibliographique.

Les autres prédictions du modèle sont du même ordre : la plupart (hypertrichose d'Ambras, malformation de Dandy-Walker, anomalies de la tige pilaire, urticaires, etc.) n'ont pas de lien biologique plausible avec le mécanisme du médicament et peuvent refléter des similarités apprises par le modèle TxGNN (apprentissage profond) entre maladies apparentées, et non une preuve biologique. Deux pistes, plus proches de l'axe hormonal, sont conservées comme simples questions de recherche :
- **Puberté précoce familiale limitée au sexe masculin** : la cause (mutations activatrices du récepteur LHCGR) se situe en aval de l'hypophyse, donc le blocage de la GnRH serait probablement inefficace.
- **Puberté précoce centrale** : mécanisme plausible, mais le traitement de référence repose sur des agonistes de la GnRH bien établis, et le dégarélix n'est pas développé ni validé chez l'enfant.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69784330 | FIRMAGON 120 mg, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | FERRING PHARMACEUTICALS (DANEMARK) | Active |
| 64199102 | DEGARELIX ACCORD 120 mg, poudre et solvant pour solution injectable | Poudre et solvant injectable injectable pour solution injec… | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 65505947 | DEGARELIX ACCORD 80 mg, poudre et solvant pour solution injectable | Poudre et solvant injectable injectable pour solution injec… | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 63329030 | FIRMAGON 80 mg, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | FERRING PHARMACEUTICALS (DANEMARK) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-degarelix-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FIRMAGON 80 mg, poudre et solvant pour solution injectable (code CIS 63329030), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> FIRMAGON est un antagoniste de l’hormone entraînant la libération de gonadotrophines (GnRH), indiqué :
> - dans le traitement du cancer de la prostate avancé, hormono-dépendant, chez l’homme adulte ;
> - dans le traitement du cancer de la prostate hormono-dépendant localisé à haut risque ou localement avancé en association avec une radiothérapie ;
> - en traitement néoadjuvant à une radiothérapie chez les patients présentant un cancer de la prostate hormono-dépendant localisé à haut risque ou localement avancé.

Source : [FIRMAGON 80 mg, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/firmagon-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 63329030 ; date d'AMM : 2009-02-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-degarelix-1 -->

## Cytotoxicité

Les données compilées ne permettent pas de classer ce médicament comme antinéoplasique (aucune indication d'origine ni catégorie DrugBank disponibles). Cette section est donc omise.

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (liens médicament-maladie, et non texte de la notice) : syndrome du QT long (y compris familial), torsades de pointes, maladie hépatique, maladie de la vésicule biliaire, carence en potassium.
- **Interactions médicamenteuses** : 217 interactions recensées. Les plus notables :
  - **Majeures** : cisapride, dolasétron (risque lié à l'allongement de l'intervalle QT).
  - **Modérées** : clarithromycine, lévofloxacine, ondansétron, granisétron, palonosétron, famotidine, lopéramide, ainsi que plusieurs laxatifs et préparations de lavage intestinal (bisacodyl, picosulfate, macrogol avec électrolytes, lactulose, lactitol, citrate et hydroxyde de magnésium, huile de ricin, glycérine, huile minérale).
  - **Mineure** : métronidazole.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et le lien mécanistique avec l'hypertrichose est faible. Le médicament est commercialisé en France (4 AMM valides sur 4), mais les données de sécurité de la notice manquent, ce qui bloque l'étape de criblage de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice auprès de l'ANSM.
- Obtenir les données sur le mécanisme d'action depuis DrugBank.
- Confirmer l'indication d'origine.
- Réaliser une revue de la littérature ciblée ; si l'on souhaite explorer les pistes hormonales (puberté précoce), évaluer formellement la justification mécanistique et la sécurité pédiatrique.
- Étudier la sécurité cardiaque (risque d'allongement du QT) au vu des contre-indications du graphe et des interactions majeures.

<!-- review:begin fr-lic-20261106-degarelix-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Confirmer l'indication d'origine et les raisons de l'annulation des AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-degarelix-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et les raisons de l'annulation des AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FIRMAGON 80 mg, poudre et solvant pour solution injectable est citée | Section sourcée ajoutée | [FIRMAGON 80 mg, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/firmagon-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

