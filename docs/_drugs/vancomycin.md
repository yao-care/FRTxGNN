---
layout: default
title: Vancomycin
parent: Prédiction du modèle uniquement (L5)
nav_order: 804
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
description: "Vancomycin : nouvelle indication prédite, Sclérodermie diffuse (diffuse scleroderma) (niveau de preuve L5). En France, AMM dans la BDPM : 12 (valides : 12)"
---

# Vancomycin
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

## Vancomycin: Sclérodermie diffuse (diffuse scleroderma)
{: .text-alpha }

## Résumé en Une Phrase

La vancomycine est un antibiotique de la famille des glycopeptides, initialement utilisé pour traiter des infections à bactéries Gram positif (colite à *Clostridium difficile*, infections à staphylocoques, endocardites, etc.).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **sclérodermie diffuse**, avec un score élevé, mais **aucun essai clinique** et **une seule publication** (un rapport de cas sans lien direct avec la sclérodermie) n'étayent cette prédiction.
Cette prédiction relève très probablement de similarités apprises par le modèle TxGNN (apprentissage profond) entre maladies apparentées, et non d'une piste thérapeutique réelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Sclérodermie diffuse (diffuse scleroderma) |
| Score de Prédiction TxGNN | 0.9992 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 12 sur 12) |
| Nombre d'AMM | 12 (valides : 12) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Vancomycin (traduction non officielle) : « La vancomycine est un médicament antibactérien. […] L'action bactéricide de la vancomycine résulte principalement de l'inhibition de la biosynthèse de la paroi cellulaire. En outre, la vancomycine modifie la perméabilité de la membrane cellulaire bactérienne et la synthèse de l'ARN. » Texte original en anglais : "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), version du 2026-08-19 ; consulté le 2026-11-19). D'après les connaissances générales, la vancomycine est un antibiotique glycopeptidique qui inhibe la synthèse de la paroi cellulaire des bactéries Gram positif. Son efficacité est établie dans les infections à staphylocoques résistants, l'endocardite et la colite à *C. difficile* (par voie orale).

**La prédiction ne paraît pas plausible sur le plan mécanistique.** La sclérodermie diffuse est une maladie auto-immune et fibrosante, sans cause bactérienne connue qu'un antibiotique ciblant la paroi bactérienne pourrait traiter. Le score élevé (0,9992) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non un lien biologique réel.

La seule publication associée porte sur un cas d'érythrodermie avec sepsis et éosinophilie. Elle ne concerne pas la sclérodermie et n'apporte aucune preuve d'efficacité.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | Rapport de cas | The American Journal of Case Reports | Cas d'un homme de 56 ans présentant une éruption exfoliative diffuse avec sepsis et éosinophilie (érythrodermie) ; sans rapport avec la sclérodermie |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 64022454 | VANCOMYCINE SANDOZ 500 mg, poudre pour solution à diluer pour perfusion ou pour solution… | Poudre pour solution à diluer pour perfusion ou buvable | SANDOZ | Active |
| 60033510 | VANCOMYCINE VIATRIS 125 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | VIATRIS SANTE | Active |
| 60900335 | VANCOMYCINE SANDOZ 125 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SANDOZ | Active |
| 61113361 | VANCOMYCINE HIKMA 500 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 62747735 | VANCOMYCINE VIATRIS 250 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | VIATRIS SANTE | Active |
| 64048709 | VANCOMYCINE SANDOZ 250 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SANDOZ | Active |
| 65005479 | VANCOMYCINE MIP 1000 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | MIP PHARMA (ALLEMAGNE) | Active |
| 66193112 | VANCOMYCINE SANDOZ 1 g, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | SANDOZ | Active |
| 68624821 | VANCOMYCINE MIP 500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | MIP PHARMA (ALLEMAGNE) | Active |
| 68678566 | VANCOMYCINE HIKMA 1 g, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 69031610 | VANCOMYCINE VIATRIS 500 mg, poudre pour solution à diluer pour perfusion ou pour solution… | Poudre pour solution à diluer pour perfusion ou buvable | VIATRIS SANTE | Active |
| 69553715 | VANCOMYCINE VIATRIS 1000 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | VIATRIS SANTE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-vancomycin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VANCOMYCINE VIATRIS 125 mg, poudre pour solution à diluer pour perfusion (code CIS 60033510), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Administration intraveineuse
> La vancomycine est indiquée pour tous les groupes d'âges pour le traitement des infections suivantes (voir rubriques 4.2, 4.4 et 5.1) :
> · Infections compliquées de la peau et des tissus mous (ICPTM)
> · Infections des os et des articulations
> · Pneumonies communautaires (PC)
> · Pneumonies nosocomiales (PN), y compris pneumonies acquises sous ventilation mécanique (PAVM)
> · Endocardites infectieuses
> · Méningites bactériennes aiguës

Source : [VANCOMYCINE VIATRIS 125 mg, poudre pour solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60033510/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60033510 ; date d'AMM : 1996-07-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-vancomycin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (associations médicament-maladie, et non texte de la notice) : maladie rénale, pyourètre, neutropénie, agranulocytose, troubles de l'audition et maladies du système auditif.
- **Interactions médicamenteuses** : 454 interactions recensées. Parmi les exemples :
  - **Majeures** : immunoglobuline humaine G (intraveineuse), immunoglobuline humaine anti-neurotoxine botulique A/B, souche vivante de *Vibrio cholerae* CVD 103-HgR.
  - **Modérées** : kétorolac, ibuprofène, diclofénac, célécoxib, amphotéricine B, amikacine, capréomycine, carboplatine, bacitracine, métformine, mésalazine, cholestyramine, éthinylestradiol, estradiol, ibandronate, balsalazide.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique ni publication pertinente, et sans lien mécanistique plausible entre un antibiotique ciblant la paroi bactérienne et une maladie fibrosante auto-immune.
- Les données de sécurité officielles (mises en garde, contre-indications) sont manquantes, ce qui empêche toute évaluation de sécurité.

<!-- review:begin fr-lic-20261106-vancomycin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée, et les données de sécurité officielles (mises en garde, contre-indications) sont manquantes, ce qui empêche toute évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-vancomycin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice officielle auprès de l'ANSM (mises en garde, contre-indications) pour permettre l'évaluation de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Démontrer un lien biologique crédible avec la sclérodermie diffuse (études précliniques) avant toute étude clinique

**Remarque sur les autres indications prédites :** parmi les dix prédictions du modèle, la plupart n'ont aucun support (fièvres paratyphoïde et typhoïde, salmonellose : bactéries Gram négatif naturellement résistantes à la vancomycine ; analbuminémie congénitale, syndrome d'hyperviscosité polyclonale, hyperamylasémie, incompatibilité de groupe sanguin, maladie hématologique prémaligne). La seule piste biologiquement plausible est la **pneumonie à streptocoques** (niveau L4) : la vancomycine y est active sur les souches Gram positif et sert de recours pour les souches très résistantes à la pénicilline. Elle correspond toutefois à un usage déjà existant plutôt qu'à un véritable repositionnement, et les 20 publications associées sont des revues et des études d'épidémiologie de la résistance, sans données d'essai spécifiques à la vancomycine.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VANCOMYCINE VIATRIS 125 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [VANCOMYCINE VIATRIS 125 mg, poudre pour solution à diluer pour perfusion — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60033510/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

