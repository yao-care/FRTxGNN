---
layout: default
title: Cobimetinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 194
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "cobimetinib"
predicted_indications: ["amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia", "Mills syndrome", "lower motor neuron syndrome with late-adult onset", "trichomegaly-retina pigmentary degeneration-dwarfism syndrome", "lethal arthrogryposis-anterior horn cell disease syndrome", "amyotrohpic lateral sclerosis type 22", "monomelic amyotrophy"]
description: "Cobimetinib : nouvelle indication prédite, Sclérose latérale amyotrophique (amyotrophic lateral sclerosis) (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Cobimetinib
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

## Cobimetinib: Sclérose latérale amyotrophique (amyotrophic lateral sclerosis)
{: .text-alpha }

## Résumé en Une Phrase

Le cobimétinib était initialement utilisé pour le traitement du mélanome métastatique.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **sclérose latérale amyotrophique (SLA)**,
mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction du modèle uniquement.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Sclérose latérale amyotrophique (amyotrophic lateral sclerosis) |
| Score de Prédiction TxGNN | 0.9973 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cobimetinib (traduction non officielle) : « Le cobimétinib est un inhibiteur réversible de la protéine kinase activée par les mitogènes (MAPK)/kinase 1 régulée par les signaux extracellulaires (MEK1) et de MEK2. Les protéines MEK sont des régulateurs en amont de la voie de la kinase régulée par les signaux extracellulaires (ERK), qui favorise la prolifération cellulaire. » Texte original en anglais : "Cobimetinib is a reversible inhibitor of mitogen-activated protein kinase (MAPK)/extracellular signal regulated kinase 1 (MEK1) and MEK2. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation." ([DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6), version du 2026-07-29 ; consulté le 2026-11-19). Sur la base des informations connues, le cobimétinib appartient à la classe des inhibiteurs de MEK1/2, qui bloquent la voie MAPK/ERK. Son efficacité dans le mélanome métastatique (généralement en association avec un inhibiteur de BRAF) relève de cette classe pharmacologique.

L'activation de la voie MAPK/ERK a été évoquée dans la neuroinflammation et les réponses de stress des motoneurones dans la SLA. Un lien plausible existe donc, mais il n'est pas validé. Le score TxGNN est très élevé (0,9973), sans aucun essai ni publication dans les données fournies.

Un point affaiblit encore l'hypothèse : la pénétration du cobimétinib dans le système nerveux central est limitée (substrat de la P-gp). La prédiction doit être considérée comme une simple génération d'hypothèse.

**Autres prédictions du modèle (toutes de niveau L5, sans aucune preuve) :** la majorité se situe dans le spectre des maladies du motoneurone (SLA de type 22, prédisposition à la SLA, syndrome de Mills, syndrome du motoneurone inférieur de l'adulte tardif, amyotrophie monomélique, syndrome arthrogrypose létale-corne antérieure). Plusieurs doivent être interprétées avec prudence :
- La « prédisposition à la SLA » est vraisemblablement un doublon du signal SLA, et non une indication thérapeutique distincte.
- L'amyotrophie monomélique est généralement autolimitée ; le rapport bénéfice/risque d'un inhibiteur de MEK toxique est défavorable.
- Pour le syndrome trichomégalie-dégénérescence rétinienne pigmentaire-nanisme, les inhibiteurs de MEK sont associés à une toxicité rétinienne (rétinopathie séreuse), ce qui constitue une préoccupation de sécurité.
- Pour la polymicrogyrie parasagittale pariéto-occipitale bilatérale et la dysplasie spondylométaphysaire axiale, aucun lien mécanistique n'est étayé.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65045274 | COTELLIC 20 mg, comprimé pelliculé | Comprimé pelliculé | ROCHE REGISTRATION (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-cobimetinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de COTELLIC 20 mg, comprimé pelliculé (code CIS 65045274), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Cotellic est indiqué en association au vemurafenib dans le traitement des patients adultes atteints d’un mélanome non résécable ou métastatique porteur d’une mutation BRAF V600 (voir rubriques 4.4 et 5.1).

Source : [COTELLIC 20 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cotellic-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 65045274 ; date d'AMM : 2015-11-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cobimetinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de MEK1/2) |
| Risque de Myélosuppression | Veuillez consulter les mises en garde et précautions de la notice |
| Classification d'Émétogénicité | Veuillez consulter les mises en garde et précautions de la notice |
| Éléments de Surveillance | Fonction hépatique, CPK (risque de rhabdomyolyse), examen ophtalmologique (rétinopathie), toxicité cutanée et digestive |
| Protection de Manipulation | Veuillez consulter la notice |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 266 interactions ont été identifiées. Parmi celles listées dans les données compilées, les interactions de niveau **majeur** concernent : aprépitant, dexaméthasone, clarithromycine, cobicistat et samarium (153Sm) lexidronam. Des interactions de niveau modéré sont notamment rapportées avec la cimétidine, le clotrimazole, le miconazole, l'éliglustat, la métréleptine, la naltrexone, le rolapitant, la troglitazone, le déférasirox, la palifermine, le chlorure de strontium Sr-89, le fostamatinib, le ticagrélor, la quinine et l'ivacaftor.
- **Signaux de toxicité de classe (issus de l'analyse des prédictions)** : éruption cutanée, diarrhée, élévation des CPK/rhabdomyolyse et rétinopathie.

Les mises en garde et contre-indications officielles ne sont pas disponibles ; veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai clinique ni publication. La pénétration limitée dans le SNC et le profil de toxicité des inhibiteurs de MEK affaiblissent le rapport bénéfice/risque.

<!-- review:begin fr-lic-20261106-cobimetinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La pénétration limitée dans le SNC et le profil de toxicité des inhibiteurs de MEK affaiblissent le rapport bénéfice/risque. De plus, l'AMM française est annulée, et les données de sécurité de la notice manquent (point bloquant). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cobimetinib-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde et contre-indications) afin de permettre le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Études précliniques de la voie MAPK/ERK dans des modèles de SLA, avec évaluation de l'exposition cérébrale du cobimétinib
- Revue systématique de la littérature et des registres d'essais sur les inhibiteurs de MEK dans les maladies du motoneurone

<!-- review:begin fr-lic-20261106-cobimetinib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Revue systématique de la littérature et des registres d'essais sur les inhibiteurs de MEK dans les maladies du motoneurone / Clarifier la pertinence de l'AMM annulée (disponibilité du produit en France) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cobimetinib-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, l'AMM française est annulée, et les données de sécurité de la notice manquent (point bloquant) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Clarifier la pertinence de l'AMM annulée (disponibilité du produit en France) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de COTELLIC 20 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [COTELLIC 20 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cotellic-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

