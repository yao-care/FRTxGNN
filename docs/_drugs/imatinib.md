---
layout: default
title: Imatinib
parent: Prédiction du modèle uniquement (L5)
nav_order: 391
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Imatinib : nouvelle indication prédite, Fibrosarcome cardiaque (heart fibrosarcoma) (niveau de preuve L5). Indication d'origine : Mastocytose systémique, tumeur stromale gastro-intestinale…"
monitor_inn: "IMATINIB"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
---

# Imatinib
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

## Imatinib : De la leucémie myéloïde chronique au fibrosarcome cardiaque
{: .text-alpha }

## Résumé en Une Phrase

Imatinib est un inhibiteur de tyrosine kinase, initialement utilisé pour traiter la leucémie myéloïde chronique BCR-ABL1 positive, les tumeurs stromales gastro-intestinales (GIST) et le dermatofibrosarcome protubérant.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **fibrosarcome cardiaque** (heart fibrosarcoma), mais aucun essai clinique ni aucune publication ne le soutiennent directement pour cette indication.
Les données compilées pour ce rapport ne contiennent que **1 publication** associée (une revue générale sur l'imatinib) et **0 essai clinique** pour cette prédiction.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Mastocytose systémique, tumeur stromale gastro-intestinale, leucémie myéloïde chronique BCR-ABL1 positive (autres indications : dermatofibrosarcome protubérant, syndrome hyperéosinophilique) |
| Nouvelle Indication Prédite | Fibrosarcome cardiaque (heart fibrosarcoma) |
| Score de Prédiction TxGNN | 0,9994 |
| Niveau de Preuve | L5 (prédiction du modèle, sans étude directe ; le classement automatique indique L4) |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

*Remarque : le texte des indications approuvées n'est pas renseigné dans les AMM françaises ; les scores de prédiction proviennent du modèle TxGNN (apprentissage profond) et peuvent refléter des similarités apprises par le modèle entre maladies apparentées, et non des preuves biologiques.*

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Imatinib (traduction non officielle) : « Le mésylate d'imatinib est un inhibiteur de protéine-tyrosine kinase qui inhibe la tyrosine kinase BCR-ABL, la tyrosine kinase anormale constitutive créée par l'anomalie du chromosome Philadelphie dans la LMC. L'imatinib inhibe la prolifération et induit l'apoptose dans les lignées cellulaires BCR-ABL positives ainsi que dans les cellules leucémiques fraîches de leucémie myéloïde chronique à chromosome Philadelphie positif. » Texte original en anglais : "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), version du 2026-07-13 ; consulté le 2026-11-19). D'après les connaissances publiées, l'imatinib inhibe les kinases ABL, KIT et PDGFR. Son efficacité est établie dans la leucémie myéloïde chronique, les GIST et le dermatofibrosarcome protubérant (DFSP).

Le DFSP est souvent lié à la fusion COL1A1-PDGFB, qui active en continu le récepteur PDGFR-bêta, cible de l'imatinib. Le score élevé de TxGNN reflète probablement la proximité, dans le réseau de connaissances, entre le fibrosarcome cardiaque et le DFSP.

Cette extrapolation reste toutefois fragile. Pour un fibrosarcome cardiaque primitif, aucune donnée spécifique ne montre que ce mécanisme s'applique. La prédiction doit donc être considérée comme une hypothèse de recherche et non comme une indication étayée.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement pour le fibrosarcome cardiaque.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Revue | Prescrire international | Revue des nouvelles indications de l'imatinib (leucémie lymphoblastique aiguë Ph+, etc.), concluant que les preuves ne sont pas robustes ; aucun lien direct avec le fibrosarcome cardiaque |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63485353 | GLIVEC 400 mg, comprimé pelliculé | Comprimé pelliculé | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 64936439 | GLIVEC 100 mg, comprimé pelliculé | Comprimé pelliculé | NOVARTIS EUROPHARM (IRLANDE) | Active |
| 60663441 | IMATINIB SANDOZ 400 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 60709020 | IMATINIB ARROW LAB 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 61136381 | IMATINIB ARROW LAB 400 mg, comprimé pelliculé | Comprimé pelliculé | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 61447770 | IMATINIB CRISTERS 400 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 61483122 | IMATINIB ZENTIVA 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZENTIVA FRANCE | Active |
| 62304120 | IMATINIB EG 400 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 62343034 | IMATINIB TEVA 100 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (PAYS-BAS) | Active |
| 63428039 | IMATINIB SANDOZ 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 64299857 | IMATINIB BGR 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | BIOGARAN | Active |
| 64360089 | IMATINIB ZYDUS 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZYDUS FRANCE | Active |
| 64522114 | IMATINIB ZENTIVA 400 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZENTIVA FRANCE | Active |
| 64706096 | IMATINIB TEVA 400 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (PAYS-BAS) | Active |
| 64911770 | IMATINIB EG 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 65074589 | IMATINIB CRISTERS 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | CRISTERS | Active |
| 65235067 | IMATINIB EG LABO 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 65896314 | IMATINIB ACCORD 100 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE (ESPAGNE) | Active |
| 66544554 | IMATINIB BGR 400 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | BIOGARAN | Active |
| 65632670 | IMATINIB SANDOZ 100 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | BB FARMA (ITALIE) | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-imatinib-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de IMATINIB SANDOZ 400 mg, comprimé pelliculé sécable (code CIS 60663441), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> IMATINIB SANDOZ est indiqué dans le traitement :
> · des patients adultes et enfants atteints de leucémie myéloïde chronique (LMC) chromosome Philadelphie (bcr-abl) positive (Ph+) nouvellement diagnostiquée lorsque la greffe de moelle osseuse ne peut être envisagée comme un traitement de première intention,
> · des patients adultes et enfants atteints de LMC Ph+ en phase chronique après échec du traitement par l’interféron alpha, ou en phase accélérée ou en crise blastique,
> · des patients adultes et enfants atteints de leucémie aiguë lymphoïde chromosome Philadelphie positive (LAL Ph+) nouvellement diagnostiquée en association avec la chimiothérapie,
> · des patients adultes atteints de LAL Ph+ réfractaire ou en rechute en monothérapie,
> · des patients adultes atteints de syndromes myélodysplasiques/myéloprolifératifs (SMD/SMP)associés à des réarrangements du gène du PDGFR (platelet-derived growth factor receptor),

Source : [IMATINIB SANDOZ 400 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60663441/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60663441 ; date d'AMM : 2016-09-02 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-imatinib-1 -->

## Cytotoxicité

| Élément | Contenu |
|------|------|
| Classification de Cytotoxicité | Thérapie ciblée (inhibiteur de tyrosine kinase) |
| Risque de Myélosuppression | Moyen : neutropénie, thrombopénie et anémie figurent parmi les contre-indications relevées dans le graphe de connaissances |
| Classification d'Émétogénicité | Veuillez consulter la notice |
| Éléments de Surveillance | NFS, fonction hépatique et rénale, surveillance cardiaque et rétention hydrique |
| Protection de Manipulation | Veuillez consulter les mises en garde et précautions de la notice |

---

## Considérations de Sécurité

- **Affections signalées comme contre-indications dans le graphe de connaissances** (et non dans la notice) : insuffisance cardiaque et congestive, maladie des valves cardiaques, maladie coronarienne, épanchement péricardique, œdème pulmonaire, œdème cérébral, insuffisance hépatique, maladie rénale, thrombopénie, neutropénie, agranulocytose, anémie, hypertension, diabète et acidocétose diabétique, ulcère gastroduodénal actif, hypophosphatémie, hyperbilirubinémie (dont syndrome de Gilbert). Ces éléments sont particulièrement pertinents pour une tumeur cardiaque.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Majeures : éliglustat, naloxégol
  - Modérées : hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, budésonide, clarithromycine, cimétidine, pioglitazone, glimépiride, saxagliptine, morphine, aprépitant, lansoprazole, dexlansoprazole, naltrexone, naldémédine, metréleptine
- Un cas de syndrome DRESS induit par l'imatinib a été rapporté chez un patient atteint de DFSP (à titre d'information de sécurité).

La notice officielle (mises en garde et contre-indications) n'a pas pu être exploitée ; veuillez la consulter.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle : aucun essai, aucune donnée clinique pour le fibrosarcome cardiaque, et l'extrapolation depuis le DFSP reste indirecte.
- Les données de sécurité de la notice manquent.

<!-- review:begin fr-lic-20261106-imatinib-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées, et les données de sécurité de la notice manquent. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-imatinib-1 -->

**Autres prédictions à noter (pour orientation) :**
- **Liposarcome** : preuve la plus avancée (3 essais de phase 1/2 et 2 sur sarcomes, niveau L2), mais non spécifiques à cette histologie ; question de recherche.
- **Fibrosarcome conventionnel et néoplasme fibroblastique** : littérature centrée sur le DFSP, déjà indication approuvée ; ce n'est pas une nouvelle opportunité de repositionnement.
- **Fibrosarcome rénal et hépatique, sarcome fibromyxoïde de bas grade, fièvre méditerranéenne familiale, liposarcome myxoïde ovarien, tumeur rhabdoïde familiale** : preuves absentes ou sans rapport ; à maintenir en attente.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action (DrugBank) et analyse du lien avec le fibrosarcome cardiaque (statut PDGFB/PDGFR/KIT des tumeurs)
- Notice officielle de l'ANSM (mises en garde, contre-indications)
- Séries de cas ou données précliniques sur l'imatinib dans les sarcomes cardiaques
- Évaluation spécifique du risque cardiaque (insuffisance cardiaque, épanchement péricardique) avant toute étude

<!-- review:begin fr-lic-20261106-imatinib-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Notice officielle de l'ANSM (mises en garde, contre-indications), et clarification du statut des AMM annulées » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-imatinib-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es AMM françaises sont toutes annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et clarification du statut des AMM annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de IMATINIB SANDOZ 400 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [IMATINIB SANDOZ 400 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60663441/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

