---
layout: default
title: Ritonavir
parent: Preuves modérées (L3-L4)
nav_order: 674
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "RITONAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Ritonavir : nouvelle indication prédite, Infection par le virus de l'immunodéficience simienne (simian immunodeficiency virus infection) (niveau de preuve L4). Indication d'origine : Non renseignée d…"
---

# Ritonavir
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **3** 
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

## Ritonavir: Infection par le virus de l'immunodéficience simienne (simian immunodeficiency virus infection)
{: .text-alpha }

## Résumé en Une Phrase

Ritonavir est un inhibiteur de protéase, initialement utilisé pour le traitement de l'infection par le VIH/SIDA et de l'hépatite C.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**infection par le virus de l'immunodéficience simienne (VIS)**,
mais **aucun essai clinique** n'est enregistré et seules **10 publications** (essentiellement précliniques ou in vitro) sont associées à cette direction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Infection par le virus de l'immunodéficience simienne (simian immunodeficiency virus infection) |
| Score de Prédiction TxGNN | 0.9992 |
| Niveau de Preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : 10 sur 10) |
| Nombre d'AMM | 10 (valides : 10) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ritonavir (traduction non officielle) : « Le ritonavir est un médicament antirétroviral. […] Le ritonavir est un inhibiteur peptidomimétique de la protéase du VIH-1. L'inhibition de la protéase du VIH rend l'enzyme incapable de traiter le précurseur polyprotéique Gag-Pol, ce qui conduit à la production de particules de VIH immatures non infectieuses. » Texte original en anglais : "Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles." ([DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3), version du 2026-07-23 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques établies, le ritonavir inhibe la protéase aspartyle virale, ce qui bloque le clivage de la polyprotéine Gag-Pol et la production de virions matures. Il inhibe aussi le CYP3A4, d'où son usage comme « booster » pharmacocinétique d'autres inhibiteurs de protéase.

Le VIS est un lentivirus étroitement apparenté au VIH, et sa protéase est une cible plausible du ritonavir. Une étude in vitro (PMID 12709355) montre que le VIS (souche mac239) est inhibé par le ritonavir avec une concentration efficace à 50 % d'environ 13 nM, contre environ 25 nM pour le VIH-1.

Il faut toutefois relativiser : le VIS est un modèle de recherche du VIH chez le primate et non une indication clinique humaine. Il n'existe donc pas de voie de développement clinique chez l'humain. Le score élevé du modèle reflète probablement l'activité anti-VIH connue du ritonavir et sa proximité avec les indications d'origine, et non un signal de repositionnement indépendant.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [12709355](https://pubmed.ncbi.nlm.nih.gov/12709355/) | 2003 | In vitro | Antimicrob Agents Chemother | Le VIS mac239 est inhibé par l'indinavir, le saquinavir et le ritonavir (CE50 du ritonavir : 13 nM contre 25 nM pour le VIH-1) |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro | Antivir Ther | Évaluation de l'activité de 16 antiviraux contre le VIH-2, le VIS et le SHIV |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Préclinique (macaque) | J Virol | Décroissance virale rapide chez des macaques infectés par le VIS sous quadrithérapie antirétrovirale |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Préclinique (macaque) | PLoS Pathog | Un traitement antirétroviral très intensifié induit une suppression virale durable et limite le réservoir viral dans un modèle de SIDA simien |
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Préclinique (macaque) | PLoS One | Effets d'une cART suppressive associée au SAHA chez des macaques rhésus infectés par le VIS |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Préclinique (macaque) | J Virol Methods | Effet d'un traitement oral par AZT, 3TC et lopinavir/ritonavir sur les lymphocytes CD8 chez des macaques infectés par le SHIV 89.6P |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Non classé | Microbes Infect | Construction d'un SHIV portant la protéase du VIH-1, outil pour tester in vivo les inhibiteurs de protéase |
| [34903055](https://pubmed.ncbi.nlm.nih.gov/34903055/) | 2021 | Revue | mBio | Les lentivirus persistent dans le cerveau malgré un traitement antirétroviral efficace |

Les données sont indirectes et proviennent de modèles animaux ou d'études in vitro ; aucune étude humaine n'est disponible.

## Informations de Marché en France

Le texte des indications approuvées n'est pas disponible.

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65102533 | NORVIR 100 mg, poudre pour suspension buvable | Poudre pour suspension buvable | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 62148415 | RITONAVIR ARROW 100 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 67851855 | NORVIR 100 mg, comprimé pelliculé | Comprimé pelliculé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 61578339 | RITONAVIR VIATRIS 100 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS (IRLANDE) | Active |
| 69831794 | LOPINAVIR/RITONAVIR VIATRIS 100 mg/25 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS (IRLANDE) | Active |
| 65579730 | PAXLOVID 150 mg + 100 mg, comprimé pelliculé | Comprimé pelliculé et comprimé pelliculé | PFIZER EUROPE MA EEIG (BELGIQUE) | Active |
| 61708715 | LOPINAVIR/RITONAVIR VIATRIS 200 mg/50 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS (IRLANDE) | Active |
| 69474926 | KALETRA (80 mg + 20 mg)/ml, solution buvable | Solution buvable | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 67969992 | KALETRA 200 mg/50 mg, comprimé pelliculé | Comprimé pelliculé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |
| 64629002 | KALETRA 100 mg/25 mg, comprimé pelliculé | Comprimé pelliculé | ABBVIE DEUTSCHLAND (ALLEMAGNE) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-ritonavir-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de RITONAVIR VIATRIS 100 mg, comprimé pelliculé (code CIS 61578339), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Le ritonavir est indiqué comme potentialisateur pharmacocinétique d’inhibiteurs de protéase co-administrés dans le cadre du traitement par association d’antirétroviraux de patients infectés par le virus de l’immunodéficience humaine 1 (VIH-1) (adultes et enfants de 2 ans et plus) (voir rubriques 4.2, 4.4, 5.1, 5.2).

Source : [RITONAVIR VIATRIS 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ritonavir-viatris-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 61578339 ; date d'AMM : 2017-11-10 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ritonavir-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : syndrome du QT long (y compris familial), torsades de pointes, arrêt cardiaque soudain, maladies de la conduction cardiaque, bloc atrioventriculaire, cardiomyopathies, ischémie myocardique, maladie coronarienne, pancréatite, maladie hépatique et cirrhose, maladie de la vésicule biliaire, hyperglycémie, diabète et acidocétose diabétique, hépatite B chronique, hypertriglycéridémie et hyperlipidémies, hyperbilirubinémie (dont syndrome de Gilbert), goutte et hyperuricémie, carence en potassium, hémophilie.
- **Interactions médicamenteuses** : 100 interactions recensées, dont plusieurs de niveau **majeur** parmi les exemples disponibles : lopéramide, triamcinolone et budésonide. De nombreuses interactions de niveau modéré sont aussi rapportées (par exemple metformine, acarbose, alogliptine, dexaméthasone, hydrocortisone, clarithromycine, métronidazole, bupropion, aprépitant).

Les mises en garde et contre-indications issues des notices ANSM ne sont pas disponibles ; veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- L'indication prédite est un modèle animal de recherche et non une maladie humaine ; les preuves sont indirectes (in vitro et macaques) et il n'existe aucun essai clinique. Le score élevé du modèle ne constitue pas un signal de repositionnement indépendant.

**Pour avancer, les éléments suivants sont nécessaires :**
- Données détaillées sur le mécanisme d'action (DrugBank)
- Notices ANSM (mises en garde et contre-indications) pour l'évaluation de sécurité
- Définition d'une finalité réaliste (par exemple usage comme modèle de recherche préclinique) plutôt qu'un développement clinique humain

<!-- review:begin fr-lic-20261106-ritonavir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Définition d'une finalité réaliste (par exemple usage comme modèle de recherche préclinique) plutôt qu'un développement clinique humain / Vérification du statut réglementaire actuel du ritonavir en France, compte tenu de l'annulation de toutes les AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ritonavir-1 -->

Les deux autres prédictions de rang inférieur (SIDA félin et un trouble neurodéveloppemental rare avec ataxie) reposent uniquement sur le modèle (niveau L5), sans essai ni publication, et ne présentent pas de lien mécanistique plausible avec la pharmacologie connue du ritonavir ; elles restent en **Hold**.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Vérification du statut réglementaire actuel du ritonavir en France, compte tenu de l'annulation de toutes les AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de RITONAVIR VIATRIS 100 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [RITONAVIR VIATRIS 100 mg, comprimé pelliculé — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/ritonavir-viatris-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

