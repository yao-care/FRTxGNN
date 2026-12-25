---
layout: default
title: Mogamulizumab
parent: Prédiction du modèle uniquement (L5)
nav_order: 511
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "MOGAMULIZUMAB"
predicted_indications: ["prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant", "renal pelvis papillary urothelial carcinoma", "human herpesvirus 8-related tumor", "ectomesenchymoma", "malignant cutaneous granular cell skin tumor"]
description: "Mogamulizumab : nouvelle indication prédite, Carcinome urothélial de l'urètre prostatique (prostatic urethra urothelial carcinoma) (niveau de preuve L5). Indication d'origine : Non renseignée dans le…"
---

# Mogamulizumab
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

## Mogamulizumab: Carcinome urothélial de l'urètre prostatique (prostatic urethra urothelial carcinoma)
{: .text-alpha }

## Résumé en Une Phrase

Le mogamulizumab est un anticorps monoclonal anti-CCR4, initialement utilisé pour le traitement des lymphomes T cutanés (mycosis fongoïde et variantes, lymphomes T périphériques).
Le modèle TxGNN prédit qu'il pourrait être efficace pour le **carcinome urothélial de l'urètre prostatique**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Carcinome urothélial de l'urètre prostatique (prostatic urethra urothelial carcinoma) |
| Score de Prédiction TxGNN | 0.9944 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Mogamulizumab (traduction non officielle) : « Le mogamulizumab-kpkc est un anticorps monoclonal IgG1 kappa humanisé et défucosylé qui se lie au CCR4, un récepteur couplé aux protéines G des chimiokines CC impliqué dans le trafic des lymphocytes vers divers organes. Des études non cliniques in vitro démontrent que la liaison du mogamulizumab-kpkc cible une cellule pour la cytotoxicité cellulaire dépendante des anticorps (ADCC), entraînant une déplétion des cellules cibles. » Texte original en anglais : "Mogamulizumab-kpkc is a defucosylated, humanized IgG1 kappa monoclonal antibody that binds to CCR4, a G protein-coupled receptor for CC chemokines that is involved in the trafficking of lymphocytes to various organs. Non-clinical in vitro studies demonstrate mogamulizumab-kpkc binding targets a cell for antibody-dependent cellular cytotoxicity (ADCC) resulting in depletion of the target cells." ([DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f), version du 2026-03-02 ; consulté le 2026-11-19). Sur la base des informations connues, le mogamulizumab est un anticorps monoclonal dirigé contre le récepteur de chimiokine CCR4. Il élimine les cellules CCR4+, dont les lymphocytes T régulateurs (Treg), par cytotoxicité cellulaire dépendante des anticorps (ADCC). Son efficacité a été établie dans les lymphomes T cutanés.

Le lien théorique avec le carcinome urothélial serait la déplétion des Treg dans le microenvironnement tumoral, afin de renforcer l'immunité antitumorale. Ce raisonnement reste **spéculatif** : aucune donnée ne montre que CCR4 soit exprimé ou pertinent dans cette tumeur, et la similarité avec l'indication d'origine n'a pas été évaluée.

Le score TxGNN élevé reflète une prédiction du modèle TxGNN (apprentissage profond) et ne constitue pas une preuve d'efficacité. Les autres cibles prédites (carcinomes urothéliaux du bassinet et de la vessie, tumeurs liées à HHV-8, ectomésenchymome, tumeur cutanée à cellules granuleuses maligne) reposent sur le même type de raisonnement, sans aucune donnée de soutien.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62292771 | POTELIGEO 4 mg/mL, solution à diluer pour perfusion | Solution à diluer pour perfusion | KYOWA KIRIN HOLDINGS (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-mogamulizumab-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de POTELIGEO 4 mg/mL, solution à diluer pour perfusion (code CIS 62292771), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> POTELIGEO est indiqué dans le traitement des patients adultes présentant un mycosis fongoïde (MF) ou un syndrome de Sézary (SS) qui ont reçu au moins un traitement systémique antérieur.

Source : [POTELIGEO 4 mg/mL, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/poteligeo-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 62292771 ; date d'AMM : 2018-11-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-mogamulizumab-1 -->

## Considérations de Sécurité

- **Interactions Médicamenteuses** : 83 interactions répertoriées. Parmi celles présentées, les plus importantes sont de niveau **majeur** avec le défériprone, le samarium (153Sm) lexidronam, l'adalimumab et le baricitinib. Des interactions de niveau modéré concernent notamment l'alemtuzumab, l'azathioprine, l'anakinra, le canakinumab, l'alefacept, le roflumilast, le chloramphénicol, la zidovudine, le chlorure de strontium Sr-89 et certains vaccins (anthrax, anatoxine tétanique). Les interactions avec les sels de zinc sont de niveau mineur. Globalement, il s'agit surtout d'associations avec des immunosuppresseurs ou des agents myélosuppresseurs.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5), sans essai clinique ni publication, avec un mécanisme spéculatif.
- Les mises en garde et contre-indications de la notice sont indisponibles, ce qui bloque l'évaluation de sécurité.

<!-- review:begin fr-lic-20261106-mogamulizumab-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « L'AMM française est annulée et les mises en garde et contre-indications de la notice sont indisponibles, ce qui bloque l'évaluation de sécurité. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-mogamulizumab-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice de l'ANSM (mises en garde et contre-indications) pour permettre le criblage de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank)
- Vérifier l'expression de CCR4 et la présence de Treg dans les tumeurs urothéliales (études précliniques)
- Rechercher des études publiées ou en cours sur l'anti-CCR4 dans les cancers urothéliaux
- Clarifier le statut réglementaire actuel du produit en France

<!-- review:begin fr-lic-20261106-mogamulizumab-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarifier le statut réglementaire actuel du produit en France (AMM annulée) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-mogamulizumab-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « 'AMM française est annulée et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (AMM annulée) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de POTELIGEO 4 mg/mL, solution à diluer pour perfusion est citée | Section sourcée ajoutée | [POTELIGEO 4 mg/mL, solution à diluer pour perfusion — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/poteligeo-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

