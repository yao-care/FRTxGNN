---
layout: default
title: Tacrolimus
parent: Preuves élevées (L1-L2)
nav_order: 728
evidence_level: L2
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "tacrolimus"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
description: "Tacrolimus : nouvelle indication prédite, Dermatite séborrhéique (seborrheic dermatitis) (niveau de preuve L2). En France, AMM dans la BDPM : au moins 20"
---

# Tacrolimus
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **2** 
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

## Tacrolimus: Dermatite séborrhéique (seborrheic dermatitis)
{: .text-alpha }

## Résumé en Une Phrase

Le tacrolimus est un inhibiteur de la calcineurine, initialement utilisé dans le traitement de l'eczéma atopique (dermatite atopique).
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **dermatite séborrhéique**,
avec **2 essais cliniques** (dont un essai de phase 3 terminé) et **20 publications** soutenant actuellement cette direction.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Dermatite séborrhéique (seborrheic dermatitis) |
| Score de Prédiction TxGNN | 0.9926 |
| Niveau de Preuve | L2 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Proceed with Guardrails |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Tacrolimus (traduction non officielle) : « Le tacrolimus se lie à une protéine intracellulaire, la FKBP-12. Un complexe composé de tacrolimus-FKBP-12, de calcium, de calmoduline et de calcineurine (une enzyme intracellulaire ubiquitaire chez les mammifères) se forme alors et l'activité phosphatase de la calcineurine est inhibée. » Texte original en anglais : "Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited." ([DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7), version du 2025-02-26 ; consulté le 2026-11-19). Sur la base des informations connues, le tacrolimus est un inhibiteur de la calcineurine : il bloque l'activation des lymphocytes T dépendante de NFAT et la libération de cytokines inflammatoires (par exemple l'IL-2). Son efficacité dans l'eczéma atopique est établie.

La dermatite séborrhéique est une maladie inflammatoire chronique de la peau, évoluant par rechutes, qui touche surtout le visage et le cuir chevelu. Elle partage avec l'eczéma atopique des voies inflammatoires communes. Par ailleurs, une activité du tacrolimus contre *Malassezia*, levure impliquée dans la dermatite séborrhéique, a été rapportée.

Le mécanisme est donc plausible et les données cliniques le soutiennent. Les données disponibles concernent la forme topique (pommade à 0,1 %), et non les formes orales.

---

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | Terminé | 120 | Pommade de tacrolimus (Protopic) en traitement d'entretien de la dermatite séborrhéique sévère du visage chez l'adulte ; le schéma de contrôle et les résultats ne figurent pas dans la fiche et sont à vérifier |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | Terminé | 104 | Traitement proactif par pommade de tacrolimus à 0,1 % (1 à 2 fois par semaine) pour maintenir la rémission de la dermatite séborrhéique faciale de l'adulte et réduire les poussées |

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | Étude clinique / ECR | Annals of Dermatology | Traitement d'entretien de la dermatite séborrhéique faciale par tacrolimus à 0,1 %, sur le modèle du traitement d'entretien intermittent à faible dose utilisé dans l'eczéma atopique |
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Revue systématique | Am J Clin Dermatol | Traitements topiques de la dermatite séborrhéique faciale (antifongiques, kératolytiques, corticoïdes) |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Revue | Am J Clin Dermatol | Les inhibiteurs topiques de la calcineurine constituent une alternative sûre aux corticoïdes, dont l'usage est limité par les effets indésirables à long terme |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | Essai clinique | Annals of Parasitology | Comparaison de la crème de sertaconazole à 2 % et de la crème de tacrolimus à 0,03 % chez 60 patients atteints de dermatite séborrhéique |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Revue | J Drugs Dermatol | État des lieux et perspectives thérapeutiques de la dermatite séborrhéique faciale |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Revue | J Cutan Med Surg | Utilisation hors AMM des inhibiteurs topiques de la calcineurine en dermatologie |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Revue | Expert Opin Investig Drugs | Nouveaux rôles du tacrolimus topique |
| [11770914](https://pubmed.ncbi.nlm.nih.gov/11770914/) | 2001 | Revue | Semin Cutan Med Surg | Expériences publiées avec le tacrolimus topique dans le psoriasis, la dermatite séborrhéique, le lichen plan, etc. |

---

## Informations de Marché en France

Les AMM recensées figurent dans le tableau ci-dessous ; le texte des indications approuvées n'est pas disponible dans les données compilées. Le statut à jour des AMM figure dans l'Aperçu rapide et dans le tableau ci-dessous.

<!-- review:begin fr-lic-20261124b-tacrolimus-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 5 premières AMM sont listées ci-dessous ; » Corrigé : le tableau des AMM de cette page est désormais généré à partir des données BDPM et liste toutes les AMM recensées ; la mention du nombre d'AMM affichées dans l'ancien tableau est retirée. Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124b-tacrolimus-1 -->

<!-- review:begin fr-lic-20261201s-tacrolimus-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « 20 AMM sont valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-tacrolimus-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61727612 | ADVAGRAF 5 mg, gélule à libération prolongée | Gélule à libération prolongée | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 63931834 | ADVAGRAF 0,5 mg, gélule à libération prolongée | Gélule à libération prolongée | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 61217812 | PROGRAF 1 mg, gélule | Gélule | ASTELLAS PHARMA | Active |
| 60876980 | CONFEROPORT 1 mg, gélule à libération prolongée | Gélule à libération prolongée | SANDOZ | Active |
| 66927104 | ADOPORT 2 mg, gélule | Gélule | SANDOZ | Active |
| 68330403 | PROGRAF 0,5 mg, gélule | Gélule | ASTELLAS PHARMA | Active |
| 61092077 | MODIGRAF 0,2 mg, granulés pour suspension buvable | Granulés pour suspension buvable | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 62698455 | CONFEROPORT 5 mg, gélule à libération prolongée | Gélule à libération prolongée | SANDOZ | Active |
| 66080171 | TAKROZEM 0,1 %, pommade | Pommade | PIERRE FABRE MEDICAMENT | Active |
| 67015899 | CONFEROPORT 3 mg, gélule à libération prolongée | Gélule à libération prolongée | SANDOZ | Active |
| 61604257 | ADVAGRAF 3 mg, gélule à libération prolongée | Gélule à libération prolongée | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 62680140 | CONFEROPORT 2 mg, gélule à libération prolongée | Gélule à libération prolongée | SANDOZ | Active |
| 63213392 | PROTOPIC 0,1 %, pommade | Pommade | LEO PHARMA A/S (DANEMARK) | Active |
| 68955248 | ADOPORT 0,5 mg, gélule | Gélule | SANDOZ | Active |
| 68176916 | ADOPORT 1 mg, gélule | Gélule | SANDOZ | Active |
| 69458135 | CONFEROPORT 0,5 mg, gélule à libération prolongée | Gélule à libération prolongée | SANDOZ | Active |
| 65037007 | ENVARSUS 0,75 mg, comprimé à libération prolongée | Comprimé à libération prolongée | CHIESI FARMACEUTICI | Active |
| 69208135 | MODIGRAF 1 mg, granulés pour suspension buvable | Granulés pour suspension buvable | ASTELLAS PHARMA EUROPE (PAYS-BAS) | Active |
| 66737795 | PROGRAF 5 mg/ml, solution à diluer pour perfusion | Solution à diluer pour perfusion | ASTELLAS PHARMA | Active |
| 64349915 | ENVARSUS 4 mg, comprimé à libération prolongée | Comprimé à libération prolongée | CHIESI FARMACEUTICI | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

Parmi les AMM recensées figurent également des formes topiques (pommade) : TAKROZEM 0,1 % et PROTOPIC 0,1 %.

<!-- review:begin fr-lic-20261201p-tacrolimus-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Parmi les 20 AMM figurent également » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-tacrolimus-1 -->

---

<!-- review:begin fr-lsmpc-20261225-tacrolimus-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CONFEROPORT 1 mg, gélule à libération prolongée (code CIS 60876980), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Prévention du rejet du greffon chez les adultes transplantés rénaux ou hépatiques.
> Traitement du rejet de l’allogreffe résistant à un traitement par d’autres médicaments immuno-suppresseurs chez les patients adultes.

Source : [CONFEROPORT 1 mg, gélule à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60876980/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60876980 ; date d'AMM : 2021-03-01 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-tacrolimus-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances (non issues de la notice)** : hypertension, syndrome du QT long et torsades de pointes, insuffisance hépatique, maladie rénale, épilepsie, hyperglycémie et diabète (dont acidocétose), infections (herpès, zona, mononucléose infectieuse, infection chronique par le virus d'Epstein-Barr), leuco-encéphalopathie multifocale progressive, syndrome de leuco-encéphalopathie postérieure, cancers et lymphomes (dont lymphome primitif du système nerveux central), délire, déficience intellectuelle, anémie aplasique héréditaire.
- **Interactions Médicamenteuses** : 868 interactions recensées. Parmi les principales, de niveau **majeur** : amphotéricine B (y compris complexe lipidique), lopéramide, mésalazine, oméprazole, balsalazide. De niveau modéré : acarbose, famotidine, rabéprazole, corticoïdes (hydrocortisone, triamcinolone, dexaméthasone, bétaméthasone, budésonide), metformine, pioglitazone, aprépitant, métronidazole, entre autres.
- **Risque de cancer** : une méta-analyse de 2023 ([PMID 36370744](https://pubmed.ncbi.nlm.nih.gov/36370744/)) a examiné le risque de cancer sous inhibiteurs topiques de la calcineurine dans l'eczéma atopique. Les effets locaux (irritation, infections cutanées) nécessitent également une surveillance.

Veuillez consulter la notice pour les mises en garde et contre-indications officielles.

---

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Un essai de phase 3 terminé (n = 120) et un essai de phase 4 terminé (n = 104) portent directement sur la pommade de tacrolimus dans la dermatite séborrhéique, avec une étude clinique publiée à l'appui. Le niveau de preuve est donc L2 selon la grille (un seul essai de phase 3 : le niveau L1 n'est pas atteint). Le mécanisme est plausible.
- Les données de sécurité officielles sont absentes.

<!-- review:begin fr-lic-20261106-tacrolimus-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Toutes les AMM françaises du tacrolimus sont annulées, et les données de sécurité officielles sont absentes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-tacrolimus-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser les notices de l'ANSM (mises en garde et contre-indications), bloquant pour le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Vérifier la conception et les résultats de NCT02004860 et NCT01591070
- Confirmer la compatibilité de voie d'administration : les preuves concernent la forme topique, alors que la fiche de référence ADVAGRAF est une forme orale à libération prolongée
- Clarifier le statut réglementaire actuel en France et prévoir un plan de surveillance de sécurité à long terme (malignité, infections)

<!-- review:begin fr-lic-20261115-tacrolimus-1 -->

> **Correction de vérification (2026-11-15)**: Texte initial : « Clarifier le statut réglementaire actuel en France (AMM annulées) » D’après la BDPM complète (CIS_bdpm et CIS_COMPO_bdpm, 2026-11-15), les spécialités contenant TACROLIMUS MONOHYDRATÉ, TACROLIMUS comptent 25 AMM, dont 25 actives ; aucune n’est abrogée ou archivée. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt).

<!-- review:end fr-lic-20261115-tacrolimus-1 -->

---

*Remarque : la parapsoriasis (rang 2, niveau L4, uniquement des cas rapportés) et la dermatite au sens large (rang 3, essentiellement l'indication d'origine) ne sont pas développées ici, la nouvelle indication retenue étant la dermatite séborrhéique.*

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Toutes les AMM françaises du tacrolimus sont annulées, et l » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-15 | « Clarifier le statut réglementaire actuel en France » → « Clarifier le statut réglementaire actuel en France » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt); [Base de données publique des médicaments (BDPM) – CIS_COMPO_bdpm](https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_COMPO_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-11-24 | Mention du nombre d'AMM affichées dans l'ancien tableau retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « 20 AMM valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « les 20 AMM » → « les AMM recensées » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CONFEROPORT 1 mg, gélule à libération prolongée est citée | Section sourcée ajoutée | [CONFEROPORT 1 mg, gélule à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60876980/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

