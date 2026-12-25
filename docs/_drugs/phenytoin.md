---
layout: default
title: Phenytoin
parent: Prédiction du modèle uniquement (L5)
nav_order: 601
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
description: "Phenytoin : nouvelle indication prédite, Néoplasme du nerf trijumeau (trigeminal nerve neoplasm) (niveau de preuve L5). En France, AMM dans la BDPM : 3 (valides : 2)"
---

# Phenytoin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **3** 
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

## Phenytoin: Néoplasme du nerf trijumeau (trigeminal nerve neoplasm)
{: .text-alpha }

## Résumé en Une Phrase

La phénytoïne est un antiépileptique, utilisé à l'origine pour traiter l'épilepsie (crises tonico-cloniques généralisées, épilepsie partielle, état de mal épileptique, syndrome de Lennox-Gastaut).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **néoplasme du nerf trijumeau**, mais **aucun essai clinique** et **aucune publication pertinente** ne soutiennent cette prédiction : elle repose uniquement sur le modèle (niveau L5).
Le score élevé provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, non une preuve biologique, avec la névralgie du trijumeau, que la phénytoïne traite effectivement.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Néoplasme du nerf trijumeau (trigeminal nerve neoplasm) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 2 sur 3) |
| Nombre d'AMM | 3 (valides : 2) |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Phenytoin (traduction non officielle) : « Le mécanisme précis par lequel la phénytoïne exerce son effet thérapeutique n'a pas été établi, mais on pense qu'il implique un blocage voltage-dépendant des canaux sodiques membranaires, entraînant une réduction des décharges neuronales soutenues à haute fréquence. » Texte original en anglais : "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353), version du 2026-06-25 ; consulté le 2026-11-19). Sur la base des connaissances pharmacologiques générales, la phénytoïne bloque les canaux sodiques voltage-dépendants et limite les décharges neuronales répétitives soutenues, ce qui explique son efficacité dans l'épilepsie.

Ce mécanisme est pertinent pour la **névralgie du trijumeau** (douleur due à des décharges aberrantes de la racine nerveuse), pour laquelle la phénytoïne est utilisée comme option de recours, notamment par voie intraveineuse lors des crises aiguës. Le score élevé du modèle pour la tumeur du nerf trijumeau (0.9999) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, non une preuve biologique.

Rien n'indique cependant que la phénytoïne possède une activité antitumorale ni qu'elle traite la tumeur elle-même. Les deux publications retrouvées portent sur le traitement de la névralgie du trijumeau et sur le syndrome de Sturge-Weber, et non sur le néoplasme du nerf trijumeau. La prédiction est donc **peu convaincante** sur le plan mécanistique pour cette indication précise.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Revue | Expert Rev Neurother | Panorama des traitements médicaux et chirurgicaux de la névralgie du trijumeau ; cause probable : compression vasculaire de la racine du nerf. Ne concerne pas le néoplasme. |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Série de cas | An Esp Pediatr | Expérience de 14 cas de syndrome de Sturge-Weber (caractéristiques cliniques, évolution, réponse thérapeutique). Ne concerne pas le néoplasme. |

Aucune de ces publications ne soutient directement l'indication prédite.

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62436200 | DILANTIN 250 mg/5 ml, solution injectable | Solution injectable | ESTEVE PHARMACEUTICALS | Active |
| 66303560 | DI-HYDAN 100 mg, comprimé sécable | Comprimé sécable | EFISCIENS (MALTE) | Active |
| 63715217 | DIPHANTE 100 mg, comprimé quadrisécable | Comprimé quadrisécable | KELA PHARMA (BELGIQUE) | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

La plupart des AMM sont valides (statut des AMM : voir l'Aperçu rapide) : la phénytoïne est commercialisée dans ce pays.

<!-- review:begin fr-lic-20261124-phenytoin-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « Les 2 AMM sur 2 sont valides : » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-phenytoin-1 -->

---

<!-- review:begin fr-lsmpc-20261225-phenytoin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de DILANTIN 250 mg/5 ml, solution injectable (code CIS 62436200), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> 1) en neurologie
> Traitement de l'état de mal épileptique de l'adulte et de l'enfant, en monothérapie ou en association.
> Prévention des crises d'épilepsie de la phase aiguë après intervention neurochirurgicale ou chez des traumatisés crâniens graves quand l'administration orale de la phénytoïne est impossible.

Source : [DILANTIN 250 mg/5 ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62436200/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 62436200 ; date d'AMM : 1997-07-09 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-phenytoin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : syndrome du QT long (y compris familial) et torsades de pointes ; insuffisance hépatique, maladie hépatique, coma et encéphalopathie hépatiques ; maladie rénale ; porphyries ; thrombopénie, neutropénie, agranulocytose ; diabète, hyperglycémie, acidocétose diabétique ; lupus érythémateux systémique ; hypotension ; troubles anxieux et dysthymiques ; abus ou dépendance à des substances ; syndromes d'apnée du sommeil et d'hypoventilation centrale congénitale (dont syndrome de Haddad).
- **Interactions médicamenteuses** : 390 interactions recensées. Parmi les principales, de niveau modéré : acarbose, famotidine, ranitidine, doxycycline, hydrocortisone, dexaméthasone, bétaméthasone, triamcinolone, métformine, pioglitazone, alogliptine, albiglutide, bupropion, aprépitant, morphine, oméprazole, métronidazole, cholécalciférol, calcifédiol. L'interaction avec l'acide acétylsalicylique est de niveau mineur.

Pour les mises en garde et contre-indications officielles, veuillez consulter la notice : ces informations n'ont pas pu être extraites pour ce rapport.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction repose uniquement sur le modèle (L5), sans essai clinique ni publication spécifique, et semble résulter de la proximité avec la névralgie du trijumeau plutôt que d'un effet sur la tumeur.
- Le profil de sécurité est lourd (nombreuses contre-indications et interactions).

<!-- review:begin fr-lic-20261106-phenytoin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les AMM françaises sont toutes annulées et le profil de sécurité est lourd (nombreuses contre-indications et interactions). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-phenytoin-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Des données mécanistiques ou précliniques montrant une activité antitumorale de la phénytoïne sur les tumeurs du nerf trijumeau.
- Les données du mécanisme d'action détaillé (DrugBank) et la notice officielle (ANSM) pour l'analyse de sécurité.
- Une recherche bibliographique ciblée sur les néoplasmes du nerf trijumeau.

**Autres pistes issues des prédictions :** la **névralgie du trijumeau** (0.9997, niveau L3, question de recherche) est la piste la mieux étayée, avec des revues, une recommandation européenne et des études rétrospectives de phénytoïne intraveineuse comme traitement de recours ; elle reste toutefois proche de l'indication neurologique existante et sans essai de phase 3 confirmé. Le déficit en bêta-cétothiolase (0.9995) n'a aucun lien mécanistique crédible et correspond probablement à un artefact du modèle.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « es AMM françaises sont toutes annulées et l » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de DILANTIN 250 mg/5 ml, solution injectable est citée | Section sourcée ajoutée | [DILANTIN 250 mg/5 ml, solution injectable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/62436200/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

