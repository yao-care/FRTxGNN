---
layout: default
title: Tipranavir
parent: Prédiction du modèle uniquement (L5)
nav_order: 766
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "TIPRANAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "fibroma of prostate", "Brenner tumor", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
description: "Tipranavir : nouvelle indication prédite, Syndrome d'immunodéficience acquise féline (feline acquired immunodeficiency syndrome) (niveau de preuve L5). Indication d'origine : Non renseignée dans les …"
---

# Tipranavir
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **8** 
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

## Tipranavir: Syndrome d'immunodéficience acquise féline (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Résumé en Une Phrase

Tipranavir est un inhibiteur non peptidique de la protéase du VIH-1, initialement utilisé pour traiter l'infection par le VIH et le SIDA.
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **syndrome d'immunodéficience acquise féline** (indication vétérinaire), mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette prédiction.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Syndrome d'immunodéficience acquise féline (feline acquired immunodeficiency syndrome) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Tipranavir est (traduction non officielle) : « Inhibiteur de la protéase du virus de l'immunodéficience humaine de type 1 ». Texte original en anglais : "Human immunodeficiency virus type 1 protease inhibitor" ([ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le tipranavir est un inhibiteur non peptidique de la protéase du VIH-1. Son efficacité dans l'infection par le VIH est établie, et il pourrait mécanistiquement s'appliquer à d'autres lentivirus.

Le virus de l'immunodéficience féline (FIV) est un lentivirus dont la protéase est structurellement apparentée à celle du VIH-1, d'où un lien plausible. Toutefois, la protéase du FIV diffère par sa spécificité de substrat et sa sensibilité aux inhibiteurs, et aucune donnée n'étaye ce lien.

Le score élevé reflète probablement la proximité dans le réseau avec les indications VIH, plutôt qu'une preuve indépendante. Il s'agit en outre d'une indication vétérinaire, ce qui limite sa pertinence pour le repositionnement chez l'humain.

Autres prédictions du modèle, toutes de niveau L5 et en statut Hold :
- **Infection par le virus de l'immunodéficience simienne** (0.9999) : protéase très homologue à celle du VIH-1, plausible, mais modèle animal et sans données.
- **Hyperlipidémie combinée familiale (terme obsolète)** (0.9993) : les inhibiteurs de protéase du VIH provoquent des dyslipidémies ; le tipranavir risquerait d'aggraver cette maladie. Prédiction probablement erronée et potentiellement nocive.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67219072 | APTIVUS 250 mg, capsule molle | Capsule molle | BOEHRINGER INGELHEIM INTERNATIONAL | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-tipranavir-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de APTIVUS 250 mg, capsule molle (code CIS 67219072), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Aptivus, co-administré avec le ritonavir à faible dose, est indiqué dans le traitement de l’infection par le VIH-1 en association avec d’autres agents antirétroviraux, chez les adultes et les adolescents âgés de 12 ans et plus, lourdement prétraités ayant une surface corporelle ≥ 1,3 m2 ou pesant ≥ 36 kg et ayant des virus multi résistants aux inhibiteurs de protéase. Aptivus doit être utilisé uniquement dans le cadre d’une association de traitements antirétroviraux chez des patients n’ayant pas d’autres alternatives thérapeutiques.

Source : [APTIVUS 250 mg, capsule molle — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/aptivus-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 67219072 ; date d'AMM : 2005-10-25 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tipranavir-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : insuffisance hépatique, maladie du foie, hépatite (dont infections chroniques par les virus des hépatites B et C), maladie de la vésicule biliaire, hyperglycémie, diabète, acidocétose diabétique, troubles de la coagulation, hémophilie, hypertriglycéridémie, hyperbilirubinémie (dont forme héréditaire et syndrome de Gilbert), traumatisme, tumeur cérébrale et hémorragie intracrânienne.
- **Interactions médicamenteuses** : 100 interactions recensées. Parmi les principales :
  - **Majeures** : acide acétylsalicylique, éluxadoline.
  - **Modérées** : antidiabétiques (acarbose, albiglutide, alogliptine, metformine, pioglitazone, canagliflozine, dapagliflozine, empagliflozine, linagliptine, dulaglutide, chlorpropamide), lopéramide, dexaméthasone, acide cholique, clarithromycine, oxyde de magnésium, éliglustat, métronidazole (topique).
- Les mises en garde et contre-indications issues de la notice de l'ANSM n'ont pas pu être consultées. Veuillez consulter la notice pour les informations de sécurité complètes. Les données de prédiction mentionnent par ailleurs des mises en garde encadrées pour hémorragie intracrânienne et hépatotoxicité.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication. L'indication est vétérinaire et le profil de sécurité est lourd (hépatotoxicité, hémorragie intracrânienne, nombreuses interactions). Les autres prédictions sont soit des reformulations de l'indication existante, soit des artefacts probables du modèle.

<!-- review:begin fr-lic-20261106-tipranavir-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'indication est vétérinaire, l'AMM française est annulée et le profil de sécurité est lourd (hépatotoxicité, hémorragie intracrânienne, nombreuses interactions). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tipranavir-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice de l'ANSM (mises en garde et contre-indications), point bloquant pour le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (MOA) via DrugBank
- Données précliniques sur l'inhibition de la protéase du FIV/SIV par le tipranavir
- Évaluer la pertinence d'une indication vétérinaire au regard d'un objectif de repositionnement chez l'humain

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « e, l'AMM française est annulé » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL222559 (tipranavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL222559) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de APTIVUS 250 mg, capsule molle est citée | Section sourcée ajoutée | [APTIVUS 250 mg, capsule molle — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/aptivus-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

