---
layout: default
title: Goserelin
parent: Preuves élevées (L1-L2)
nav_order: 371
evidence_level: L2
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "goserelin"
predicted_indications: ["amenorrhea (disease)", "renal hypoplasia (disease)", "renal hypoplasia, bilateral"]
description: "Goserelin : nouvelle indication prédite, Aménorrhée (amenorrhea (disease)) (niveau de preuve L2). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Goserelin
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **3** 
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

## Goserelin: Aménorrhée (amenorrhea (disease))
{: .text-alpha }

## Résumé en Une Phrase

La goséréline est un agoniste de la GnRH, initialement utilisé pour le traitement de l'endométriose.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**aménorrhée**, mais il s'agit surtout d'un effet pharmacodynamique recherché (suppression ovarienne réversible) plutôt que du traitement d'une aménorrhée pathologique.
Les données compilées pour ce rapport comptent **1 essai clinique** (de pertinence indirecte) et **15 publications**, dont quelques essais randomisés portant surtout sur le cancer du sein.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Aménorrhée (amenorrhea (disease)) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L2 (selon l'évaluation des données ; preuve directe limitée, voir ci-dessous) |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Goserelin (traduction non officielle) : « ZOLADEX est un analogue décapeptidique synthétique de la GnRH. ZOLADEX agit comme un inhibiteur de la sécrétion hypophysaire de gonadotrophines lorsqu'il est administré sous forme de formulation biodégradable. Dans les études chez l'animal et in vitro, l'administration de goséréline a entraîné la régression ou l'inhibition de la croissance de la tumeur mammaire hormonosensible induite par le diméthylbenzanthracène (DMBA) chez le rat et de la tumeur prostatique Dunning R3327. » Texte original en anglais : "ZOLADEX is a synthetic decapeptide analogue of GnRH. ZOLADEX acts as an inhibitor of pituitary gonadotropin secretion when administered in the biodegradable formulation. In animal and in vitro studies, administration of goserelin resulted in the regression or inhibition of growth of the hormonally sensitive dimethylbenzanthracene (DMBA)-induced rat mammary tumor and Dunning R3327 prostate tumor." ([DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3), version du 2026-03-24 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques établies, la goséréline est un agoniste de la GnRH : une administration continue désensibilise les récepteurs de la GnRH de l'hypophyse, ce qui réduit la sécrétion de LH et de FSH puis la production d'œstradiol par les ovaires. Il en résulte une aménorrhée réversible.

Cet effet est bien documenté dans le cancer du sein de la femme non ménopausée (suppression ou ablation ovarienne) et dans l'endométriose, l'indication d'origine. L'aménorrhée est donc ici une conséquence attendue du traitement, et non une maladie que le médicament guérirait. Elle pourrait servir à supprimer les menstruations (saignements abondants, contexte de chimiothérapie, protection ovarienne).

Il faut en revanche noter que la goséréline ne traiterait pas les aménorrhées d'origine hypothalamique ou autres, qu'elle pourrait même aggraver. Le score élevé du modèle reflète donc surtout cette association pharmacodynamique, et non un bénéfice thérapeutique sur l'aménorrhée pathologique.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02132390](https://clinicaltrials.gov/study/NCT02132390) | Phase 3 | Inconnu | 300 | Torémifène adjuvant avec ou sans goséréline chez des femmes non ménopausées atteintes d'un cancer du sein à récepteurs hormonaux positifs, avec ou sans aménorrhée induite par la chimiothérapie. L'aménorrhée n'est pas le critère principal ; le soutien est indirect. |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [12488406](https://pubmed.ncbi.nlm.nih.gov/12488406/) | 2002 | ECR | J Clin Oncol | Goséréline versus CMF en adjuvant chez des patientes non ménopausées avec cancer du sein à ganglions positifs (étude ZEBRA) |
| [14679153](https://pubmed.ncbi.nlm.nih.gov/14679153/) | 2003 | ECR | J Natl Cancer Inst | Chimiothérapie suivie de goséréline versus chaque modalité seule (IBCSG Trial VIII) |
| [17159194](https://pubmed.ncbi.nlm.nih.gov/17159194/) | 2007 | ECR (analyse secondaire) | J Clin Oncol | Impact sur l'aménorrhée, les bouffées de chaleur et la qualité de vie (IBCSG VIII) |
| [8513962](https://pubmed.ncbi.nlm.nih.gov/8513962/) | 1993 | ECR | Fertil Steril | Agoniste de la GnRH versus contraceptif oral faiblement dosé pour la douleur pelvienne de l'endométriose |
| [28472240](https://pubmed.ncbi.nlm.nih.gov/28472240/) | 2017 | Revue/Méta-analyse | Ann Oncol | Essai OPTION : agoniste de la GnRH pour protéger les ovaires pendant la chimiothérapie du cancer du sein précoce |
| [25187267](https://pubmed.ncbi.nlm.nih.gov/25187267/) | 2015 | Cohorte | Cancer Res Treat | Ablation ovarienne par goséréline et survie en l'absence d'aménorrhée induite par la chimiothérapie |
| [26951320](https://pubmed.ncbi.nlm.nih.gov/26951320/) | 2016 | Cohorte | J Clin Oncol | Faut-il surveiller l'œstradiol sous suppression ovarienne ? |
| [1533675](https://pubmed.ncbi.nlm.nih.gov/1533675/) | 1992 | Revue | J R Army Med Corps | Induction thérapeutique de l'aménorrhée ; la goséréline est présentée comme très efficace |
| [12353820](https://pubmed.ncbi.nlm.nih.gov/12353820/) | 2002 | Revue | Breast Cancer Res Treat | Agonistes de la LHRH dans le cancer du sein précoce : ablation ovarienne réversible |
| [12734855](https://pubmed.ncbi.nlm.nih.gov/12734855/) | 2003 | Revue | Br J Surg | Ablation ovarienne en adjuvant dans le cancer du sein |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66669173 | ZOLADEX 10,8 mg, implant en seringue préremplie pour voie sous-cutanée | Implant | ASTRAZENECA | Active |
| 67037162 | ZOLADEX 3,6 mg, implant en seringue préremplie pour voie sous-cutanée | Implant | ASTRAZENECA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-goserelin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de ZOLADEX 10,8 mg, implant en seringue préremplie pour voie sous-cutanée (code CIS 66669173), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Zoladex est indiqué chez l’adulte dans le :
> · Traitement du cancer de la prostate métastasé.
> · Traitement adjuvant à la radiothérapie externe dans le cancer de la prostate localement avancé (stade T3 -T4 de la classification TNM ou stade C de la classification AUA).

Source : [ZOLADEX 10,8 mg, implant en seringue préremplie pour voie sous-cutanée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66669173/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66669173 ; date d'AMM : 1995-10-09 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-goserelin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (à confirmer avec la notice, il ne s'agit pas du texte officiel) : hypertension artérielle, hyperglycémie, diabète, acidocétose diabétique, hypercalcémie, néphrocalcinose, troubles du métabolisme du phosphore, obésité (dont obésité monogénique), obstruction des voies urinaires.
- **Interactions médicamenteuses** : 371 interactions recensées. Parmi celles listées, une est **majeure** (dolasétron) ; les autres sont modérées, notamment avec les antidiabétiques (acarbose, metformine, glimépiride, chlorpropamide, inhibiteurs de la DPP-4, inhibiteurs du SGLT2, agonistes du GLP-1), la clarithromycine, le palonosétron, le famotidine, le lopéramide et plusieurs laxatifs (bisacodyl, acide picosulfurique, polyéthylène glycol).

Les mises en garde et contre-indications officielles de la notice n'ont pas été obtenues : veuillez consulter la notice pour les informations de sécurité complètes.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- L'aménorrhée est un effet pharmacodynamique attendu de la goséréline, et non une indication thérapeutique démontrée. Le seul essai clinique est indirect (critère oncologique) et aucune preuve directe n'étaye un traitement de l'aménorrhée pathologique.
- Les données de sécurité officielles sont absentes, ce qui bloque le passage au criblage de sécurité.

<!-- review:begin fr-lic-20261106-goserelin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les deux AMM françaises sont annulées et les données de sécurité officielles sont absentes, ce qui bloque le passage au criblage de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-goserelin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Obtenir et analyser la notice de l'ANSM (mises en garde, contre-indications).
- Compléter les données sur le mécanisme d'action (DrugBank).
- Définir précisément l'usage visé (suppression menstruelle induite plutôt que traitement de l'aménorrhée) et chercher des essais directs sur ce point.
- Clarifier le statut réglementaire en France.

<!-- review:begin fr-lic-20261106-goserelin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire en France (AMM annulées). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-goserelin-2 -->

**Remarque sur les autres prédictions :** l'atrophie rénale congénitale (hypoplasie rénale, unilatérale et bilatérale) a des scores TxGNN élevés (0.9906), mais sans essai ni publication, sans lien mécanistique plausible (niveau L5, Hold). Ces scores proviennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises par le modèle entre maladies voisines, et non des preuves biologiques.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es deux AMM françaises sont annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de ZOLADEX 10,8 mg, implant en seringue préremplie pour voie sous-cutanée est citée | Section sourcée ajoutée | [ZOLADEX 10,8 mg, implant en seringue préremplie pour voie sous-cutanée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66669173/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

