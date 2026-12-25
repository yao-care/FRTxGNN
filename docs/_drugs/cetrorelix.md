---
layout: default
title: Cetrorelix
parent: Prédiction du modèle uniquement (L5)
nav_order: 158
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Cetrorelix : nouvelle indication prédite, Hypertrichose (niveau de preuve L5). Indication d'origine : Non renseignée dans les données d'AMM (selon les données pharmacologi…"
monitor_inn: "cetrorelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "persistent fetal circulation syndrome", "familial isolated trichomegaly", "familial male-limited precocious puberty", "aromatase excess syndrome", "centra precocious puberty 1"]
---

# Cetrorelix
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

## Cétrorélix : De l'inhibition des pics prématurés de LH à l'hypertrichose
{: .text-alpha }

## Resume en Une Phrase

Le cétrorélix est un antagoniste du récepteur de la GnRH, utilisé dans la stimulation ovarienne contrôlée pour empêcher les pics prématurés de LH lors des traitements de fertilité.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**hypertrichose**, mais **aucun essai clinique** ni **aucune publication** ne soutient actuellement cette direction.
La prédiction repose uniquement sur le modèle (niveau de preuve L5).

---

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données d'AMM (selon les données pharmacologiques : prévention des pics prématurés de LH lors de la stimulation ovarienne contrôlée) |
| Nouvelle Indication Predite | Hypertrichose |
| Score de Prediction TxGNN | 0,9998 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Decision Recommandee | Hold |

---

## Pourquoi Cette Prediction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Cetrorelix (traduction non officielle) : « La GnRH induit la production et la libération de l'hormone lutéinisante (LH) et de l'hormone folliculo-stimulante (FSH) par les cellules gonadotropes de l'antéhypophyse. En raison d'un rétrocontrôle positif de l'estradiol (E2) en milieu de cycle, la libération de GnRH est accrue, ce qui entraîne un pic de LH. » Texte original en anglais : "GnRH induces the production and release of luteinizing hormone (LH) and follicle stimulating hormone (FSH) from the gonadotrophic cells of the anterior pituitary. Due to a positive estradiol (E2) feedback at midcycle, GnRH liberation is enhanced resulting in an LH-surge." ([DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79), version du 2025-09-22 ; consulté le 2026-11-19). D'après les informations pharmacologiques connues, le cétrorélix est un peptide qui bloque le récepteur de la GnRH (gène GNRHR) au niveau hypophysaire. Il réduit ainsi la sécrétion de LH et de FSH, et par conséquent la production gonadique d'androgènes et d'œstrogènes.

Le lien avec l'hypertrichose reste spéculatif. Une baisse de la signalisation androgénique pourrait théoriquement influencer la pousse des poils sensibles aux androgènes. Or, la plupart des formes d'hypertrichose (congénitale, médicamenteuse, génétique) ne dépendent pas des androgènes. Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les autres prédictions du modèle appellent le même constat, car la plupart n'ont pas de justification mécanistique plausible :
- **Hypertrichose universelle congénitale de type Ambras**, **syndromes malformatifs dentaires/parodontaux**, **syndrome avec malformation de Dandy-Walker**, **anomalie génétique isolée de la tige pilaire**, **syndrome de circulation fœtale persistante**, **trichomégalie familiale isolée** : ces affections sont génétiques ou développementales, sans lien plausible avec l'antagonisme de la GnRH.
- **Syndrome d'excès d'aromatase** : le défaut primaire est l'aromatisation périphérique, pour laquelle les inhibiteurs de l'aromatase constituent le traitement mécanistiquement direct.
- **Puberté précoce centrale** et **puberté précoce familiale limitée au sexe masculin** : ce sont les prédictions les plus plausibles biologiquement (niveau L4, « question de recherche »). Pour la puberté précoce centrale, le blocage du récepteur de la GnRH est cohérent, mais le traitement de référence repose sur les agonistes. Pour la forme familiale masculine (mutations activatrices de LHCGR), un antagoniste de la GnRH ne bloquerait pas l'activité constitutive du récepteur. Dans les deux cas, la demi-vie courte, les administrations fréquentes, le manque de données pédiatriques.

<!-- review:begin fr-lic-20261106-cetrorelix-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Dans les deux cas, la demi-vie courte, les administrations fréquentes, le manque de données pédiatriques et l'annulation des AMM limitent l'intérêt pratique. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cetrorelix-1 -->

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Litterature

Aucune littérature associée disponible actuellement.

---

## Informations de Marche en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65669398 | CEZIBOE 0,25 mg, solution injectable en seringue pré-remplie | Solution injectable | SUN PHARMACEUTICAL INDUSTRIES EUROPE (PAYS BAS) | Active |
| 60650426 | CETROTIDE 0,25 mg, poudre et solvant pour solution injectable | Poudre et solvant pour solution injectable | MERCK EUROPE (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-cetrorelix-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CETROTIDE 0,25 mg, poudre et solvant pour solution injectable (code CIS 60650426), publié par l'Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM. Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Prévention de l’ovulation prématurée chez les patientes incluses dans un protocole de stimulation ovarienne contrôlée, suivie de prélèvement d’ovocytes et de techniques de reproduction assistée.
> Dans les études cliniques, Cetrotide a été associé à la gonadotrophine de femme ménopausée (HMG).

Source : [CETROTIDE 0,25 mg, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cetrotide-epar-product-information_fr.pdf), rubrique 4.1 Indications thérapeutiques ; code CIS 60650426 ; date d'AMM : 1999-04-13 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-cetrorelix-1 -->

## Considerations de Securite

**Interactions Medicamenteuses :** la requête d'interactions est terminée. Elle ne signale aucune interaction médicamenteuse cliniquement documentée. Elle retourne uniquement l'information pharmacologique de la cible, le récepteur de la GnRH₁ (GNRHR), sans niveau de gravité.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles. Veuillez consulter la notice pour ces informations de sécurité.

---

## Conclusion et Prochaines Etapes

**Decision : Hold**

**Justification :**
- Toutes les prédictions reposent uniquement sur le modèle (L5), ou sur un raisonnement mécanistique indirect (L4 pour les deux formes de puberté précoce), sans essai ni publication. Le mécanisme est faible ou absent pour l'hypertrichose.
- Les données de sécurité issues de la notice manquent, ce qui bloque le passage au criblage de sécurité.

<!-- review:begin fr-lic-20261106-cetrorelix-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le mécanisme est faible ou absent pour l'hypertrichose, et les AMM françaises sont toutes annulées. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-cetrorelix-2 -->

**Pour avancer, les elements suivants sont necessaires :**
- Récupérer et analyser la notice (mises en garde, contre-indications) sur le site de l'ANSM.
- Compléter les données sur le mécanisme d'action via DrugBank.
- Réaliser une revue de la littérature et des registres d'essais pour l'hypertrichose, et surtout pour la puberté précoce centrale, seule piste à étudier comme question de recherche.
- Évaluer la faisabilité pratique (demi-vie courte, voie injectable, population pédiatrique, statut commercial) avant tout développement.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et l'annulation des AMM limitent l'intérêt pratique » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « et les AMM françaises sont toutes annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CETROTIDE 0,25 mg, poudre et solvant pour solution injectable est citée | Section sourcée ajoutée | [CETROTIDE 0,25 mg, poudre et solvant pour solution injectable — information produit en français (EMA)](https://www.ema.europa.eu/fr/documents/product-information/cetrotide-epar-product-information_fr.pdf) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

