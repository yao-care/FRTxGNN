---
layout: default
title: Finasteride
parent: Prédiction du modèle uniquement (L5)
nav_order: 327
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "finasteride"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
description: "Finasteride : nouvelle indication prédite, Hypertrichose universelle congénitale de type Ambras (Ambras type hypertrichosis universalis congenita) (niveau de preuve L5). Indication d'origine : Non re…"
---

# Finasteride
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

## Finasteride: Hypertrichose universelle congénitale de type Ambras (Ambras type hypertrichosis universalis congenita)
{: .text-alpha }

## Résumé en Une Phrase

La finastéride est un inhibiteur de la 5-alpha-réductase, initialement utilisé pour le traitement de l'**hyperplasie bénigne de la prostate**.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour l'**hypertrichose universelle congénitale de type Ambras**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Hypertrichose universelle congénitale de type Ambras (Ambras type hypertrichosis universalis congenita) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Finasteride (traduction non officielle) : « Le développement et l'augmentation de volume de la prostate dépendent d'un androgène puissant, la 5α-dihydrotestostérone (DHT). La 5α-réductase de type II métabolise la testostérone en DHT dans la prostate, le foie et la peau. […] Le finastéride est un inhibiteur compétitif et spécifique de la 5α-réductase de type II, avec laquelle il forme lentement un complexe enzymatique stable. » Texte original en anglais : "The development and enlargement of the prostate gland is dependent on the potent androgen, 5α-dihydrotestosterone (DHT). Type II 5α-reductase metabolizes testosterone to DHT in the prostate gland, liver and skin. […] Finasteride is a competitive and specific inhibitor of Type II 5α-reductase with which it slowly forms a stable enzyme complex." ([DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b), version du 2026-03-18 ; consulté le 2026-11-19). Sur la base des connaissances générales, la finastéride est un inhibiteur de la 5-alpha-réductase de type II : elle réduit la production de dihydrotestostérone (DHT), hormone qui influence les follicules pileux sensibles aux androgènes. Son efficacité dans l'hyperplasie bénigne de la prostate est établie.

Le lien avec l'hypertrichose de type Ambras est **faible et spéculatif**. Ce syndrome est une hypertrichose congénitale d'origine génétique (remaniements du chromosome 8q affectant la régulation de TRPS1), sans dépendance androgénique clairement démontrée. Le score élevé du modèle ne repose sur aucune donnée clinique ou publiée.

Les autres prédictions du modèle vont dans le même sens : l'hypertrichose acquise (non androgéno-dépendante, lien mécanistique faible), l'anomalie génétique isolée de la tige pilaire et la trichomégalie familiale isolée (liens spéculatifs), ainsi que des syndromes malformatifs (dentaires/parodontaux, syndrome de Dandy-Walker) pour lesquels aucun lien plausible n'apparaît et qui reflètent probablement des similarités apprises par le modèle TxGNN (apprentissage profond) entre maladies apparentées, et non une preuve biologique. Dans les contextes développementaux, la finastéride appelle en outre à la prudence en raison de ses effets connus sur le développement génital du fœtus masculin.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature directement associée à l'hypertrichose de type Ambras n'est disponible actuellement.

Pour la deuxième prédiction (hypertrichose, score 0,9999), quatre publications indirectes ont été retrouvées. Aucune ne rapporte d'étude contrôlée de la finastéride dans l'hypertrichose ; elles ne fournissent qu'un contexte général, et leurs résumés doivent être vérifiés avant toute conclusion.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [12223963](https://pubmed.ncbi.nlm.nih.gov/12223963/) | 2002 | Revue | Ann Dermatol Venereol | Hirsutisme et hypertrichose de l'adulte : l'hypertrichose touche des zones non androgéno-dépendantes ; causes iatrogènes, métaboliques, nutritionnelles ou paranéoplasiques |
| [10330884](https://pubmed.ncbi.nlm.nih.gov/10330884/) | 1999 | Revue | Ther Umsch | Revue des options thérapeutiques de l'alopécie androgénétique et de l'hirsutisme |
| [12942187](https://pubmed.ncbi.nlm.nih.gov/12942187/) | 2003 | Revue | Hautarzt | Méthodes thérapeutiques des maladies du cheveu : finastéride dans la calvitie masculine, épilation laser dans l'hypertrichose et l'hirsutisme |
| [12444520](https://pubmed.ncbi.nlm.nih.gov/12444520/) | 2002 | Autre (description d'instrument diagnostique) | Hautarzt | TrichoScan : outil d'analyse numérique des cheveux, sans lien direct avec la finastéride |

---

## Informations de Marché en France

Le texte d'indication n'est pas renseigné.

<!-- review:begin fr-lic-20261106-finasteride-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont toutes **annulées** (voici les 5 premières). Le texte d'indication n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-finasteride-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67836928 | FINASTERIDE EG 1 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61672151 | FINASTERIDE SANDOZ 5 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 69699613 | FINASTERIDE ZENTIVA 5 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 63127452 | FINASTERIDE ALMUS 5 mg, comprimé pelliculé | Comprimé pelliculé | ALMUS FRANCE | Active |
| 60123363 | FINASTERIDE ACCORD 5 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 62120177 | FINASTERIDE ARROW LAB 1 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 62517392 | FINASTERIDE EG 5 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66378659 | FINASTERIDE ZYDUS FRANCE 1 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 62828991 | FINASTERIDE BIOGARAN 5 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 69693507 | FINASTERIDE ARROW LAB 5 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 68347107 | FINASTERIDE CRISTERS 1 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 67859371 | CHIBRO-PROSCAR 5 mg, comprimé pelliculé | Comprimé pelliculé | DIFARMED (ESPAGNE) | Active |
| 69249210 | FINASTERIDE BAILLEUL 1 mg, comprimé pelliculé | Comprimé pelliculé | LABORATOIRES BAILLEUL (LUXEMBOURG) | Active |
| 67685458 | FINASTERIDE ZENTIVA 1 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 63560165 | FINASTERIDE LA COLINA 5 mg, comprimé pelliculé | Comprimé pelliculé | LA COLINA (FRANCE) | Active |
| 61699383 | FINASTERIDE VIATRIS 1 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 61798869 | FINCREZO 2,275 mg/mL, solution pour pulvérisation cutanée | Solution pour pulvérisation | LABORATOIRES BAILLEUL (LUXEMBOURG) | Active |
| 67145743 | FINASTERIDE VIATRIS 5 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 62619486 | FINASTERIDE SANDOZ 1 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 69153913 | FINASTERIDE CRISTERS 5 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

Parmi l'ensemble des AMM figure aussi une présentation topique (FINCREZO 2,275 mg/mL, solution pour pulvérisation cutanée), dont le statut à jour figure dans le tableau ci-dessus.

<!-- review:begin fr-lic-20261112-finasteride-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « solution pour pulvérisation cutanée), également annulée. » D'après la BDPM (données du 2026-11-09), l'AMM de FINCREZO 2,275 mg/mL (61798869) est active. Mis à jour le 2026-12-01 : nombres et statuts d'AMM écrits en dur retirés ; l'état à jour figure dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261112-finasteride-1 -->

---

<!-- review:begin fr-lsmpc-20261225-finasteride-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de FINASTERIDE ACCORD 5 mg, comprimé pelliculé (code CIS 60123363), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> FINASTERIDE ACCORD est indiqué dans le traitement et le contrôle de l'hypertrophie bénigne de la prostate (HBP) afin de:
> · réduire l'hypertrophie prostatique, améliorer le débit urinaire ainsi que les symptômes associés à l'HBP.
> · réduire l'incidence des rétentions aiguës d'urine et des interventions chirurgicales, notamment les résections transurétrales de la prostate (RTUP) et les prostatectomies.

Source : [FINASTERIDE ACCORD 5 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60123363/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60123363 ; date d'AMM : 2009-01-20 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-finasteride-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : maladie hépatique, maladie de la vésicule biliaire.
- **Interactions médicamenteuses** : 321 interactions recensées, dont les niveaux de gravité sont tous classés « inconnu » dans les données disponibles. Exemples : calcitriol, doxycycline, clotrimazole, dolasétron, dicyclomine, chlorhexidine, famotidine, acide acétylsalicylique, amoxicilline, bupropion, oméprazole, métformine, morphine.

Les mises en garde et contre-indications officielles de la notice ne sont pas disponibles : veuillez consulter la notice pour ces informations.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le score du modèle (niveau L5) : aucun essai clinique, aucune publication, et un lien mécanistique spéculatif avec une maladie génétique non androgéno-dépendante. De plus, les données de sécurité de la notice sont manquantes (étape de criblage de sécurité bloquée).

<!-- review:begin fr-lic-20261201s-finasteride-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « De plus, le médicament est commercialisé en France (20 AMM valides), et les données » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-finasteride-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice ANSM (mises en garde et contre-indications) — élément bloquant
- Obtenir les données détaillées sur le mécanisme d'action (DrugBank)
- Rechercher des données précliniques ou des rapports de cas sur la finastéride dans les hypertrichoses congénitales, et vérifier les résumés des revues indirectes
- Évaluer la faisabilité de la voie d'administration et les risques développementaux (effets sur le fœtus masculin)
- Clarifier le statut réglementaire

<!-- review:begin fr-lic-20261201s-finasteride-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Clarifier le statut réglementaire (médicament commercialisé, 20 AMM valides) » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-finasteride-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 20 AMM recensées sont toutes **annulées** (voici les 5 premières) » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | FINCREZO : AMM active, non annulée | Corrigé (révisé le 2026-12-01 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b) |
| 2026-12-01 | « commercialisé, 20 AMM valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | prémisse « 20 AMM valides » retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de FINASTERIDE ACCORD 5 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [FINASTERIDE ACCORD 5 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60123363/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

