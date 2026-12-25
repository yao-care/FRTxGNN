---
layout: default
title: Warfarin
parent: Prédiction du modèle uniquement (L5)
nav_order: 824
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
description: "Warfarin : nouvelle indication prédite, Déficit en cofacteur II de l'héparine (heparin cofactor 2 deficiency) (niveau de preuve L5). En France, AMM dans la BDPM : 4 (valides : 3)"
---

# Warfarin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Warfarin: Déficit en cofacteur II de l'héparine (heparin cofactor 2 deficiency)
{: .text-alpha }

## Résumé en Une Phrase

La warfarine est un anticoagulant antivitamine K, initialement utilisé pour traiter et prévenir la maladie thrombo-embolique (embolie pulmonaire, maladie thrombotique, embolie intracrânienne).
Le modèle TxGNN prédit qu'elle pourrait être utile pour le **déficit en cofacteur II de l'héparine**, mais cette prédiction ne repose que sur **3 publications (rapports de cas)** et **aucun essai clinique**.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Déficit en cofacteur II de l'héparine (heparin cofactor 2 deficiency) |
| Score de Prédiction TxGNN | 0.9987 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 3 sur 4) |
| Nombre d'AMM | 4 (valides : 3) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Warfarin (traduction non officielle) : « La warfarine agit en inhibant la synthèse des facteurs de coagulation vitamine K-dépendants, qui comprennent les facteurs II, VII, IX et X, ainsi que les protéines anticoagulantes C et S. La vitamine K est un cofacteur essentiel à la synthèse post-ribosomique des facteurs de coagulation vitamine K-dépendants. La vitamine K favorise la biosynthèse des résidus d'acide γ-carboxyglutamique des protéines, qui sont essentiels à l'activité biologique. » Texte original en anglais : "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), version du 2026-10-28 ; consulté le 2026-11-19). Sur la base des connaissances générales, la warfarine est un antagoniste de la vitamine K : elle réduit la synthèse des facteurs de coagulation vitamine K-dépendants (II, VII, IX, X). Son efficacité dans la maladie thrombo-embolique veineuse est établie.

Le déficit en cofacteur II de l'héparine est une thrombophilie héréditaire qui altère l'inhibition de la thrombine. Comme l'indication originale (thrombose, embolie), il s'agit d'un état à risque thrombotique : une anticoagulation prolongée est donc mécanistiquement plausible comme prévention des récidives.

Il faut toutefois rester prudent : les preuves se limitent à trois rapports de cas ou de famille (1990-2001), sans données comparatives. Il s'agit davantage d'un usage déjà existant en pratique pour la thrombose que d'un véritable repositionnement.

Autres prédictions du modèle, à titre indicatif :
- **Excès de facteur V avec thrombose spontanée** (0.9984) et **déficit en antithrombine de type 2** (0.9984) : plausibles mécanistiquement, mais soutenus par très peu de données (aucune publication, ou un seul rapport de cas).
- **Thrombophilie** (0.9975) : seule prédiction avec un essai de phase 3, mais il évalue une stratégie de durée guidée par les D-dimères, pas la warfarine spécifiquement.
- **Polyarthrite rhumatoïde, maladie fibrokystique du sein, dysplasie mammaire bénigne** : aucun lien mécanistique plausible. Les essais liés à la polyarthrite sont des études d'interaction où la warfarine sert de substrat sonde ; ces scores élevés viennent du modèle TxGNN (deep learning) et peuvent refléter des similarités apprises par le modèle entre maladies proches, non une preuve biologique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement pour le déficit en cofacteur II de l'héparine.

À titre de contexte, pour la prédiction « thrombophilie » (rang 4) :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Phase 3 | Inconnu | 300 | Stratégie guidée par les D-dimères pour adapter la durée de l'anticoagulation orale après une thrombose veineuse profonde non provoquée ; non spécifique à la thrombophilie |

## Preuves de la Littérature

Pour le déficit en cofacteur II de l'héparine :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Rapport de cas | Kyobu Geka | Thrombose du ventricule droit chez une adolescente de 14 ans avec déficit familial en cofacteur II de l'héparine, initialement prise pour un myxome |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Rapport de cas | Nihon Kyobu Shikkan Gakkai Zasshi | Déficit congénital en antithrombine avec infarctus pulmonaire ; warfarine pendant 7 ans, puis relais par l'héparine |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Rapport de cas (famille) | Journal of UOEH | Famille avec thromboses multiples ; warfarine instaurée chez un enfant qui a présenté une récidive à 7 ans |

Pour le contexte de la thrombophilie, une revue récente à citer : [39233011](https://pubmed.ncbi.nlm.nih.gov/39233011/) (2024, J Thromb Haemost) sur l'usage des anticoagulants oraux directs dans la prévention secondaire des thromboses en cas de thrombophilie sévère, qui souligne que ces derniers sont devenus le traitement de première intention, avec peu de données dans ce sous-groupe.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63245753 | COUMADINE 5 mg, comprimé sécable | Comprimé sécable | TEOFARMA | Active |
| 64631925 | COUMADINE 2 mg, comprimé sécable | Comprimé sécable | TEOFARMA | Active |
| 68364117 | COUMADINE 5 mg, comprimé sécable | Comprimé sécable | DIFARMED (ESPAGNE) | Active |
| 65647836 | COUMADINE 5 mg, comprimé sécable | Comprimé sécable | BB FARMA (ITALIE) | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-warfarin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de COUMADINE 5 mg, comprimé sécable (code CIS 63245753), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Cardiopathies emboligènes: prévention des complications thrombo-emboliques en rapport avec certains troubles du rythme auriculaire (fibrillations auriculaires, flutter, tachycardie atriale), certaines valvulopathies mitrales, les prothèses valvulaires.
> · Prévention des complications thrombo-emboliques des infarctus du myocarde compliqués: thrombus mural, dysfonction ventriculaire gauche sévère, dyskinésie emboligène..., en relais de l'héparine.

Source : [COUMADINE 5 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63245753/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 63245753 ; date d'AMM : 2001-05-02 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-warfarin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : hypertension, insuffisance ou maladie hépatique, maladie de la vésicule biliaire, insuffisance cardiaque congestive, hypothyroïdie/myxœdème, syndrome néphrotique, troubles psychotiques et mentaux, maladies du tissu conjonctif, maladies osseuses et cartilagineuses, abus de substances, troubles de la coagulation, hyperlipidémie, anémie, insuffisance rénale, cholestase, diarrhée chronique.
- **Interactions médicamenteuses** : 865 interactions recensées. Parmi les principales :
  - **Majeures** : acide acétylsalicylique, métronidazole.
  - **Modérées** : ranitidine, rabéprazole, doxycycline, hydrocortisone, dexaméthasone, bétaméthasone, budésonide, triamcinolone, metformine, amoxicilline, bupropion, aprépitant, mésalazine, balsalazide, acide chénodésoxycholique.
  - **Mineures** : acarbose, albiglutide, acide ascorbique.
- Les mises en garde et contre-indications de la notice ANSM n'ont pas pu être obtenues ; veuillez consulter la notice pour ces informations. Le risque hémorragique, inhérent à tout anticoagulant, impose une surveillance de l'INR.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les preuves pour le déficit en cofacteur II de l'héparine se limitent à trois rapports de cas anciens (niveau L4), sans essai clinique. Les données de sécurité de la notice font défaut.

<!-- review:begin fr-lic-20261106-warfarin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Toutes les AMM françaises de la warfarine (Coumadine) sont annulées, et les données de sécurité de la notice font défaut. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-warfarin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde, contre-indications), préalable bloquant au criblage de sécurité.
- Obtenir les données sur le mécanisme d'action via DrugBank.
- Rechercher des études observationnelles ou des registres comparant la warfarine aux alternatives (héparines de bas poids moléculaire, anticoagulants oraux directs) dans les thrombophilies héréditaires.
- Pour la thrombophilie, confirmer la pertinence de l'essai NCT00895505 pour une population spécifique et clarifier son statut.
- Clarifier le statut réglementaire actuel de la warfarine en France (autres spécialités éventuellement commercialisées).

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Toutes les AMM françaises de la warfarine (Coumadine) sont annulées, et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de COUMADINE 5 mg, comprimé sécable est citée | Section sourcée ajoutée | [COUMADINE 5 mg, comprimé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/63245753/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

