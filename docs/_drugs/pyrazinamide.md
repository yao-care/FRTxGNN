---
layout: default
title: Pyrazinamide
parent: Prédiction du modèle uniquement (L5)
nav_order: 641
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "PYRAZINAMIDE"
predicted_indications: ["infectious otitis media", "middle ear disease", "otosalpingitis", "chronic otitis media", "suppurative otitis media", "non-suppurative otitis media", "middle ear cholesterol granuloma", "allergic otitis media", "Lyme disease", "infectious otitis interna"]
description: "Pyrazinamide : nouvelle indication prédite, Otite moyenne infectieuse (infectious otitis media) (niveau de preuve L5). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Pyrazinamide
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

## Pyrazinamide: Otite moyenne infectieuse (infectious otitis media)
{: .text-alpha }

## Résumé en Une Phrase

Pyrazinamide est un antituberculeux de première ligne, utilisé à l'origine dans le traitement de la tuberculose pulmonaire et des tuberculoses méningées.
Le modèle TxGNN prédit qu'il pourrait être efficace pour l'**otite moyenne infectieuse**, mais **aucun essai clinique** ni **aucune publication** ne soutient directement cette prédiction. Les 3 publications trouvées pour des indications voisines (oreille moyenne, otite chronique) sont des cas cliniques de tuberculose de l'oreille.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Otite moyenne infectieuse (infectious otitis media) |
| Score de Prédiction TxGNN | 0.9996 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Pyrazinamide est (traduction non officielle) : « Inhibiteur de l'acide gras synthase ; inhibiteur du ribosome 70S ». Texte original en anglais : "Fatty acid synthase inhibitor; 70S ribosome inhibitor" ([ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, le pyrazinamide fait partie des schémas antituberculeux multimédicamenteux. Il est actif contre *Mycobacterium tuberculosis* : son efficacité repose sur un pH acide et sur sa conversion en acide pyrazinoïque par la pyrazinamidase mycobactérienne.

Le lien avec l'otite moyenne est donc **limité** : il n'existe que pour la forme tuberculeuse, rare. Le pyrazinamide n'est pas actif contre les agents habituels de l'otite moyenne (*S. pneumoniae*, *H. influenzae*, *M. catarrhalis*). Le score élevé provient du modèle TxGNN (deep learning) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Les autres prédictions du même groupe sont soit une extension de l'indication d'origine à un autre site anatomique (tuberculose de l'oreille moyenne ou otite tuberculeuse chronique), soit dépourvues de justification plausible (granulome cholestérolique, otite allergique, otite non suppurée).

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Aucune littérature n'est disponible pour l'otite moyenne infectieuse. Les publications ci-dessous concernent des indications voisines (oreille moyenne, otite chronique et suppurée), toutes classées comme preuves de faible niveau.

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [26785789](https://pubmed.ncbi.nlm.nih.gov/26785789/) | 2013 | Cas clinique | Int J Mycobacteriol | Tuberculose nasale et de l'oreille moyenne chez une femme de 55 ans, traitée 9 mois par rifampicine, isoniazide et pyrazinamide ; pas de récidive après un an |
| [15168420](https://pubmed.ncbi.nlm.nih.gov/15168420/) | 2004 | Cas clinique | Am J Kidney Dis | Otite moyenne tuberculeuse chez un greffé rénal, après otites chroniques traitées plusieurs fois par antibiothérapie empirique |
| [41783873](https://pubmed.ncbi.nlm.nih.gov/41783873/) | 2026 | Cas clinique | Cureus | Otite moyenne tuberculeuse à présentation insidieuse, diagnostic retardé dans une région à faible prévalence |
| [8011030](https://pubmed.ncbi.nlm.nih.gov/8011030/) | 1994 | Observation clinique | Laryngo-Rhino-Otologie | 12 patients avec tuberculose de la tête et du cou, dont un cas d'atteinte de l'oreille moyenne |
| [21439219](https://pubmed.ncbi.nlm.nih.gov/21439219/) | 2011 | Étude animale | J Am Assoc Lab Anim Sci | Torticolis chez des souris infectées par *M. tuberculosis*, y compris sous traitements associant pyrazinamide (lien indirect) |

Remarque : les publications sur la sacro-iliite et la tuberculose orbito-faciale, également retrouvées, sont hors sujet et n'ont pas été retenues.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 66454982 | PIRILENE 500 mg, comprimé | Comprimé | SANOFI WINTHROP INDUSTRIE | Active |
| 64208131 | RIFATER, comprimé enrobé | Comprimé enrobé | SANOFI WINTHROP INDUSTRIE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-pyrazinamide-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PIRILENE 500 mg, comprimé (code CIS 66454982), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement des nouveaux cas de tuberculose pulmonaire par traitement court en association avec les antibiotiques standards (rifampicine, isoniazide, et éthambutol), pendant les deux premiers mois du traitement, pour accélérer la vitesse de négativation de l'expectoration et réduire la durée globale du traitement (6 mois).
> · Traitement de la tuberculose pulmonaire et extrapulmonaire à bacilles résistants aux antibiotiques majeurs (isoniazide et/ou rifampicine) en association avec les autres antibiotiques disponibles.

Source : [PIRILENE 500 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66454982/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 66454982 ; date d'AMM : 1980-07-22 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-pyrazinamide-1 -->

## Considérations de Sécurité

- **Contre-indications ou maladies à risque (graphe de connaissances, hors notice)** : insuffisance hépatique (y compris aiguë), maladie du foie, hépatite, porphyries (héréditaire, troubles du métabolisme des porphyrines), maladie de la vésicule biliaire, diabète et acidocétose diabétique, goutte, neuropathie périphérique et maladies du système nerveux périphérique, abus ou dépendance à une substance, acétylation lente.
- **Interactions médicamenteuses** : 56 interactions recensées. Les deux de niveau modéré sont l'acide picosulfurique et la naltrexone. Parmi les autres, de niveau non précisé : pantoprazole, oméprazole, lansoprazole, ranitidine, famotidine, prednisone, prednisolone, vancomycine, amphotéricine B, métronidazole, glibenclamide, amoxicilline, streptomycine, acide acétylsalicylique, sulfasalazine, mésalazine, morphine et chlorure de potassium.

Les mises en garde et contre-indications issues de la notice n'ont pas pu être obtenues. Veuillez consulter la notice pour les informations de sécurité officielles.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5) pour l'otite moyenne infectieuse : aucun essai, aucune littérature, et un mécanisme non applicable aux pathogènes habituels. Les seules données concernent des cas de tuberculose de l'oreille, où le pyrazinamide fait déjà partie du traitement standard, ce qui ne constitue pas une nouvelle indication.
- Les données de sécurité de la notice sont manquantes.

<!-- review:begin fr-lic-20261106-pyrazinamide-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le médicament n'a plus d'AMM valide en France (2 AMM annulées), et les données de sécurité de la notice sont manquantes. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-pyrazinamide-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Les données de sécurité de la notice (mises en garde, contre-indications) auprès de l'ANSM, indispensables avant tout examen de sécurité
- Les données détaillées sur le mécanisme d'action
- Si la piste est poursuivie, la restreindre à l'otite moyenne tuberculeuse confirmée, avec une revue systématique des cas publiés
- Une évaluation du statut réglementaire

<!-- review:begin fr-lic-20261201s-pyrazinamide-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Une évaluation du statut réglementaire, sachant que le médicament est commercialisé en France avec 2 AMM valides sur 2 » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-pyrazinamide-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « e médicament n'a plus d'AMM valide en France (2 AMM annulées), et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614) |
| 2026-12-01 | prémisse « commercialisé, 2 AMM valides sur 2 » retirée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PIRILENE 500 mg, comprimé est citée | Section sourcée ajoutée | [PIRILENE 500 mg, comprimé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/66454982/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

