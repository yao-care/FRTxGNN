---
layout: default
title: Trabectedin
parent: Prédiction du modèle uniquement (L5)
nav_order: 776
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "trabectedin"
predicted_indications: ["female breast carcinoma"]
description: "Trabectedin : nouvelle indication prédite, Carcinome du sein féminin (female breast carcinoma) (niveau de preuve L5). En France, AMM dans la BDPM : 12 (valides : 12)"
---

# Trabectedin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Trabectedin: Carcinome du sein féminin (female breast carcinoma)
{: .text-alpha }

## Résumé en Une Phrase

La trabectédine est un agent antitumoral d'origine marine, initialement utilisé dans le traitement du cancer de l'ovaire (en association à la doxorubicine liposomale pégylée).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **carcinome du sein féminin**,
avec **1 essai clinique** (non démonstratif d'efficacité) et **20 publications** associées, dont quelques études de phase 2 spécifiques au cancer du sein.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Carcinome du sein féminin (female breast carcinoma) |
| Score de Prédiction TxGNN | 0.9973 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 12 sur 12) |
| Nombre d'AMM | 12 (valides : 12) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Trabectedin (traduction non officielle) : « La trabectédine est un médicament alkylant qui se lie aux résidus guanine dans le petit sillon de l'ADN, formant des adduits et entraînant une courbure de l'hélice d'ADN vers le grand sillon. La formation d'adduits déclenche une cascade d'événements pouvant affecter l'activité ultérieure des protéines de liaison à l'ADN, y compris certains facteurs de transcription, et des voies de réparation de l'ADN, entraînant une perturbation du cycle cellulaire et, à terme, la mort cellulaire. » Texte original en anglais : "Trabectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death." ([DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea), version du 2026-06-29 ; consulté le 2026-11-19). D'après les données compilées pour ce rapport et la littérature, la trabectédine se lie au petit sillon de l'ADN et alkyle la guanine en position N2, provoquant des cassures de l'ADN. Les cellules présentant un déficit de recombinaison homologue (par exemple, cancers du sein porteurs de mutations BRCA1/2) y seraient particulièrement sensibles.

Des travaux précliniques suggèrent aussi qu'elle module le microenvironnement tumoral en réduisant les macrophages associés aux tumeurs, et qu'elle pourrait potentialiser des approches immunitaires (par exemple l'IL-12 dans le cancer du sein triple négatif). Le cancer de l'ovaire et le cancer du sein partagent un contexte gynécologique et, pour certains sous-types, une biologie de déficit de réparation de l'ADN, ce qui rend l'hypothèse plausible, notamment pour les formes BRCA-déficientes et triple négatives.

Le score TxGNN très élevé est une prédiction computationnelle et ne constitue pas une preuve clinique.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | Phase 2 | Terminé | 76 | Étude de l'effet d'une dose unique de trabectédine sur l'intervalle QT chez des patients atteints de tumeurs solides avancées ; il ne s'agit pas d'un essai d'efficacité dans le cancer du sein |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [25239225](https://pubmed.ncbi.nlm.nih.gov/25239225/) | 2014 | Phase 2 randomisée | Clin Breast Cancer | Trabectédine en monothérapie dans le cancer du sein avancé après anthracycline et taxane, comparaison de 2 schémas d'administration |
| [24692579](https://pubmed.ncbi.nlm.nih.gov/24692579/) | 2014 | Phase 2 | Ann Oncol | Activité chez des porteuses de mutations germinales BRCA1/2 avec cancer du sein métastatique prétraité |
| [27266804](https://pubmed.ncbi.nlm.nih.gov/27266804/) | 2016 | Phase 2 | Clin Breast Cancer | Efficacité à 1,3 mg/m² dans le cancer du sein RH+/HER2- avancé, selon l'expression d'XPG |
| [19114300](https://pubmed.ncbi.nlm.nih.gov/19114300/) | 2009 | Phase 1 | Eur J Cancer | Trabectédine + doxorubicine dans les sarcomes des tissus mous et le cancer du sein avancé (9 patientes avec cancer du sein) |
| [26592307](https://pubmed.ncbi.nlm.nih.gov/26592307/) | 2016 | Revue | Expert Opin Investig Drugs | Revue de la trabectédine dans le cancer du sein et de son mécanisme d'action |
| [27710871](https://pubmed.ncbi.nlm.nih.gov/27710871/) | 2016 | Revue | Cancer Treat Rev | Trabectédine comme option chez les patients avec déficit BRCA |
| [39777457](https://pubmed.ncbi.nlm.nih.gov/39777457/) | 2025 | Préclinique | Cancer Immunol Res | La trabectédine renforce les effets antitumoraux de l'IL-12 dans le cancer du sein triple négatif |
| [24941346](https://pubmed.ncbi.nlm.nih.gov/24941346/) | 2014 | Préclinique | Eur Cytokine Netw | Effets anti-angiogéniques sur des cellules de cancer du sein humaines |
| [23792433](https://pubmed.ncbi.nlm.nih.gov/23792433/) | 2013 | Préclinique | Toxicol Lett | Induction différenciée de l'apoptose dans des lignées MCF-7 et MDA-MB-453 |
| [18410797](https://pubmed.ncbi.nlm.nih.gov/18410797/) | 2008 | Revue | Semin Oncol | Nouveaux agents dans le cancer du sein métastatique réfractaire aux anthracyclines et taxanes |

Les résultats chiffrés d'efficacité des études de phase 2 ne figurent pas dans les résumés disponibles ; ils doivent être vérifiés dans les articles complets.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 68850090 | TRABECTEDINE EG 1 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67470847 | TRABECTEDINE EVER PHARMA 1 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | EVER VALINJECT (AUTRICHE) | Active |
| 66547080 | TRABECTEDINE TEVA 0,25 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | TEVA (PAYS-BAS) | Active |
| 69228351 | TRABECTEDINE SUN 1 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SUN PHARMA FRANCE | Active |
| 66602114 | YONDELIS 0,25 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | PHARMA MAR | Active |
| 60457338 | YONDELIS 1 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | PHARMA MAR | Active |
| 68093114 | TRABECTEDINE TEVA 1 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | TEVA (PAYS-BAS) | Active |
| 68539189 | TRABECTEDINE SUN 0,25 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SUN PHARMA FRANCE | Active |
| 67036014 | TRABECTEDINE EG 0,25 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 63055444 | TRABECTEDINE EVER PHARMA 0,25 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | EVER VALINJECT (AUTRICHE) | Active |
| 65721788 | TRABECTEDINE ACCORD 1 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 68057335 | TRABECTEDINE ACCORD 0.25 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | ACCORD HEALTHCARE (ESPAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM recensées figurent dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261106-trabectedin-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Au total, 10 AMM sont recensées, toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261106-trabectedin-1 -->

<!-- review:begin fr-lsmpc-20261225-trabectedin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de YONDELIS 1 mg, poudre pour solution à diluer pour perfusion (code CIS 60457338), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Yondelis est indiqué chez les adultes atteints de sarcome des tissus mous évolué, après échec de traitements à base d’anthracyclines et d’ifosfamide ou chez les patients ne pouvant pas recevoir ces médicaments. Les données d’efficacité ont principalement été obtenues chez des patients atteints de liposarcome et de léiomyosarcome.

Source : [YONDELIS 1 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/yondelis-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60457338 ; date d'AMM : 2007-09-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-trabectedin-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Cytotoxique conventionnel (agent alkylant se liant à l'ADN, d'origine marine) |
| Risque de Myélosuppression | Élevé (neutropénie et thrombopénie de grade 3-4 observées chez environ 50 % et 20 % des patients selon la littérature) |
| Classification d'Émétogénicité | Données non disponibles ; veuillez consulter la notice |
| Éléments de Surveillance | NFS (avec différentielle), fonction hépatique (toxicité hépatique rapportée), fonction rénale ; surveillance de l'intervalle QT à considérer selon l'étude dédiée |
| Protection de Manipulation | Doit suivre les réglementations de manipulation des médicaments cytotoxiques |

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 450 interactions recensées. Parmi celles listées :
  - **Majeure** : clarithromycine
  - **Modérées** : dexaméthasone, aprépitant, cimétidine, métronidazole, miconazole, lévofloxacine, minocycline, simvastatine, rosuvastatine, bupropione, naltrexone, pioglitazone, rosiglitazone, acarbose, orlistat, oxandrolone, oxymétholone, acide chénodésoxycholique, métreleptine

Veuillez consulter la notice pour les mises en garde et contre-indications.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le rationnel mécanistique (déficit de réparation de l'ADN, microenvironnement tumoral) est plausible et des études de phase 2 existent dans le cancer du sein, mais le seul essai enregistré n'évalue pas l'efficacité et les données de preuve restent de niveau L3. Le médicament dispose d'AMM valides en France (statut des AMM : voir l'Aperçu rapide) (médicament commercialisé), mais les mises en garde de la notice sont indisponibles, ce qui bloque l'évaluation de sécurité.

<!-- review:begin fr-lic-20261124-trabectedin-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 10 AMM françaises sont valides » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-trabectedin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), lacune bloquante
- Compléter les données sur le mécanisme d'action (DrugBank)
- Examiner les résultats complets des phases 2 (NCT, PMID 25239225, 24692579, 27266804) et leur taux de réponse
- Cibler les sous-populations d'intérêt (BRCA1/2 mutées, triple négatif) et définir un plan de surveillance hématologique et hépatique
- Confirmer la compatibilité des voies d'administration et la similarité avec l'indication d'origine

<!-- review:begin fr-lic-20261106-trabectedin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Examiner les résultats complets des phases 2 (NCT, PMID 25239225, 24692579, 27266804) et leur taux de réponse / Vérifier la raison de l'annulation des AMM et le statut commercial réel en France » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-trabectedin-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-24 | Supprimé : « toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-11-06 | Supprimé : « Vérifier la raison de l'annulation des AMM et le statut commercial réel en France » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de YONDELIS 1 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [YONDELIS 1 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/yondelis-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

