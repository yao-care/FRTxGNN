---
layout: default
title: Miconazole
parent: Preuves modérées (L3-L4)
nav_order: 498
evidence_level: L4
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "MICONAZOLE"
predicted_indications: ["acne (disease)"]
description: "Miconazole : nouvelle indication prédite, acné (acne (disease)) (niveau de preuve L4). En France, AMM dans la BDPM : 2 (valides : 2)"
---

# Miconazole
{: .fs-9 }

Niveau de preuve: **L4** | Indications prédites: **1** 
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

## Miconazole: acné (acne (disease))
{: .text-alpha }

## Résumé en une phrase

Le miconazole est un antifongique azolé de la famille des imidazolés, utilisé en application locale (gel buccal, comprimé muco-adhésif buccogingival).
Le modèle TxGNN prédit qu'il pourrait être utile pour l'**acné (acne (disease))**, avec un score de 0.9954.
Les preuves restent limitées : **aucun essai clinique** enregistré et **4 publications**, dont une seule étude clinique de petite taille chez l'humain. Le niveau de preuve est **L4**.

## Aperçu rapide

| Élément | Contenu |
|------|------|
| Indication originale | Non renseignée dans les données locales |
| Nouvelle indication prédite | acné (acne (disease)) |
| Score de prédiction TxGNN | 0.9954 |
| Niveau de preuve | L4 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 2) |
| Nombre d'AMM | 2 (valides : 2) |
| Décision recommandée | Hold |

## Pourquoi cette prédiction est-elle raisonnable ?

Selon les rubriques « Mechanism of Action » et « Microbiology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Miconazole (traduction non officielle) : « Le miconazole est un médicament antifongique. […] Le miconazole inhibe l'enzyme cytochrome P450 14α-déméthylase, ce qui entraîne une inhibition de la synthèse de l'ergostérol, composant essentiel de la membrane cellulaire fongique. Le miconazole affecte également la synthèse des triglycérides et des acides gras et inhibe les enzymes oxydatives et peroxydatives, augmentant la quantité d'espèces réactives de l'oxygène dans la cellule. » Texte original en anglais : "Miconazole is an antifungal drug. […] Miconazole inhibits the enzyme cytochrome P450 14α-demethylase which leads to inhibition of ergosterol synthesis, an essential component of the fungal cell membrane. Miconazole also affects the synthesis of triglycerides and fatty acids and inhibits oxidative and peroxidative enzymes, increasing the amount of reactive oxygen species within the cell." ([DailyMed: Oravig (miconazole) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc2427ff-e566-4b48-b289-9e51c011250a), version du 2026-01-08 ; consulté le 2026-11-19). D'après la pharmacologie connue des azolés, le miconazole inhibe la lanostérol 14-alpha-déméthylase (CYP51) fongique et bloque ainsi la synthèse de l'ergostérol, composant essentiel de la membrane des champignons.

Plusieurs pistes rendent un lien avec l'acné plausible. Des tests in vitro montrent une activité des antifongiques azolés contre *Cutibacterium (Propionibacterium) acnes*, bactérie impliquée dans l'acné. Le miconazole agit aussi sur *Malassezia*, levure responsable de folliculites qui ressemblent cliniquement à l'acné. Enfin, une revue décrit des effets antibactériens et anti-inflammatoires sur la peau.

Il faut rester prudent : le score élevé de TxGNN est une prédiction computationnelle, pas une preuve clinique. Les données disponibles ne comportent pas d'étude clinique robuste dans l'acné elle-même.

## Preuves d'essais cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la littérature

| PMID | Année | Type | Revue | Résultats principaux |
|------|-----|------|------|---------|
| [18627330](https://pubmed.ncbi.nlm.nih.gov/18627330/) | 2008 | Revue | Expert Opinion on Pharmacotherapy | Revue des effets multiples du miconazole sur les affections cutanées, dont ses effets antibactériens et anti-inflammatoires ; seule référence qui étaie le niveau de preuve retenu |
| [15536660](https://pubmed.ncbi.nlm.nih.gov/15536660/) | 2004 | Étude clinique (split-face) | Skin Research and Technology | Évaluation clinique et bio-instrumentale dans l'acné inflammatoire cataméniale légère ; étude de petite taille, non pivot |
| [20045949](https://pubmed.ncbi.nlm.nih.gov/20045949/) | 2010 | Étude in vitro | Biological & Pharmaceutical Bulletin | Activité in vitro d'antifongiques azolés contre *P. acnes* isolé de patients atteints d'acné vulgaire |
| [8593718](https://pubmed.ncbi.nlm.nih.gov/8593718/) | 1995 | Étude clinique / essai thérapeutique | Clinical and Experimental Dermatology | Folliculite à *Pityrosporum (Malassezia)*, souvent confondue avec l'acné vulgaire ; ce n'est pas de l'acné vraie |

## Informations de marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69184289 | DAKTARIN 2 %, gel buccal | Gel | KENVUE FRANCE | Active |
| 69980852 | LORAMYC 50 mg, comprimé buccogingival muco-adhésif | Comprimé muco-adhésif | VECTANS PHARMA | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les autorisations du tableau ci-dessus concernent des spécialités à base de miconazole seul ; leur statut à jour figure dans l'Aperçu rapide et dans ce tableau.

<!-- review:begin fr-lic-20261201s-miconazole-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les deux autorisations sont valides et concernent des spécialités à base de miconazole seul. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-miconazole-1 -->

<!-- review:begin fr-lsmpc-20261225-miconazole-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DAKTARIN 2 %, gel buccal (code CIS 69184289), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> DAKTARIN 2 %, gel buccal est indiqué dans le traitement des mycoses de la cavité buccale de l’adulte et de l’enfant âgé de 4 mois et plus (voir rubriques 4.3 et 4.4) : muguet, perlèche, glossites, gingivites, stomatites.

Source : [DAKTARIN 2 %, gel buccal — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69184289/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 69184289 ; date d'AMM : 1984-05-04 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-miconazole-1 -->

## Considérations de sécurité

**Interactions médicamenteuses** : 100 interactions sont recensées. Parmi celles de niveau modéré figurent le paclitaxel, le fentanyl, l'acalabrutinib, la nifédipine, l'éthinylestradiol, l'estradiol, l'alfentanil, l'alfuzosine, l'aliskiren, l'alosétron, l'alprazolam, l'amiodarone, l'amitriptyline, l'amlodipine et l'hydrocodone. Des interactions mineures existent notamment avec le dolutégravir, la loratadine, l'amphotéricine B et l'ambrisentan.

Veuillez consulter la notice pour les mises en garde et contre-indications.

## Conclusion et prochaines étapes

**Décision : Hold**

**Justification :**
La prédiction repose surtout sur le modèle et sur une revue générale ; aucune étude clinique solide dans l'acné n'est disponible (niveau de preuve L4). Les données de sécurité issues de la notice manquent également.

**Pour avancer, les éléments suivants sont nécessaires :**
- Un essai clinique contrôlé de miconazole dans l'acné
- Les données détaillées sur le mécanisme d'action
- Les mises en garde et contre-indications de la notice officielle
- Une évaluation de la faisabilité de la voie d'administration (topique cutanée) pour cette nouvelle indication

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Oravig (miconazole) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc2427ff-e566-4b48-b289-9e51c011250a) |
| 2026-12-01 | « les deux autorisations valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DAKTARIN 2 %, gel buccal est citée | Section sourcée ajoutée | [DAKTARIN 2 %, gel buccal — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/69184289/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

