---
layout: default
title: Domperidone
parent: Prédiction du modèle uniquement (L5)
nav_order: 254
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Domperidone : nouvelle indication prédite, Syndrome néphrogénique d'antidiurèse inappropriée (niveau de preuve L5). Indication d'origine : Non précisée dans les données d'AMM (usage clinique connu : …"
monitor_inn: "domperidone"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Domperidone
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **1** 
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

## Dompéridone : Du traitement symptomatique des troubles digestifs au Syndrome néphrogénique d'antidiurèse inappropriée
{: .text-alpha }

## Résumé en Une Phrase

La dompéridone est un antagoniste périphérique des récepteurs dopaminergiques D2/D3, utilisé pour prendre en charge la dyspepsie, les brûlures d'estomac, les douleurs épigastriques, les nausées et les vomissements.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **syndrome néphrogénique d'antidiurèse inappropriée (NSIAD)**,
mais **aucun essai clinique ni aucune publication** ne soutient actuellement cette direction : il s'agit d'une prédiction purement computationnelle.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non précisée dans les données d'AMM (usage clinique connu : dyspepsie, nausées, vomissements) |
| Nouvelle Indication Prédite | Syndrome néphrogénique d'antidiurèse inappropriée |
| Score de Prédiction TxGNN | 0,9908 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 10 sur 13) |
| Nombre d'AMM | 13 (valides : 10) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Domperidone est (traduction non officielle) : « Antagoniste des récepteurs dopaminergiques D2 ». Texte original en anglais : "Dopamine D2 receptor antagonist" ([ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916), CC BY-SA 3.0 ; consulté le 2026-11-19). D'après les informations pharmacologiques connues, la dompéridone agit comme antagoniste des récepteurs dopaminergiques D2 (gène DRD2) et D3 (gène DRD3), principalement en périphérie.

Le NSIAD est causé par des mutations gain de fonction du gène du récepteur V2 de la vasopressine (AVPR2). Ces mutations rendent le récepteur actif en permanence, avec rétention d'eau malgré une vasopressine indétectable. La dompéridone n'a aucune action directe connue sur le récepteur V2 ni sur la voie AMPc/aquaporine-2 en aval.

Le lien reste donc **spéculatif**. Il pourrait passer par des effets indirects sur la sécrétion de vasopressine (la dopamine module la sécrétion d'AVP) ou sur la prolactine. Cependant, un antagonisme dopaminergique ne devrait pas contrecarrer un récepteur constitutivement actif indépendamment de son ligand. Le score élevé (0.9908) provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

## Informations de Marché en France

Le texte de l'indication approuvée n'est pas renseigné.

<!-- review:begin fr-lic-20261106-domperidone-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 12 AMM recensées sont toutes annulées ; le texte de l'indication approuvée n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-domperidone-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63333858 | DOMPERIDONE BIOGARAN 10 mg, comprimé orodispersible | Comprimé orodispersible | BIOGARAN | Active |
| 62128302 | DOMPERIDONE ARROW 10 mg, comprimé orodispersible | Comprimé orodispersible | ARROW GENERIQUES | Active |
| 63394334 | DOMPERIDONE BIOGARAN 10 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 66398576 | DOMPERIDONE VIATRIS 10 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 68427304 | DOMPERIDONE ARROW 10 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 69139269 | DOMPERIDONE VIATRIS 10 mg, comprimé orodispersible | Comprimé orodispersible | VIATRIS SANTE | Active |
| 68054595 | DOMPERIDONE ZYDUS 10 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 66585953 | DOMPERIDONE TEVA 10 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 63630635 | DOMPERIDONE ALMUS 10 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 60764337 | DOMPERIDONE EG 10 mg, comprimé orodispersible | Comprimé orodispersible | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 69742865 | MOTILIUM 1 mg/ml, suspension buvable | Suspension buvable | JANSSEN CILAG | Archivée |
| 63679194 | MOTILIUM 10 mg, comprimé pelliculé | Comprimé pelliculé | JANSSEN CILAG | Archivée |
| 65065017 | DOMPERIDONE ZENTIVA 10 mg, comprimé orodispersible | Comprimé orodispersible | ZENTIVA FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-domperidone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DOMPERIDONE EG 10 mg, comprimé orodispersible (code CIS 60764337), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Adultes et adolescents (à partir de 12 ans et de 35 kg)
> DOMPERIDONE EG est indiqué pour le soulagement des symptômes de type nausées et vomissements.

Source : [DOMPERIDONE EG 10 mg, comprimé orodispersible — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60764337/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60764337 ; date d'AMM : 2007-11-07 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-domperidone-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de la notice) : syndrome du QT long, syndrome du QT long familial, torsades de pointes, maladie hépatique, maladie de la vésicule biliaire.
- **Interactions et cibles pharmacologiques** : antagonisme des récepteurs D2 (DRD2) et D3 (DRD3). Aucune interaction médicamenteuse de niveau clinique n'est renseignée.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (niveau L5), sans essai ni publication, et le mécanisme est biologiquement peu plausible pour une mutation activatrice du récepteur V2.
- Le profil de risque cardiaque (QT long, torsades de pointes) et l'absence d'AMM valide en France s'ajoutent à ces réserves.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer et analyser la notice officielle de l'ANSM (mises en garde, contre-indications), étape bloquante pour l'évaluation de sécurité
- Obtenir les données détaillées sur le mécanisme d'action (via DrugBank)
- Rechercher des données précliniques ou des cas rapportés reliant la dompéridone à la régulation de la vasopressine ou au NSIAD
- Évaluer la compatibilité des voies d'administration et la similarité avec l'indication d'origine (en attente)
- Clarifier le rapport bénéfice-risque cardiaque pour une éventuelle population de patients atteints de NSIAD

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es 12 AMM recensées sont toutes annulées ; l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DOMPERIDONE EG 10 mg, comprimé orodispersible est citée | Section sourcée ajoutée | [DOMPERIDONE EG 10 mg, comprimé orodispersible — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60764337/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

