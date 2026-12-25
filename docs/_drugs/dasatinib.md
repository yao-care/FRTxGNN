---
layout: default
title: Dasatinib
parent: Preuves élevées (L1-L2)
nav_order: 218
evidence_level: L2
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "DASATINIB"
predicted_indications: ["Ewing sarcoma", "liposarcoma", "fibromatosis, gingival", "dermatofibrosarcoma protuberans", "ovarian myxoid liposarcoma", "ganglioneuroblastoma (disease)", "vertebral anomalies and variable endocrine and T-cell dysfunction", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung"]
description: "Dasatinib : nouvelle indication prédite, Sarcome d'Ewing (Ewing sarcoma) (niveau de preuve L2). En France, AMM dans la BDPM : au moins 20"
---

# Dasatinib
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **9** 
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

## Dasatinib: Sarcome d'Ewing (Ewing sarcoma)
{: .text-alpha }

## Resume en Une Phrase

Dasatinib est un inhibiteur de tyrosine kinases, initialement utilisé pour le traitement de la leucémie myéloïde chronique BCR-ABL1 positive (y compris en phase blastique).
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **sarcome d'Ewing**, mais les preuves restent limitées : **2 essais cliniques** (Phase 1/2 terminé prématurément et Phase 2 en sarcomes mixtes) et **10 publications**, majoritairement précliniques, soutiennent actuellement cette direction.

---

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Predite | Sarcome d'Ewing (Ewing sarcoma) |
| Score de Prediction TxGNN | 0.9990 |
| Niveau de Preuve | L2 (selon les données compilées ; voir la réserve ci-dessous) |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Decision Recommandee | Hold |

*Réserve sur le niveau de preuve : les données compilées attribuent L2, mais les deux essais disponibles ne sont ni des ECR de Phase 2/3 ni concluants. L'essai de Phase 2 (NCT00464620) est à un seul bras, et une revue indique que dasatinib a échoué en monothérapie dans le sarcome d'Ewing. Une lecture prudente situerait donc ce niveau plutôt entre L3 et L4.*

---

## Pourquoi Cette Prediction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Dasatinib (traduction non officielle) : « Le dasatinib, à des concentrations nanomolaires, inhibe les kinases suivantes : BCR-ABL, famille SRC (SRC, LCK, YES, FYN), c-KIT, EPHA2 et PDGFRβ. D'après des études de modélisation, le dasatinib se lierait à de multiples conformations de la kinase ABL. » Texte original en anglais : "Dasatinib, at nanomolar concentrations, inhibits the following kinases: BCR-ABL, SRC family (SRC, LCK, YES, FYN), c-KIT, EPHA2, and PDGFRβ. Based on modeling studies, dasatinib is predicted to bind to multiple conformations of the ABL kinase." ([DailyMed: Sprycel (dasatinib) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4764f37b-c9e6-4ede-bcc2-8a03b7c521df), version du 2026-10-16 ; consulté le 2026-11-19). D'après la littérature, dasatinib inhibite BCR-ABL ainsi que les kinases de la famille SRC, et possède aussi une activité contre c-KIT et PDGFR. Son efficacité dans la leucémie myéloïde chronique repose sur l'inhibition de BCR-ABL.

Le lien avec le sarcome d'Ewing passe par SRC et non par BCR-ABL. Des études précliniques montrent que SRC favorise la formation d'invadopodes, la migration et l'invasion des cellules d'Ewing, et que dasatinib inhibe la migration et induit l'apoptose dans des cellules de sarcomes osseux dépendantes de SRC. La voie FAK-SRC est proposée comme cible dans ce sarcome.

Ce lien est plausible, mais il n'a pas été confirmé en clinique. Une revue de 2022 rapporte que dasatinib en monothérapie a échoué dans un essai de Phase 2 incluant des sarcomes d'Ewing et des rhabdomyosarcomes. Les pistes actuelles portent donc plutôt sur des associations, par exemple le schéma RIST (rapamycine, irinotécan, dasatinib, témozolomide), décrit dans une série de cas de 2026.

---

## Preuves d'Essais Cliniques

| Numero d'Essai | Phase | Statut | Inscription | Resultats Principaux |
|---------|------|------|------|---------|
| [NCT00788125](https://clinicaltrials.gov/study/NCT00788125) | Phase 1/2 | Terminé (arrêt anticipé) | 7 | Dasatinib avec ifosfamide, carboplatine et étoposide en pédiatrie ; seulement 7 patients, donc très peu d'informations sur l'efficacité et la sécurité |
| [NCT00464620](https://clinicaltrials.gov/study/NCT00464620) | Phase 2 | Terminé | 366 | Dasatinib en monothérapie dans les sarcomes avancés (taux de réponse, survie sans progression à 6 mois) ; population mixte, résultats spécifiques au sarcome d'Ewing non fournis |

---

## Preuves de la Litterature

| PMID | Annee | Type | Revue | Resultats Principaux |
|------|-----|------|------|---------|
| [42804591](https://pubmed.ncbi.nlm.nih.gov/42804591/) | 2026 | Série de cas | J Pediatr Hematol Oncol | Expérience monocentrique du schéma RIST (rapamycine, irinotécan, dasatinib, témozolomide) dans le sarcome d'Ewing en rechute |
| [35655525](https://pubmed.ncbi.nlm.nih.gov/35655525/) | 2022 | Revue | Sarcoma | Ciblage du complexe FAK-SRC ; dasatinib en monothérapie a échoué dans le sarcome d'Ewing et le rhabdomyosarcome en Phase 2 |
| [26170970](https://pubmed.ncbi.nlm.nih.gov/26170970/) | 2015 | Revue | Oncol Lett | Importance de la signalisation SRC dans les sarcomes et faisabilité de SRC comme cible |
| [17363602](https://pubmed.ncbi.nlm.nih.gov/17363602/) | 2007 | In vitro | Cancer Res | Dasatinib inhibe la migration et l'invasion de lignées de sarcomes et induit l'apoptose dans les sarcomes osseux dépendants de SRC |
| [18202781](https://pubmed.ncbi.nlm.nih.gov/18202781/) | 2008 | In vitro | Oncol Rep | Activité antiproliférative et antimigratoire de dasatinib dans des lignées de neuroblastome et de sarcome d'Ewing |
| [27566104](https://pubmed.ncbi.nlm.nih.gov/27566104/) | 2016 | In vitro | Neoplasia | Le stress microenvironnemental active l'invasion des cellules d'Ewing via SRC |
| [31521948](https://pubmed.ncbi.nlm.nih.gov/31521948/) | 2019 | In vitro | Neoplasia | Coopération entre ténascine C et SRC dans la formation d'invadopodes du sarcome d'Ewing |
| [35190971](https://pubmed.ncbi.nlm.nih.gov/35190971/) | 2022 | Revue | Curr Treat Options Oncol | Traitement systémique du chondrosarcome (pertinence indirecte pour le sarcome d'Ewing) |

---

## Informations de Marche en France

Le texte d'indication approuvée n'est pas renseigné.

<!-- review:begin fr-lic-20261106-dasatinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont toutes annulées ; le texte d'indication approuvée n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-dasatinib-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 60926629 | DASATINIB SANDOZ 100 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 64498745 | DASATINIB KRKA 100 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 61237544 | DASATINIB BIOGARAN 50 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 66031135 | DASATINIB VIATRIS 20 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 63719525 | DASATINIB ZENTIVA 100 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 63697057 | DASATINIB ZENTIVA 140 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 67089180 | DASATINIB KRKA 50 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 61184814 | DASATINIB VIVANTA 100 mg, comprimé pelliculé | Comprimé pelliculé | VIVANTA GENERICS (RÉPUBLIQUE TCHÈQUE) | Active |
| 64217130 | DASATINIB ZENTIVA 20 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 63054335 | DASATINIB BIOGARAN 100 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 63834189 | DASATINIB VIVANTA 50 mg, comprimé pelliculé | Comprimé pelliculé | VIVANTA GENERICS (RÉPUBLIQUE TCHÈQUE) | Active |
| 69871956 | DASATINIB VIATRIS 100 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 69832939 | DASATINIB BIOGARAN 20 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 61881382 | DASATINIB BIOGARAN 140 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 60889547 | DASATINIB VIVANTA 20 mg, comprimé pelliculé | Comprimé pelliculé | VIVANTA GENERICS (RÉPUBLIQUE TCHÈQUE) | Active |
| 62316578 | DASATINIB EG 140 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 63779682 | DASATINIB VIVANTA 70 mg, comprimé pelliculé | Comprimé pelliculé | VIVANTA GENERICS (RÉPUBLIQUE TCHÈQUE) | Active |
| 65729112 | DASATINIB VIATRIS 70 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 68135773 | DASATINIB EG 100 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 68228291 | DASATINIB SANDOZ 140 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-dasatinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DASATINIB SANDOZ 100 mg, comprimé pelliculé (code CIS 60926629), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> DASATINIB SANDOZ est indiqué chez les patients adultes atteints de :
> · leucémie myéloïde chronique (LMC) à Chromosome Philadelphie (Ph+) en phase chronique nouvellement diagnostiquée,
> · LMC en phase chronique, accélérée ou blastique en cas de résistance ou d’intolérance à un traitement antérieur incluant l'imatinib,
> · leucémie aiguë lymphoblastique (LAL) et de LMC en phase blastique lymphoïde Ph+ en cas de résistance ou intolérance à un traitement antérieur.

Source : [DASATINIB SANDOZ 100 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60926629/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60926629 ; date d'AMM : 2018-10-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-dasatinib-1 -->

## Cytotoxicite

| Element | Contenu |
|------|------|
| Classification de Cytotoxicite | Thérapie ciblée (inhibiteur de tyrosine kinases) |
| Risque de Myélosuppression | Élevé : la thrombopénie, la neutropénie et l'anémie figurent parmi les contre-indications relevées dans le graphe de connaissances, ce qui indique un risque hématologique à surveiller |
| Classification d'Emetogenicite | Faible à moyenne (estimation selon la classe ; non précisée dans les données compilées) |
| Elements de Surveillance | NFS avec formule, fonction hépatique, ECG (intervalle QT), surveillance des épanchements pleuraux et péricardiques |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

---

## Considerations de Securite

- **Contre-indications ou terrains à risque (issus du graphe de connaissances, et non du texte de la notice)** : syndrome du QT long (y compris familial), torsades de pointes, maladie hépatique, maladie de la vésicule biliaire, thrombopénie, neutropénie, agranulocytose, anémie, insuffisance cardiaque (congestive), infarctus du myocarde, hémoglobinopathie, ulcère gastroduodénal actif, hémorragie intracérébrale, épanchement péricardique et hémopéricarde.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - *Majeures* : famotidine, ranitidine, cimétidine, oméprazole, rabéprazole (antiacides et inhibiteurs de la sécrétion gastrique, avec réduction possible de l'absorption), dexaméthasone, acide acétylsalicylique, clarithromycine.
  - *Modérées* : hydrocortisone, budésonide, lopéramide, aprépitant, bisacodyl, oxyde de magnésium, hydroxyde d'aluminium, carbonate de calcium, saxagliptine, huile de ricin, polyéthylène glycol.

Les mises en garde et contre-indications issues de la notice de l'ANSM ne sont pas disponibles : veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Etapes

**Décision : Hold**

**Justification :**
- Le mécanisme (inhibition de SRC) est plausible et appuyé par des données précliniques, mais l'efficacité clinique dans le sarcome d'Ewing n'est pas démontrée, et dasatinib en monothérapie a échoué dans un essai de Phase 2. Les seuls éléments cliniques sont un essai terminé prématurément (7 patients), un essai en population mixte de sarcomes et une série de cas.

**Pour avancer, les éléments suivants sont nécessaires :**
- Résultats de l'essai NCT00464620 propres au sous-groupe sarcome d'Ewing
- Données prospectives sur les associations (par exemple le schéma RIST), idéalement dans un essai contrôlé
- Texte de la notice ANSM (mises en garde, contre-indications) et clarification du statut réglementaire
- Données détaillées sur le mécanisme d'action
- Plan de surveillance de sécurité (hématologique, cardiaque, épanchements), notamment en population pédiatrique

<!-- review:begin fr-lic-20261115-dasatinib-1 -->

> **Correction de vérification (2026-11-15)**: Texte initial : « clarification du statut réglementaire des AMM annulées » D’après la BDPM complète (CIS_bdpm et CIS_COMPO_bdpm, 2026-11-15), les spécialités contenant DASATINIB comptent 45 AMM, dont 45 actives ; aucune n’est abrogée ou archivée. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt).

<!-- review:end fr-lic-20261115-dasatinib-1 -->

---

*Les indications des rangs 3 à 10 reposent sur des preuves précliniques ou sur la seule prédiction du modèle.*

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es 20 AMM recensées sont toutes annulées ; l » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-15 | « clarification du statut réglementaire des AMM annu » → « clarification du statut réglementaire » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Sprycel (dasatinib) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4764f37b-c9e6-4ede-bcc2-8a03b7c521df) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DASATINIB SANDOZ 100 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [DASATINIB SANDOZ 100 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60926629/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

