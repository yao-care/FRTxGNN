---
layout: default
title: Salmeterol
parent: Prédiction du modèle uniquement (L5)
nav_order: 692
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "salmeterol"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "atopic eczema"]
description: "Salmeterol : nouvelle indication prédite, Malformation respiratoire (respiratory malformation) (niveau de preuve L5). En France, AMM dans la BDPM : au moins 20"
---

# Salmeterol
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

## Salmeterol: Malformation respiratoire (respiratory malformation)
{: .text-alpha }

## Résumé en Une Phrase

Le salmétérol est un bêta-2-agoniste inhalé de longue durée d'action, utilisé comme bronchodilatateur.
Le modèle TxGNN prédit qu'il pourrait être utile pour la **malformation respiratoire (respiratory malformation)**.
Cette piste repose sur **2 essais cliniques** et quelques publications, mais aucune de ces études ne porte directement sur cette maladie.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Malformation respiratoire (respiratory malformation) |
| Score de Prédiction TxGNN | 0.9991 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Salmeterol (traduction non officielle) : « Le salmétérol est un LABA sélectif. Des études in vitro montrent que le salmétérol est au moins 50 fois plus sélectif pour les adrénorécepteurs bêta 2 que le salbutamol. Bien que les adrénorécepteurs bêta 2 soient les récepteurs adrénergiques prédominants dans le muscle lisse bronchique et que les adrénorécepteurs bêta 1 soient les récepteurs prédominants dans le cœur, il existe également des adrénorécepteurs bêta 2 dans le cœur humain, représentant 10 % à 50 % de l’ensemble des adrénorécepteurs bêta. » Texte original en anglais : "Salmeterol is a selective LABA. In vitro studies show salmeterol to be at least 50 times more selective for beta 2 -adrenoceptors than albuterol. Although beta 2 -adrenoceptors are the predominant adrenergic receptors in bronchial smooth muscle and beta 1 -adrenoceptors are the predominant receptors in the heart, there are also beta 2 -adrenoceptors in the human heart comprising 10% to 50% of the total beta-adrenoceptors." ([DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4), version du 2022-10-10 ; consulté le 2026-11-19). D'après ce que l'on sait de cette classe, le salmétérol stimule les récepteurs bêta-2 adrénergiques des voies respiratoires. Il provoque ainsi une bronchodilatation prolongée et peut favoriser le dégagement mucociliaire.

Le lien avec la malformation respiratoire reste hypothétique. Un bénéfice ne serait plausible que dans les situations où l'obstruction des voies aériennes ou une anomalie ciliaire aggrave la fonction respiratoire, comme la mucoviscidose ou la dyskinésie ciliaire primitive. La « malformation respiratoire » est une catégorie structurelle hétérogène, et aucun mécanisme précis expliquant un bénéfice du salmétérol n'a été démontré.

Le score élevé du modèle (0,9991) est donc un signal à confirmer. Il ne constitue pas une preuve d'efficacité.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00005110](https://clinicaltrials.gov/study/NCT00005110) | Non applicable | Suspendu | Non renseignée | Effet à long terme du salmétérol comparé à l'albutérol ou au placebo dans la mucoviscidose, avec deux inhalations par jour pendant 6 mois. La mucoviscidose n'est pas une malformation structurelle. |
| [NCT01681979](https://clinicaltrials.gov/study/NCT01681979) | Non précisée | Terminé | 1 | Étude sur les issues de grossesse défavorables chez des femmes asthmatiques traitées. Elle ne concerne pas le traitement d'une malformation respiratoire. |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [34902004](https://pubmed.ncbi.nlm.nih.gov/34902004/) | 2022 | ECR | JAMA Pediatrics | Corticoïdes inhalés seuls ou associés à un bêta-2-agoniste de longue durée d'action chez des enfants nés prématurés avec une fonction pulmonaire réduite. Cette étude est proche du sujet, mais ne porte pas sur les malformations respiratoires. |
| [20703071](https://pubmed.ncbi.nlm.nih.gov/20703071/) | 2010 | Rapport de cas | Arerugi | Cas d'une jeune fille atteinte de dyskinésie ciliaire primitive, longtemps traitée à tort comme un asthme. Le salmétérol n'est pas étudié. |

## Informations de Marché en France

Le salmétérol est commercialisé en France. La liste des AMM compilées peut être partielle ; leur statut à jour figure dans l'Aperçu rapide et dans le tableau ci-dessous. Aucun texte d'indication n'est enregistré dans les données locales.

<!-- review:begin fr-lic-20261201s-salmeterol-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les AMM compilées sont toutes valides, mais la liste peut être partielle. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-salmeterol-1 -->

<!-- review:begin fr-lic-20261201p-salmeterol-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les AMM du salmétérol seul sont les suivantes. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-salmeterol-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69163238 | SEREVENT DISKUS 50 microgrammes/dose, poudre pour inhalation | Poudre pour inhalation | GLAXOSMITHKLINE | Active |
| 67274478 | SEREVENT 25 microgrammes/dose, suspension pour inhalation en flacon pressurisé | Suspension pour inhalation | GLAXOSMITHKLINE | Active |
| 60781984 | PROPIONATE DE FLUTICASONE/SALMETEROL ARROW AIRMASTER 250 microgrammes/ 50 microgrammes/do… | Poudre pour inhalation | ARROW GENERIQUES | Active |
| 69376535 | PROPIONATE DE FLUTICASONE/SALMETEROL SANDOZ 125 microgrammes/ 25 microgrammes/dose, suspe… | Suspension pour inhalation | SANDOZ | Active |
| 65420621 | PROPIONATE DE FLUTICASONE/SALMETEROL BGR 125 microgrammes/25 microgrammes/dose, suspensio… | Suspension pour inhalation | BIOGARAN | Active |
| 69518205 | PROPIONATE DE FLUTICASONE/SALMETEROL EG AIRMASTER 100 microgrammes/50 microgrammes/dose,… | Poudre pour inhalation | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 61622974 | PROPIONATE DE FLUTICASONE/SALMETEROL TEVA RESPIHALER 500 microgrammes/50 microgrammes/dos… | Poudre pour inhalation | TEVA (PAYS-BAS) | Active |
| 62811974 | PROPIONATE DE FLUTICASONE/SALMETEROL ZENTIVA 125 microgrammes/25 microgrammes/dose, suspe… | Suspension pour inhalation | ZENTIVA FRANCE | Active |
| 64541342 | PROPIONATE DE FLUTICASONE/SALMETEROL VIATRIS 250 microgrammes/50 microgrammes/dose, poudr… | Poudre pour inhalation | VIATRIS SANTE | Active |
| 68513632 | PROPIONATE DE FLUTICASONE/SALMETEROL TEVA 125 microgrammes/25 microgrammes/dose, suspensi… | Suspension pour inhalation | TEVA (PAYS-BAS) | Active |
| 62347260 | PROPIONATE DE FLUTICASONE/SALMETEROL BIOGARAN AIRMASTER 250 microgrammes/ 50 microgrammes… | Poudre pour inhalation | BIOGARAN | Active |
| 61388471 | PROPIONATE DE FLUTICASONE/SALMETEROL SANDOZ 250 microgrammes/ 25 microgrammes/dose, suspe… | Suspension pour inhalation | SANDOZ | Active |
| 67419742 | PROPIONATE DE FLUTICASONE/SALMETEROL ZENTIVA 50 microgrammes/25 microgrammes/dose, suspen… | Suspension pour inhalation | ZENTIVA FRANCE | Active |
| 64956064 | SERETIDE 50 microgrammes/25 microgrammes/dose, suspension pour inhalation en flacon press… | Suspension pour inhalation | DIFARMED (ESPAGNE) | Active |
| 67546191 | SERETIDE DISKUS 100 microgrammes/50 microgrammes/dose, poudre pour inhalation en récipien… | Poudre pour inhalation | GLAXOSMITHKLINE | Active |
| 61041232 | PROPIONATE DE FLUTICASONE/SALMETEROL ZENTIVA 250 microgrammes/50 microgrammes/dose, poudr… | Poudre pour inhalation | ZENTIVA FRANCE | Active |
| 69505268 | SERETIDE 125 microgrammes/25 microgrammes/dose, suspension pour inhalation en flacon pres… | Suspension pour inhalation | GLAXOSMITHKLINE | Active |
| 62788696 | PROPIONATE DE FLUTICASONE/SALMETEROL EG AIRMASTER 500 microgrammes/50 microgrammes/dose,… | Poudre pour inhalation | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66796758 | PROPIONATE DE FLUTICASONE/SALMETEROL BIOGARAN AIRMASTER 500 microgrammes/ 50 microgrammes… | Poudre pour inhalation | BIOGARAN | Active |
| 64587838 | SERETIDE 50 microgrammes/25 microgrammes/dose, suspension pour inhalation en flacon press… | Suspension pour inhalation | GLAXOSMITHKLINE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

Le tableau comprend aussi des associations fluticasone/salmétérol ; leurs AMM ne décrivent pas l'usage du salmétérol seul.

<!-- review:begin fr-lic-20261201p-salmeterol-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les autres AMM concernent des associations fluticasone/salmétérol. Elles ne décrivent pas le statut du salmétérol seul et ne sont pas détaillées ici. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201p-salmeterol-2 -->

<!-- review:begin fr-lsmpc-20261225-salmeterol-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SEREVENT 25 microgrammes/dose, suspension pour inhalation en flacon pressurisé (code CIS 67274478), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> · Traitement symptomatique continu de l'asthme :
> - chez des patients nécessitant des prises quotidiennes de bêta-2 agonistes à action rapide et de courte durée ;
> - et/ou en cas de symptômes nocturnes ;

Source : [SEREVENT 25 microgrammes/dose, suspension pour inhalation en flacon pressurisé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67274478/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 67274478 ; date d'AMM : 1991-12-30 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-salmeterol-1 -->

## Considérations de Sécurité

Aucune mise en garde ni contre-indication issue de la notice n'est disponible dans les données compilées. Veuillez consulter la notice pour ces informations.

**Interactions médicamenteuses** : 600 interactions sont recensées. Parmi les principales :
- **Majeure** : clarithromycine.
- **Modérées** : épinéphrine, famotidine, isométheptène, diéthylpropion, dolasétron. Les antidiabétiques acarbose, alogliptine, canagliflozine, chlorpropamide, dapagliflozine, empagliflozine, albiglutide et dulaglutide sont aussi concernés.
- **Mineures** : corticoïdes tels que l'hydrocortisone, la triamcinolone, la dexaméthasone, la bétaméthasone, la budésonide et le dipropionate de béclométasone.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
Aucune étude citée ne porte directement sur la malformation respiratoire, ce qui place la prédiction au niveau de preuve L5. Le mécanisme est incertain, et les seuls essais associés concernent d'autres situations : mucoviscidose et asthme pendant la grossesse.

**Pour avancer, les éléments suivants sont nécessaires :**
- Des données détaillées sur le mécanisme d'action du salmétérol.
- Une définition précise du type de malformation respiratoire visé, avec une justification physiopathologique.
- Des études précliniques ou cliniques portant directement sur cette population.
- Les mises en garde et contre-indications de la notice ANSM pour évaluer la sécurité.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4) |
| 2026-12-01 | « toutes valides » → renvoi au tableau | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « les AMM du salmétérol seul sont les suivantes » supprimé | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « associations non détaillées ici » → le tableau les comprend | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SEREVENT 25 microgrammes/dose, suspension pour inhalation en flacon pressurisé est citée | Section sourcée ajoutée | [SEREVENT 25 microgrammes/dose, suspension pour inhalation en flacon pressurisé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67274478/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

