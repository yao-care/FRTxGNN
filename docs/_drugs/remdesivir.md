---
layout: default
title: Remdesivir
parent: Prédiction du modèle uniquement (L5)
nav_order: 659
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "remdesivir"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
description: "Remdesivir : nouvelle indication prédite, Multiple endocrine neoplasia (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Remdesivir
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **6** 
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

## Remdesivir: Multiple endocrine neoplasia
{: .text-alpha }

## Résumé en Une Phrase

Remdesivir est un antiviral analogue nucléotidique à large spectre, qui figure dans la BDPM sous le nom VEKLURY ; son indication originale n'est pas renseignée dans les données d'AMM compilées pour ce rapport.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**infection par le VIH** (deuxième prédiction du classement), avec **1 essai clinique** et **20 publications** associés, mais aucune de ces sources ne démontre une efficacité anti-VIH.
Le niveau de preuve reste faible : les essais et publications concernent surtout la COVID-19.

<!-- review:begin fr-lic-20261201s-remdesivir-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « commercialisé sous le nom VEKLURY, dont l'indication originale n'est pas renseignée » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-remdesivir-1 -->

> Remarque : la prédiction classée en première position (néoplasie endocrinienne multiple, score de 0,9950) ne dispose d'aucun essai ni d'aucune publication, et aucun lien mécanistique n'a été identifié. Ce rapport se concentre donc sur la prédiction de rang 2, la seule disposant d'éléments de preuve, même indirects.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Multiple endocrine neoplasia |
| Score de Prédiction TxGNN | 0.9950 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Remdesivir (traduction non officielle) : « Le remdésivir est un médicament antiviral actif contre le coronavirus 2 du syndrome respiratoire aigu sévère (SARS-CoV-2). […] Le remdésivir est un inhibiteur de l'ARN polymérase ARN-dépendante (RdRp) du SARS-CoV-2, qui est essentielle à la réplication virale. Le remdésivir est une prodrogue nucléotidique de l'adénosine qui se distribue dans les cellules, où il est métabolisé en un intermédiaire nucléoside monophosphate par la carboxylestérase 1 et/ou la cathepsine A, selon le type cellulaire. » Texte original en anglais : "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), version du 2026-07-29 ; consulté le 2026-11-19). Sur la base des informations connues, le remdesivir est un promédicament analogue nucléotidique qui inhibe l'ARN polymérase ARN-dépendante virale. Il a été développé initialement contre des virus à ARN (Ebola, puis SARS-CoV-2).

Sur le plan théorique, un raisonnement par analogie existe : le VIH est un rétrovirus qui dépend de la transcriptase inverse, et les analogues nucléosidiques/nucléotidiques constituent la base de nombreux antirétroviraux. Une revue mécanistique figurant dans la littérature compare d'ailleurs la polymérase du SARS-CoV-2 à la transcriptase inverse du VIH.

Cependant, aucune donnée récupérée ne montre d'activité anti-VIH du remdesivir. L'étiquette « VIH » semble résulter de co-mentions dans des études antivirales sur la COVID-19 (par exemple avec lopinavir-ritonavir). La plausibilité est donc **purement théorique**.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT04385719](https://clinicaltrials.gov/study/NCT04385719) | Phase 2 | Terminé | 24 | Étude ouverte randomisée de pharmacocinétique chez des volontaires sains ougandais : effet des associations ténofovir/lamivudine ou atazanavir/ritonavir sur la pharmacocinétique du remdesivir. Aucun résultat d'efficacité anti-VIH. |

Cet essai porte sur des interactions pharmacocinétiques chez des volontaires sains et n'apporte pas de preuve d'efficacité dans le VIH.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [33264556](https://pubmed.ncbi.nlm.nih.gov/33264556/) | 2021 | ECR | N Engl J Med | Essai Solidarity de l'OMS : antiviraux repositionnés dans la COVID-19 hospitalisée (dont remdesivir) |
| [35817072](https://pubmed.ncbi.nlm.nih.gov/35817072/) | 2022 | ECR | Lancet Respir Med | Tixagévimab-cilgavimab chez des patients hospitalisés pour COVID-19, en association au remdesivir |
| [42017206](https://pubmed.ncbi.nlm.nih.gov/42017206/) | 2026 | ECR | Clin Infect Dis | Ensitrelvir chez des adultes hospitalisés pour COVID-19 (phase 3) |
| [38675889](https://pubmed.ncbi.nlm.nih.gov/38675889/) | 2024 | ECR (analyse de résistance) | Viruses | Absence de résistance au remdesivir dans les essais de phase 3 SIMPLE (COVID-19) |
| [36097825](https://pubmed.ncbi.nlm.nih.gov/36097825/) | 2023 | Cohorte | Clin Infect Dis | ARN subgénomique pour suivre la réponse au remdesivir dans la COVID-19 |
| [34696838](https://pubmed.ncbi.nlm.nih.gov/34696838/) | 2021 | Mécanistique | The Enzymes | Mécanismes d'inhibition de la réplication de l'ARN viral par les analogues nucléotidiques, comparaison avec la transcriptase inverse du VIH |
| [35229634](https://pubmed.ncbi.nlm.nih.gov/35229634/) | 2022 | Préclinique | mBio | Synergie cobicistat–remdesivir contre le SARS-CoV-2 in vitro et chez le hamster |
| [33002954](https://pubmed.ncbi.nlm.nih.gov/33002954/) | 2020 | Revue | Curr Opin HIV AIDS | Traitements repositionnés contre la COVID-19 |
| [32587649](https://pubmed.ncbi.nlm.nih.gov/32587649/) | 2020 | Revue | J Clin Med Res | Prise en charge médicale de la COVID-19 (autorisation d'urgence du remdesivir) |
| [36347057](https://pubmed.ncbi.nlm.nih.gov/36347057/) | 2022 | Compte rendu de congrès | Top Antivir Med | CROI 2022 : avancées en thérapie antivirale (VIH, COVID-19, hépatites virales) |

Toutes ces publications concernent la COVID-19 ou des aspects généraux de l'antivirothérapie ; aucune ne démontre une efficacité du remdesivir chez des personnes vivant avec le VIH.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69284439 | VEKLURY 100 mg, poudre pour solution à diluer pour perfusion | Poudre pour solution à diluer pour perfusion | GILEAD SCIENCES IRELAND UC (IRLANDE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-remdesivir-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de VEKLURY 100 mg, poudre pour solution à diluer pour perfusion (code CIS 69284439), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Veklury est indiqué pour le traitement de la maladie COVID-19 chez les adultes et les patients pédiatriques (âgés d’au moins 4 semaines et pesant au moins 3 kg) :
> • présentant une pneumonie nécessitant une oxygénothérapie (oxygénothérapie à bas ou haut débit ou autre ventilation non invasive au début du traitement).
> • qui ne nécessitent pas une oxygénothérapie et qui sont à risque accru d’évolution vers une forme sévère de la COVID-19 (voir rubrique 5.1)

Source : [VEKLURY 100 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/veklury-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 69284439 ; date d'AMM : 2020-07-03 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-remdesivir-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 182 interactions sont recensées, dont celles de niveau modéré listées ci-dessous (extrait) :
  - Antibiotiques : doxycycline, minocycline, tétracycline, clarithromycine, lévofloxacine, vancomycine, kanamycine, néomycine
  - Antifongiques : amphotéricine B (y compris complexe lipidique)
  - Antidiabétiques : acarbose, pioglitazone
  - Autres : bupropion, naltrexone, mésalazine, balsalazide, olsalazine, acide chénodésoxycholique, oxandrolone, oxymétholone

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations de sécurité.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Le seul essai disponible est une étude pharmacocinétique chez des volontaires sains et la littérature porte sur la COVID-19 : il n'existe aucune preuve directe d'efficacité dans le VIH (niveau L4, au mieux des éléments mécanistiques indirects).

<!-- review:begin fr-lic-20261106-remdesivir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le seul essai disponible est une étude pharmacocinétique chez des volontaires sains et la littérature porte sur la COVID-19 : il n'existe aucune preuve directe d'efficacité dans le VIH (niveau L4, au mieux des éléments mécanistiques indirects). L'AMM française est de plus annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-remdesivir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde, contre-indications) afin de lever le blocage du criblage de sécurité
- Compléter les données de mécanisme d'action (DrugBank) et l'indication originale
- Obtenir des données précliniques *in vitro* ou *in vivo* d'activité anti-VIH du remdesivir
- Évaluer la pertinence d'un tel usage face aux antirétroviraux existants, ainsi que la compatibilité de la voie d'administration (perfusion uniquement)
- Pour les autres prédictions (néoplasie endocrinienne multiple, hypercholestérolémie familiale homozygote, etc.), aucun lien mécanistique plausible n'a été identifié : elles ne justifient pas d'investigation à ce stade

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « L'AMM française est de plus annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-12 | Tableau : l’AMM 69284439 (VEKLURY 100 mg) est active, non annulée | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé) | [Base de données publique des médicaments (BDPM)](https://base-donnees-publique.medicaments.gouv.fr/) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-01 | « commercialisé sous le nom VEKLURY » → figure dans la BDPM | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de VEKLURY 100 mg, poudre pour solution à diluer pour perfusion est citée | Section sourcée ajoutée | [VEKLURY 100 mg, poudre pour solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/veklury-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

