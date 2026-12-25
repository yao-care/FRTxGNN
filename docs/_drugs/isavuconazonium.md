---
layout: default
title: Isavuconazonium
parent: Prédiction du modèle uniquement (L5)
nav_order: 413
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "isavuconazonium"
predicted_indications: ["pneumocystosis", "mycetoma"]
description: "Isavuconazonium : nouvelle indication prédite, Pneumocystose (pneumocystosis) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Isavuconazonium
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

## Isavuconazonium: Pneumocystose (pneumocystosis)
{: .text-alpha }

## Résumé en une phrase

L'isavuconazonium est un antifongique triazolé (promédicament de l'isavuconazole), initialement utilisé pour traiter l'aspergillose, la mucormycose (zygomycose), la coccidioïdomycose, l'histoplasmose et d'autres mycoses.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **pneumocystose** (score de 0,9956), mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette direction.
Une seconde prédiction, le **mycétome** (score de 0,9934), repose sur une seule revue indirecte. Elle est présentée en complément.

---

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données locales |
| Nouvelle indication prédite | Pneumocystose (pneumocystosis) |
| Score de prédiction TxGNN | 0.9956 |
| Niveau de preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision recommandée | Hold |

---

## Pourquoi cette prédiction est-elle raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Isavuconazonium (traduction non officielle) : « Le sulfate d'isavuconazonium est la prodrogue de l'isavuconazole, un antifongique azolé. […] Le sulfate d'isavuconazonium est la prodrogue de l'isavuconazole, un médicament antifongique azolé. L'isavuconazole inhibe la synthèse de l'ergostérol, un composant essentiel de la membrane cellulaire fongique, par l'inhibition de l'enzyme dépendante du cytochrome P-450, la lanostérol 14-alpha-déméthylase. » Texte original en anglais : "Isavuconazonium sulfate is the prodrug of isavuconazole, an azole antifungal. […] Isavuconazonium sulfate is the prodrug of isavuconazole, an azole antifungal drug. Isavuconazole inhibits the synthesis of ergosterol, a key component of the fungal cell membrane, through the inhibition of cytochrome P-450 dependent enzyme lanosterol 14-alpha-demethylase." ([DailyMed: Cresemba (isavuconazonium sulfate) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7f73b8-586a-4df0-935f-fecd4696c16c), version du 2025-04-25 ; consulté le 2026-11-19). D'après les connaissances générales, l'isavuconazonium est le promédicament de l'isavuconazole, un triazole qui inhibe la lanostérol 14-alpha-déméthylase (CYP51) et bloque ainsi la synthèse de l'ergostérol, composant essentiel de la membrane des champignons.

Le lien de la prédiction avec la pneumocystose est **biologiquement faible**. *Pneumocystis jirovecii* ne possède pas d'ergostérol et utilise le cholestérol et d'autres stérols dans sa membrane : la cible des azolés n'est donc pas clairement présente. De plus, les azolés ne sont pas un traitement établi de la pneumonie à *Pneumocystis* (le cotrimoxazole, associant triméthoprime et sulfaméthoxazole, reste la référence). Le score provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique ; il n'est pas étayé par un raisonnement mécanistique solide.

À titre de comparaison, la seconde prédiction (le mycétome) est plus plausible. L'eumycétome est causé par des champignons filamenteux (par ex. *Madurella mycetomatis*), cibles plausibles d'un triazole à large spectre. D'autres azolés (itraconazole, fosravuconazole dans un essai récent de phase 2) ont montré une activité clinique. L'actinomycétome, d'origine bactérienne, ne répondrait pas à un azolé.

---

## Preuves d'essais cliniques

Aucun essai clinique associé enregistré actuellement, que ce soit pour la pneumocystose ou pour le mycétome.

---

## Preuves de la littérature

Aucune littérature associée disponible actuellement pour la pneumocystose.

Pour la prédiction secondaire (mycétome) :

| PMID | Année | Type | Revue | Résultats principaux |
|------|-----|------|------|---------|
| [37907954](https://pubmed.ncbi.nlm.nih.gov/37907954/) | 2023 | Revue | Parasites & Vectors | Revue du pipeline de médicaments pour les maladies tropicales négligées (anti-infectieux oraux et associations pour usage hors AMM) ; preuve indirecte |

---

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69181040 | CRESEMBA 100 mg, gélule | Gélule | BASILEA PHARMACEUTICA DEUTSCHLAND (ALLEMAGNE) | Active |
| 60184590 | CRESEMBA 200 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | BASILEA PHARMACEUTICA DEUTSCHLAND (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-isavuconazonium-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CRESEMBA 200 mg, poudre pour solution à diluer pour perfusion (code CIS 60184590), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> CRESEMBA est indiqué chez les patients âgés de 1 an et plus dans le traitement de :
> • l’aspergillose invasive ;
> • la mucormycose chez les patients pour lesquels le traitement par amphotéricine B est inapproprié (voir rubriques 4.4 et 5.1)

Source : [CRESEMBA 200 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cresemba-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60184590 ; date d'AMM : 2015-10-15 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-isavuconazonium-1 -->

## Considérations de sécurité

- **Interactions médicamenteuses** : 177 interactions ont été recensées. Parmi les exemples figurant dans les données :
  - **Majeures** : clarithromycine, éliglustat, cisapride.
  - **Modérées** : hydrocortisone, metformine, pioglitazone, lopéramide, bupropion, aprépitant, triamcinolone, dexaméthasone, bétaméthasone, budésonide, cimétidine, saxagliptine, empagliflozine, linagliptine, clotrimazole.
  - **Mineure** : fidaxomicine.

Veuillez consulter la notice pour les mises en garde et contre-indications.

---

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la pneumocystose repose uniquement sur le score du modèle (L5), sans essai ni publication, et son fondement biologique est faible (absence d'ergostérol chez *Pneumocystis*, traitement de référence différent).

<!-- review:begin fr-lic-20261106-isavuconazonium-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La prédiction pour la pneumocystose repose uniquement sur le score du modèle (L5), sans essai ni publication, et son fondement biologique est faible (absence d'ergostérol chez *Pneumocystis*, traitement de référence différent). / En outre, les deux AMM françaises sont annulées et les données de sécurité de la notice sont absentes, ce qui empêche toute évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-isavuconazonium-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications), point bloquant.
- Compléter les données sur le mécanisme d'action via DrugBank.
- Pour la pneumocystose : données précliniques ou cliniques démontrant une activité de l'isavuconazole sur *Pneumocystis*.
- Pour le mycétome (piste secondaire plus plausible) : recherche ciblée de données in vitro ou cliniques sur l'eumycétome et clarification du statut réglementaire en France.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « En outre, les deux AMM françaises sont annulées et les données de sécurité de la notice sont absentes, ce qui empêche toute évaluation de sé » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cresemba (isavuconazonium sulfate) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7f73b8-586a-4df0-935f-fecd4696c16c) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CRESEMBA 200 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [CRESEMBA 200 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cresemba-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

