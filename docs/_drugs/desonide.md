---
layout: default
title: Desonide
parent: Prédiction du modèle uniquement (L5)
nav_order: 228
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "desonide"
predicted_indications: ["polyp of vocal cord", "polyp of middle ear", "polyp of external auditory canal", "polyp of frontal sinus", "polyp of ureter", "polyp of vulva", "fibroepithelial polyp", "neoplastic polyp", "epulis", "uterine polyp"]
description: "Desonide : nouvelle indication prédite, Polyp of vocal cord (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 2)"
---

# Desonide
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

## Desonide: Polyp of vocal cord
{: .text-alpha }

## Resume en Une Phrase

Desonide est un corticoide topique de faible puissance, utilise a l'origine dans des affections inflammatoires et allergiques, notamment la dermatite atopique, la dermatite de contact et la dermatite seborrheique.
Le modele TxGNN predit qu'il pourrait etre efficace pour le **polype des cordes vocales**,
mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prediction purement computationnelle.

---

## Apercu Rapide

| Element | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Predite | Polyp of vocal cord |
| Score de Prediction TxGNN | 0.9991 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 3) |
| Nombre d'AMM | 3 (valides : 2) |
| Decision Recommandee | Hold |

---

## Pourquoi Cette Prediction est-elle Raisonnable ?

Actuellement, les donnees detaillees sur le mecanisme d'action ne sont pas disponibles. Sur la base des informations connues, desonide est un corticoide topique de faible puissance a activite anti-inflammatoire. Son efficacite dans les dermatoses inflammatoires est etablie, et mecanistiquement, un effet glucocorticoide pourrait etre applicable a des lesions associees a une inflammation chronique et a un oedeme.

Les polypes des cordes vocales sont souvent associes a une inflammation chronique et a un oedeme, ce qui rend un effet glucocorticoide concevable. Cependant, cette hypothese reste theorique : le medicament est une formulation dermatologique en creme, sans voie etablie d'administration laryngee, et aucune donnee ne soutient la prediction.

Les autres predictions du modele (polypes de l'oreille moyenne, du conduit auditif externe, du sinus frontal, de l'uretere, de la vulve, polype fibroepithelial, polype neoplasique, epulis, polype uterin) presentent des scores similaires (0,9990 a 0,9991), toutes au niveau de preuve L5 et sans aucune donnee clinique. Le conduit auditif externe, tapisse de peau, offre une plausibilite de voie d'administration un peu superieure. Pour le sinus frontal, la classe des corticoides est etablie dans la polypose nasosinusienne, mais avec des agents intranasaux et non desonide. Pour les polypes neoplasiques, aucune plausibilite biologique n'est identifiee.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associe enregistre actuellement.

---

## Preuves de la Litterature

Aucune litterature associee disponible actuellement.

---

## Informations de Marche en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62294181 | LOCATOP 0,1 %, crème | Crème | PIERRE FABRE MEDICAMENT | Active |
| 65055507 | TRIDESONIT 0,05 POUR CENT, crème | Crème | ALLIANCE PHARMA (IRLANDE) | Active |
| 61243216 | LOCAPRED 0,1 %, crème | Crème | PIERRE FABRE MEDICAMENT | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-desonide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de LOCATOP 0,1 %, crème (code CIS 62294181), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> LOCATOP est indiqué chez les adultes, les nourrissons, les enfants et les adolescents.
> 1. Indications privilégiées où la corticothérapie locale est tenue pour le meilleur traitement :
> · eczéma de contact
> · dermatite atopique
> · lichénification
> 2. Indications où la corticothérapie locale est l’un des traitements habituels :
> · dermite de stase
> · psoriasis (à l’exclusion des plaques très étendues)

Source : [LOCATOP 0,1 %, crème — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62294181/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62294181 ; date d'AMM : 1995-02-17 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-desonide-1 -->

## Considerations de Securite

Les informations de la notice (mises en garde, contre-indications) ne sont pas disponibles dans les donnees compilees pour ce rapport ; veuillez consulter la notice pour les informations de securite.

- **Contre-indications issues du graphe de connaissances** (relations medicament-maladie du graphe, et non texte de la notice) : hypertension, epilepsie, maladie hepatique, maladie de la vesicule biliaire, hyperglycemie, insuffisance cardiaque congestive, keratite herpetique, rougeole, deficits hypophysaires (dont deficit en hormone de croissance et hypogonadisme hypogonadotrope, syndrome de Kallmann, syndrome de Sheehan), ainsi que certains troubles du cycle de l'uree (deficit en carbamoyl phosphate synthetase I, hyperargininemie, citrullinemie). Ces elements sont indicatifs et doivent etre verifies par rapport au texte reglementaire.
- **Interactions medicamenteuses** : aucune interaction retrouvee dans les donnees compilees.

---

## Conclusion et Prochaines Etapes

**Decision : Hold**

**Justification :**
- La prediction repose uniquement sur le modele (L5), sans essai clinique ni publication. Il n'existe pas de voie d'administration etablie pour une creme topique vers le larynx.
- Les donnees de securite de la notice sont manquantes, ce qui empeche de passer a l'etape de criblage de securite.

<!-- review:begin fr-lic-20261106-desonide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Il n'existe pas de voie d'administration etablie pour une creme topique vers le larynx, et toutes les AMM francaises sont annulees. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-desonide-1 -->

**Pour avancer, les elements suivants sont necessaires :**
- Recuperer la notice de l'ANSM (mises en garde et contre-indications) et le texte des indications approuvees
- Obtenir les donnees sur le mecanisme d'action aupres de DrugBank
- Realiser une revue de la litterature sur les corticoides dans les polypes des cordes vocales et d'autres polypes de sites cutanes ou cutaneo-muqueux
- Evaluer la faisabilite de la voie d'administration (formulation adaptee au site cible), en priorite pour le conduit auditif externe

<!-- review:begin fr-lic-20261106-desonide-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Evaluer la faisabilite de la voie d'administration (formulation adaptee au site cible), en priorite pour le conduit auditif externe / Examiner l'interet reel d'une relance, compte tenu de l'annulation de toutes les AMM » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-desonide-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et toutes les AMM francaises sont annulees » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Examiner l'interet reel d'une relance, compte tenu de l'annulation de toutes les AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-24 | Tableau : l’AMM 61243216 (LOCAPRED 0) est archivée, non active | Remplacé par le tableau d'AMM généré par programme (auparavant : Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal)) | [Base de données publique des médicaments (BDPM) – fiche 61243216](https://base-donnees-publique.medicaments.gouv.fr/medicament/61243216/extrait) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de LOCATOP 0,1 %, crème est citée | Section sourcée ajoutée | [LOCATOP 0,1 %, crème — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62294181/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

