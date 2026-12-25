---
layout: default
title: Eribulin
parent: Prédiction du modèle uniquement (L5)
nav_order: 295
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "eribulin"
predicted_indications: ["autosomal recessive familial Mediterranean fever", "dermatofibrosarcoma protuberans", "pleural mesothelioma", "malignant peritoneal mesothelioma", "pleural adenomatoid tumor", "pleural biphasic mesothelioma", "fibroblastic neoplasm", "pleural epithelioid mesothelioma", "heart fibrosarcoma"]
description: "Eribulin : nouvelle indication prédite, Autosomal recessive familial Mediterranean fever (niveau de preuve L5). En France, AMM dans la BDPM : 5 (valides : 5)"
---

# Eribulin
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

## Eribulin: Autosomal recessive familial Mediterranean fever
{: .text-alpha }

## Résumé en Une Phrase

L'éribuline est un agent antimitotique (inhibiteur de la dynamique des microtubules) utilisé à l'origine pour le traitement du liposarcome.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **néoplasme fibroblastique** (par exemple la tumeur fibreuse solitaire), avec **1 essai clinique** de phase 2 et **8 publications** soutenant actuellement cette direction, essentiellement précliniques.

*Remarque : parmi les 10 indications prédites, le néoplasme fibroblastique (rang 8 du modèle) est la seule à disposer d'un essai clinique. Il a été retenu comme indication principale de ce rapport, car il est le mieux documenté. Les autres prédictions n'ont aucune preuve ou des preuves très limitées.*

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Autosomal recessive familial Mediterranean fever |
| Score de Prédiction TxGNN | 0.9982 |
| Niveau de Preuve | L5 (un essai de phase 2 terminé, sans résultats disponibles) |
| Statut de Marché en France | Commercialisé (autorisations valides : 5 sur 5) |
| Nombre d'AMM | 5 (valides : 5) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Eribulin (traduction non officielle) : « L'éribuline inhibe la phase de croissance des microtubules sans affecter la phase de raccourcissement et séquestre la tubuline en agrégats non productifs. L'éribuline exerce ses effets via un mécanisme antimitotique basé sur la tubuline, entraînant un blocage du cycle cellulaire en phase G 2 /M, une désorganisation des fuseaux mitotiques et, finalement, une mort cellulaire par apoptose après un blocage mitotique prolongé. » Texte original en anglais : "Eribulin inhibits the growth phase of microtubules without affecting the shortening phase and sequesters tubulin into nonproductive aggregates. Eribulin exerts its effects via a tubulin-based antimitotic mechanism leading to G 2 /M cell-cycle block, disruption of mitotic spindles, and, ultimately, apoptotic cell death after prolonged mitotic blockage." ([DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822), version du 2025-11-07 ; consulté le 2026-11-19). Sur la base des informations connues, l'éribuline est un inhibiteur de la dynamique des microtubules (agent anti-tubuline). Son efficacité dans le liposarcome est reconnue, et elle est également utilisée comme chimiothérapie de deuxième ligne dans les sarcomes des tissus mous.

Le liposarcome et les néoplasmes fibroblastiques (dont la tumeur fibreuse solitaire et le fibrosarcome) sont tous deux des tumeurs mésenchymateuses. Une activité antimitotique est donc plausible. Les travaux précliniques sur des lignées de fibrosarcome (HT1080) montrent une sensibilité à l'éribuline, des mécanismes de résistance, ainsi qu'une synergie avec la méthioninase recombinante. Des modèles de xénogreffes de tumeur fibreuse solitaire suggèrent aussi un potentiel de l'éribuline.

Cette cohérence biologique reste toutefois indirecte : aucune donnée d'efficacité clinique n'est disponible, et la similarité formelle avec l'indication d'origine n'a pas été évaluée.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT03840772](https://clinicaltrials.gov/study/NCT03840772) | Phase 2 | Terminé | 16 | Étude ERASING : éribuline dans la tumeur fibreuse solitaire avancée (groupe italien des sarcomes). Résultats non fournis ; petit effectif |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [38136399](https://pubmed.ncbi.nlm.nih.gov/38136399/) | 2023 | Revue | Cancers | Diagnostic et traitement des tumeurs fibreuses solitaires extraméningées |
| [28284173](https://pubmed.ncbi.nlm.nih.gov/28284173/) | 2017 | Préclinique (xénogreffe) | Eur J Cancer | Xénogreffes de tumeur fibreuse solitaire : forte sensibilité à doxorubicine/dacarbazine ; efficacité potentielle de la trabectédine ou de l'éribuline |
| [38423656](https://pubmed.ncbi.nlm.nih.gov/38423656/) | 2024 | Préclinique (in vitro) | Anticancer Res | Synergie de la méthioninase recombinante et de l'éribuline sur les cellules de fibrosarcome, mais pas sur les fibroblastes normaux |
| [39197933](https://pubmed.ncbi.nlm.nih.gov/39197933/) | 2024 | Préclinique (in vitro) | Anticancer Res | La méthioninase recombinante multiplie par 16 l'efficacité de l'éribuline dans des cellules HT1080 très résistantes |
| [40295012](https://pubmed.ncbi.nlm.nih.gov/40295012/) | 2025 | Préclinique (in vitro/souris) | In Vivo | Les cellules HT1080 super-résistantes à l'éribuline sont plus malignes mais contrôlées par la combinaison éribuline + restriction en méthionine chez la souris |

*Trois autres publications (lignées cellulaires de myxofibrosarcome, rapport de cas sur une tumeur des gaines nerveuses périphériques traitée par entrectinib) sont peu pertinentes pour l'éribuline et ne sont pas détaillées.*

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63816522 | HALAVEN 0,44 mg/ml, solution injectable | Solution injectable | EISAI (ALLEMAGNE) | Active |
| 63980742 | ERIBULINE EVER PHARMA 0,44 mg/mL, solution injectable | Solution injectable | EVER VALINJECT (AUTRICHE) | Active |
| 62435664 | ERIBULINE ZENTIVA 0,44 mg/mL, solution injectable | Solution injectable | ZENTIVA FRANCE | Active |
| 60267292 | ERIBULINE ADVANZ PHARMA 0,44 mg/mL, solution injectable | Solution injectable | ADVANZ PHARMA LIMITED | Active |
| 64894431 | ERIBULINE BAXTER 0,44 mg/mL, solution injectable | Solution injectable | BAXTER HOLDING (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-eribulin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ERIBULINE ADVANZ PHARMA 0,44 mg/mL, solution injectable (code CIS 60267292), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> ERIBULINE ADVANZ PHARMA 0,44 mg/mL, solution injectable est indiqué dans le traitement des patients adultes atteints d’un cancer du sein localement avancé ou métastatique, dont la maladie a progressé après au moins un protocole de chimiothérapie pour le traitement du stade avancé (voir rubrique 5.1). Le traitement antérieur, en situation adjuvante ou métastatique, doit avoir comporté une anthracycline et un taxane, sauf chez les patients ne pouvant pas recevoir ces traitements.

Source : [ERIBULINE ADVANZ PHARMA 0,44 mg/mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60267292/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60267292 ; date d'AMM : 2023-09-14 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-eribulin-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (inhibiteur de la dynamique des microtubules, agent anti-tubuline) |
| Risque de Myélosuppression | Élevé : la neutropénie, l'agranulocytose et la thrombocytopénie figurent parmi les contre-indications/conditions à risque du graphe de connaissances |
| Classification d'Émétogénicité | Veuillez consulter la notice |
| Éléments de Surveillance | NFS avec formule (neutrophiles, plaquettes), électrolytes (kaliémie), ECG (intervalle QT), fonction hépatique et rénale, examen neurologique (neuropathie périphérique) |
| Protection de Manipulation | Appliquer les règles de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Pathologies associées à un risque (graphe de connaissances, non issues de la notice)** : syndrome du QT long (y compris familial), thrombopénie, déficit en potassium, neutropénie, agranulocytose, maladie du système nerveux périphérique, neuropathie périphérique, constipation.
- **Interactions médicamenteuses** : 375 interactions recensées. Parmi celles listées, deux sont de niveau **majeur** : **dolasétron** et **cisapride** (risque probable lié à l'allongement du QT). Les interactions de niveau modéré incluent notamment l'ondansétron, le palonosétron, la clarithromycine, la lévofloxacine, le métronidazole, le tinidazole, la rosuvastatine, la simvastatine, la famotidine, le lopéramide et plusieurs laxatifs (bisacodyl, picosulfate, lactulose, lactitol, polyéthylène glycol, sulfate de sodium, huile de ricin).

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves se limitent à un petit essai de phase 2 (16 patients) sans résultats disponibles et à des études précliniques ; aucune donnée de phase 3 n'existe.
- Les neuf autres indications prédites (dont la fièvre méditerranéenne familiale, les mésothéliomes, le dermatofibrosarcome protubérant et le sarcome cardiaque) reposent presque uniquement sur la prédiction du modèle et restent en suspens.

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice officielle (ANSM) avec mises en garde et contre-indications
- Données détaillées sur le mécanisme d'action (DrugBank)
- Résultats publiés de l'essai ERASING (NCT03840772) : taux de réponse, survie sans progression, tolérance
- Revue ciblée de la littérature sur l'éribuline dans la tumeur fibreuse solitaire et le fibrosarcome
- Clarification du statut réglementaire actuel de l'éribuline en France
- Plan de surveillance de sécurité (hématologique, cardiaque/QT, neurologique) et gestion des interactions majeures

<!-- review:begin fr-lic-20261106-eribulin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire actuel de l'éribuline en France (AMM annulées vs. produits commercialisés) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-eribulin-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées vs. produits commercialisés) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ERIBULINE ADVANZ PHARMA 0,44 mg/mL, solution injectable est citée | Section sourcée ajoutée | [ERIBULINE ADVANZ PHARMA 0,44 mg/mL, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60267292/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

