---
layout: default
title: Thiopental
parent: Prédiction du modèle uniquement (L5)
nav_order: 754
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "thiopental"
predicted_indications: ["trichotillomania", "Prinzmetal angina", "migraine disorder", "Tourette syndrome", "migraine with brainstem aura", "obsolete bundle branch block", "substance abuse/dependence", "nephrogenic syndrome of inappropriate antidiuresis"]
description: "Thiopental : nouvelle indication prédite, Trichotillomanie (trichotillomania) (niveau de preuve L5). En France, AMM dans la BDPM : 4 (valides : 4)"
---

# Thiopental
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

## Thiopental: Trichotillomanie (trichotillomania)
{: .text-alpha }

## Résumé en Une Phrase

Le thiopental est un barbiturique injectable, initialement utilisé pour l'épilepsie, la pseudotumeur cérébrale et l'hypertension intracrânienne.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **trichotillomanie**, mais **aucun essai clinique** et **aucune publication** ne soutiennent actuellement cette direction : il s'agit d'une prédiction purement algorithmique.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Trichotillomanie (trichotillomania) |
| Score de Prédiction TxGNN | 0.9995 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 4 sur 4) |
| Nombre d'AMM | 4 (valides : 4) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Thiopental est (traduction non officielle) : « Récepteur GABA-A ; modulateur allostérique positif de canal anionique ». Texte original en anglais : "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738), CC BY-SA 3.0 ; consulté le 2026-12-01). Sur la base des connaissances générales, le thiopental est un barbiturique qui renforce l'activité du récepteur GABA-A et exerce ainsi un effet inhibiteur sur le système nerveux central. Cela explique son usage dans l'épilepsie et dans le contrôle de la pression intracrânienne.

Pour la trichotillomanie, aucun lien mécanistique convaincant n'est identifié. Cette affection est prise en charge par des approches comportementales (thérapies cognitivo-comportementales) et des approches sérotoninergiques ou glutamatergiques, et non par la potentialisation GABAergique d'un anesthésique. Le score très élevé (0,9995) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique.

Il convient de noter que la trichotillomanie n'est que la prédiction la mieux classée. Parmi les autres prédictions, **l'épilepsie du lobe frontal** et **l'épilepsie-absence** sont mécanistiquement plus plausibles (niveau L4), mais elles restent dans le même domaine thérapeutique que l'indication d'origine : il s'agirait d'une extension plutôt que d'un véritable repositionnement.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement pour la trichotillomanie.

À titre d'information, pour la deuxième prédiction (épilepsie du lobe frontal), la littérature disponible se limite à des études de cohorte et des cas cliniques, dont aucune n'est un essai contrôlé :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [8223422](https://pubmed.ncbi.nlm.nih.gov/8223422/) | 1993 | Cohorte | Epilepsy Research | Test au thiopental chez 103 patients en bilan préchirurgical de l'épilepsie ; outil d'évaluation, pas un traitement |
| [18759609](https://pubmed.ncbi.nlm.nih.gov/18759609/) | 2009 | Cohorte | Journal of Neurosurgery | Absence d'activité épileptique à l'EEG chez des traumatisés crâniens traités selon un protocole ciblant la pression intracrânienne |
| [9805996](https://pubmed.ncbi.nlm.nih.gov/9805996/) | 1998 | Cas clinique | Rinsho Shinkeigaku | État de mal épileptique d'origine frontale traité avec succès par corticoïdes |
| [12446223](https://pubmed.ncbi.nlm.nih.gov/12446223/) | 2002 | Cas clinique | Epileptic Disorders | Chirurgie de l'épilepsie chez un nourrisson en état de mal épileptique dû à une dysplasie corticale |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 65708762 | THIOPENTAL VUAB 1 g, poudre pour solution injectable | Poudre pour solution injectable | VUAB PHARMA | Active |
| 65000261 | THIOPENTAL PANPHARMA 500 mg, poudre pour solution injectable | Poudre pour solution injectable | PANPHARMA | Active |
| 60010084 | THIOPENTAL VUAB 500 mg, poudre pour solution injectable | Poudre pour solution injectable | VUAB PHARMA | Active |
| 68942457 | THIOPENTAL PANPHARMA 1 g, poudre pour solution injectable | Poudre pour solution injectable | PANPHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-thiopental-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de THIOPENTAL PANPHARMA 500 mg, poudre pour solution injectable (code CIS 65000261), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> THIOPENTAL PANPHARMA est utilisé dans les indications suivantes :
> · Anesthésie de courte durée sans intubation (anesthésie brève lors d'interventions chirurgicales ne nécessitant aucune préparation pour une ventilation mécanique) ;
> · Induction d'une anesthésie générale avec ou sans intubation (induction d'une anesthésie de plus longue durée pour des interventions chirurgicales avec ou sans préparation pour une ventilation mécanique).

Source : [THIOPENTAL PANPHARMA 500 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/65000261/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 65000261 ; date d'AMM : 2017-09-21 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-thiopental-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles dans les données compilées. Veuillez consulter la notice pour ces informations.

- **Contre-indications issues du graphe de connaissances** (à confirmer avec la notice, elles ne proviennent pas du texte réglementaire) : insuffisance rénale et urémie, maladie hépatique, maladie de la vésicule biliaire, asthme (y compris allergique et intrinsèque), troubles hypotensifs, anémie, insuffisance surrénalienne (maladie d'Addison, hyperplasie surrénalienne congénitale et formes apparentées), myasthénie et maladies de la jonction neuromusculaire, porphyries (aiguë intermittente et variégée), myxœdème et hypothyroïdie.
- **Interactions médicamenteuses** : 45 interactions recensées. Les plus importantes sont de niveau **majeur** avec l'**éthanol** et la **warfarine**. Plusieurs interactions modérées concernent notamment les opioïdes et dérivés (morphine, codéine, hydrocodone), le dextrométhorphane, les antihistaminiques (cétirizine, carbinoxamine, clémastine), les cannabinoïdes (dronabinol, nabilone), la doxycycline, le nitisinone, le bleu de méthylène et les iodes radioactifs (I-131, I-123).
- **Risque général des barbituriques** (selon les éléments de littérature compilés) : potentiel d'abus et de dépendance, dépression respiratoire, hypotension et dépression myocardique.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la trichotillomanie repose uniquement sur le score du modèle (L5), sans essai, sans littérature ni mécanisme plausible. De plus, le médicament est commercialisé en France (4 AMM valides sur 4) mais les données de sécurité réglementaires sont absentes, ce qui bloque le passage à l'étape de criblage de sécurité.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer la notice ANSM (mises en garde et contre-indications) ; cette lacune est bloquante.
- Compléter les données de mécanisme d'action (DrugBank).
- Si une piste doit être poursuivie, réorienter l'évaluation vers l'épilepsie du lobe frontal ou les états de mal épileptique réfractaires (niveau L4, mécanisme plausible), en tant que question de recherche.
- Établir un lien mécanistique et des données précliniques pour la trichotillomanie avant toute étude clinique.

<!-- review:begin fr-lic-20261106-thiopental-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Établir un lien mécanistique et des données précliniques pour la trichotillomanie avant toute étude clinique. / Vérifier la disponibilité réelle du produit en France, compte tenu de l'annulation de toutes les AMM. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-thiopental-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Vérifier la disponibilité réelle du produit en France, compte tenu de l'annulation de toutes les AMM » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-01 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de THIOPENTAL PANPHARMA 500 mg, poudre pour solution injectable est citée | Section sourcée ajoutée | [THIOPENTAL PANPHARMA 500 mg, poudre pour solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/65000261/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

