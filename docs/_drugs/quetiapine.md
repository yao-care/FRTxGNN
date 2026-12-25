---
layout: default
title: Quetiapine
parent: Prédiction du modèle uniquement (L5)
nav_order: 642
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Quetiapine : nouvelle indication prédite, Dystrophie rétinienne avec ou sans anomalies extra-oculaires (niveau de preuve L5). Indication d'origine : Troubles bipolaires, trouble affectif majeur, mani…"
monitor_inn: "quetiapine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "hydranencephaly (disease)", "distal 17p13.3 microdeletion syndrome", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "trichotillomania", "syndromic myopia", "myopia 26, X-linked, female-limited"]
---

# Quetiapine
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

## Quétiapine : Des troubles bipolaires et de la schizophrénie à la dystrophie rétinienne avec ou sans anomalies extraoculaires
{: .text-alpha }

## Résumé en Une Phrase

La quétiapine est un antipsychotique atypique, initialement utilisé pour traiter les troubles bipolaires (y compris les épisodes maniaques) et la schizophrénie.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **dystrophie rétinienne avec ou sans anomalies extra-oculaires**, mais **aucun essai clinique et aucune publication** ne soutiennent actuellement cette prédiction, qui reste purement computationnelle.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Troubles bipolaires, trouble affectif majeur, manie bipolaire, schizophrénie (selon la base de connaissances TxGNN ; le texte d'indication des AMM n'est pas renseigné) |
| Nouvelle Indication Prédite | Dystrophie rétinienne avec ou sans anomalies extra-oculaires |
| Score de Prédiction TxGNN | 0,9957 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 18) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Quetiapine (traduction non officielle) : « Le mécanisme d'action de la quétiapine dans les indications mentionnées n'est pas clairement établi. Cependant, l'efficacité de la quétiapine dans ces indications pourrait s'expliquer par une combinaison d'antagonisme des récepteurs dopaminergiques de type 2 (D 2 ) et sérotoninergiques de type 2A (5HT 2A ). » Texte original en anglais : "The mechanism of action of quetiapine in the listed indications is unclear. However, the efficacy of quetiapine in these indications could be mediated through a combination of dopamine type 2 (D 2 ) and serotonin type 2A (5HT 2A ) antagonism." ([DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933), version du 2026-10-08 ; consulté le 2026-11-19). Sur la base des informations connues, la quétiapine appartient à la classe des antipsychotiques atypiques. Son efficacité dans la schizophrénie et les troubles bipolaires repose sur un antagonisme des récepteurs sérotoninergiques 5-HT2A, dopaminergiques D2 et histaminiques H1.

Ce profil pharmacologique n'a aucun lien reconnu avec les causes génétiques des dégénérescences rétiniennes héréditaires. Le score élevé (0,9957) provient du modèle TxGNN (apprentissage profond) et peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. La similarité avec l'indication originale n'a pas pu être évaluée.

**À noter :** parmi les dix indications prédites, seule la **trichotillomanie** (rang 8, score 0,9938) s'appuie sur de la littérature. Il s'agit uniquement de rapports de cas et de revues (niveau L4), mais elle est plausible sur le plan mécanistique, car la dysrégulation dopaminergique et sérotoninergique est impliquée dans les comportements compulsifs. Elle mériterait une évaluation distincte.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement.

---

## Informations de Marché en France

Les AMM recensées figurent dans le tableau ci-dessous (les AMM du tableau sont toutes en comprimé à libération prolongée ; le texte d'indication n'est pas renseigné).

<!-- review:begin fr-lic-20261106-quetiapine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 20 AMM recensées sont annulées. Les cinq premières sont listées ci-dessous (toutes en comprimé à libération prolongée, sans texte d'indication renseigné). » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Le tableau des AMM de cette page est désormais généré à partir des données BDPM ; la mention du nombre d'AMM affichées dans l'ancien tableau et les nombres d'AMM écrits en dur sont retirés (voir l'Aperçu rapide et le tableau). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-quetiapine-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67357301 | QUETIAPINE VIATRIS LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | VIATRIS SANTE | Active |
| 68967396 | QUETIAPINE SANDOZ LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | SANDOZ | Active |
| 67701122 | QUETIAPINE KRKA LP 50 mg, comprimé à libération prolongée | Comprimé à libération prolongée | KRKA (SLOVENIE) | Active |
| 62650834 | QUETIAPINE ACCORD HEALTHCARE LP 300 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ACCORD HEALTHCARE FRANCE | Active |
| 62895812 | QUETIAPINE ZENTIVA LP 300 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ZENTIVA FRANCE | Active |
| 62181041 | XEROQUEL LP 300 mg, comprimé à libération prolongée | Comprimé à libération prolongée | BB FARMA (ITALIE) | Active |
| 66086110 | QUETIAPINE ARROW LP 300 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ARROW GENERIQUES | Active |
| 60490893 | QUETIAPINE EG LP 50 mg, comprimé à libération prolongée | Comprimé à libération prolongée | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 68541172 | QUETIAPINE ZENTIVA LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ZENTIVA FRANCE | Active |
| 60649235 | QUETIAPINE CRISTERS LP 300 mg, comprimé à libération prolongée | Comprimé à libération prolongée | CRISTERS | Active |
| 65983662 | QUETIAPINE TEVA LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | TEVA SANTE | Active |
| 69054687 | QUETIAPINE VIATRIS LP 50 mg, comprimé à libération prolongée | Comprimé à libération prolongée | VIATRIS SANTE | Active |
| 61489673 | XEROQUEL LP 50 mg, comprimé à libération prolongée | Comprimé à libération prolongée | BB FARMA (ITALIE) | Active |
| 65820455 | QUETIAPINE BIOGARAN LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | BIOGARAN | Active |
| 64296341 | XEROQUEL LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 63373571 | QUETIAPINE ARROW LAB LP 300 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ARROW GENERIQUES | Active |
| 69612658 | QUETIAPINE KRKA LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | KRKA (SLOVENIE) | Active |
| 68436082 | QUETIAPINE ARROW LAB LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | ARROW GENERIQUES | Active |
| 67567399 | QUETIAPINE SUN LP 300 mg, comprimé à libération prolongée | Comprimé à libération prolongée | SUN PHARMA FRANCE | Archivée |
| 62137575 | QUETIAPINE SUN LP 400 mg, comprimé à libération prolongée | Comprimé à libération prolongée | SUN PHARMA FRANCE | Archivée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-quetiapine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de QUETIAPINE EG LP 50 mg, comprimé à libération prolongée (code CIS 60490893), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> QUETIAPINE EG LP est indiqué dans :
> · le traitement de la schizophrénie ;
> · le traitement des troubles bipolaires :
> o dans le traitement des épisodes maniaques modérés à sévères dans les troubles bipolaires ;

Source : [QUETIAPINE EG LP 50 mg, comprimé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60490893/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60490893 ; date d'AMM : 2015-12-18 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-quetiapine-1 -->

## Considérations de Sécurité

Les mises en garde et contre-indications issues de la notice ANSM ne sont pas disponibles. Veuillez consulter la notice pour ces informations.

- **Contre-indications (base de connaissances TxGNN/PrimeKG, hors texte de la notice)** : les maladies associées à la quétiapine comprennent :
  - **Cardiovasculaire** : hypertension, hypotension orthostatique, syndrome de tachycardie orthostatique posturale, atrophie multisystématisée, syndrome du QT long (y compris familial), torsades de pointes, infarctus du myocarde
  - **Neurologique** : épilepsie, maladies des noyaux gris centraux, dystonie focale de la main, blépharospasme
  - **Métabolique et endocrinien** : diabète, acidocétose diabétique, hyperglycémie, hypothyroïdie (y compris myxœdème et forme congénitale), carence en potassium, hyperlipidémie (y compris familiale), hypertriglycéridémie, obésité (y compris monogénique)
  - **Hématologique** : neutropénie, agranulocytose
  - **Autres** : maladies hépatiques, maladies de la vésicule biliaire, carcinome mammaire féminin
- **Interactions médicamenteuses** : 356 interactions sont recensées. Parmi celles listées, deux sont de niveau **majeur** : le **bupropion** et la **morphine**. Les autres sont de niveau modéré, notamment :
  - **Antidiabétiques** : acarbose, metformine, pioglitazone, alogliptine, albiglutide, canagliflozine, chlorpropamide
  - **Anticholinergiques** : atropine, hyoscyamine, glycopyrronium, clidinium
  - **Autres** : famotidine, épinéphrine, lopéramide, aprépitant, dexaméthasone, lorcasérine, bisacodyl

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction pour la dystrophie rétinienne repose uniquement sur le modèle (niveau L5), sans essai clinique, sans publication ni lien mécanistique plausible. Le profil de sécurité de la quétiapine (effets métaboliques, allongement du QT, nombreuses interactions) n'est pas justifié par un bénéfice attendu.

<!-- review:begin fr-lic-20261201s-quetiapine-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Le médicament est commercialisé en France, avec 20 AMM valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-quetiapine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Des données sur le mécanisme d'action (DrugBank) et un lien biologique plausible avec les dystrophies rétiniennes
- Des données de sécurité issues de la notice ANSM (mises en garde, contre-indications)
- Des études précliniques (modèles de dégénérescence rétinienne) avant toute étude clinique
- Une clarification du statut réglementaire en France
- Une évaluation séparée de la **trichotillomanie**, seule indication prédite disposant de littérature, qui nécessiterait au minimum un essai pilote ou contrôlé

<!-- review:begin fr-lic-20261106-quetiapine-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Une clarification du statut réglementaire en France (annulation de toutes les AMM) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-quetiapine-2 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 20 AMM recensées sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « (annulation de toutes les AMM) » | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933) |
| 2026-12-01 | phrase « 20 AMM valides » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de QUETIAPINE EG LP 50 mg, comprimé à libération prolongée est citée | Section sourcée ajoutée | [QUETIAPINE EG LP 50 mg, comprimé à libération prolongée — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60490893/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

