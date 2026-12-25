---
layout: default
title: Mianserin
parent: Prédiction du modèle uniquement (L5)
nav_order: 496
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "mianserin"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "Ohdo syndrome and variants", "neurotic disorder"]
description: "Mianserin : nouvelle indication prédite, Torticolis paroxystique bénin du nourrisson (benign paroxysmal torticollis of infancy) (niveau de preuve L5). Indication d'origine : Non renseignée dans les d…"
---

# Mianserin
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **4** 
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

## Mianserin: Torticolis paroxystique bénin du nourrisson (benign paroxysmal torticollis of infancy)
{: .text-alpha }

## Résumé en Une Phrase

La mianserine est un antidépresseur tétracyclique, initialement utilisé pour le traitement de la dépression (unipolaire, endogène, trouble dépressif majeur) et des troubles anxieux.
Le modèle TxGNN prédit qu'elle pourrait être efficace pour le **torticolis paroxystique bénin du nourrisson**, mais cette prédiction repose **uniquement sur le modèle** : **aucun essai clinique** et **aucune publication** ne la soutiennent.
Pour des indications voisines de l'indication d'origine (dysthymie, mélancolie, dépression névrotique), la littérature disponible est plus fournie, mais reste surtout indirecte.

---

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Torticolis paroxystique bénin du nourrisson (benign paroxysmal torticollis of infancy) |
| Score de Prédiction TxGNN | 0.9949 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 20) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Hold |

---

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles. Sur la base des informations pharmacologiques compilées, la mianserine se lie à plusieurs récepteurs sérotoninergiques (5-HT1B, 5-HT2A, 5-HT2B, 5-HT2C, 5-HT6, 5-HT7), aux récepteurs adrénergiques α1 (A, B, D), au récepteur LPA1 et au transporteur de la noradrénaline (NET). Elle agit donc sur les systèmes sérotoninergique et noradrénergique.

Le torticolis paroxystique bénin du nourrisson est un trouble pédiatrique de type canalopathie (souvent lié au gène CACNA1A), apparenté au spectre des migraines. Le lien avec l'action de la mianserine sur ces récepteurs reste **spéculatif** : aucune donnée ne le documente.

<!-- review:begin fr-lic-20261106-mianserin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Le lien avec l'action de la mianserine sur ces récepteurs reste **spéculatif** : aucune donnée ne le documente. De plus, la mianserine n'est plus commercialisée en France sous la forme recensée et aucune donnée de sécurité n'est disponible chez le nourrisson. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-mianserin-1 -->

Il faut donc considérer cette prédiction comme une hypothèse issue du modèle TxGNN (deep learning), dont le score peut refléter des similarités apprises par le modèle entre maladies apparentées, et non une preuve biologique. D'autres prédictions du même modèle sont nettement plus plausibles, car proches de l'indication d'origine :
- **Trouble névrotique** (0.9902, L3) : études comparatives propres à la mianserine (vs imipramine, vs clomipramine), mais anciennes et de petite taille.
- **Agoraphobie** (0.9940, L4) : une seule publication, portant sur les IMAO-A réversibles, donc très indirecte.
- **Syndrome d'Ohdo et variants** (0.9923, L5) : aucun lien mécanistique visible.

---

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

---

## Preuves de la Littérature

Aucune littérature associée disponible actuellement pour le torticolis paroxystique bénin du nourrisson.

À titre indicatif, pour les indications voisines, les publications les plus pertinentes sont :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [21527126](https://pubmed.ncbi.nlm.nih.gov/21527126/) | 2011 | Méta-analyse d'ECR | J Clin Psychiatry | Efficacité des antidépresseurs dans la dysthymie (analyse de classe, sans résultat propre à la mianserine) |
| [7710969](https://pubmed.ncbi.nlm.nih.gov/7710969/) | 1994 | Étude comparative | Rom J Neurol Psychiatry | Mianserine vs imipramine dans les troubles dépressifs mineurs (129 patients) |
| [7032887](https://pubmed.ncbi.nlm.nih.gov/7032887/) | 1981 | Analyse d'études contrôlées | L'Encéphale | Mianserine vs clomipramine : pas de différence significative d'efficacité ; début d'action plus précoce dans la dépression endogène |
| [6824555](https://pubmed.ncbi.nlm.nih.gov/6824555/) | 1983 | Essai comparatif en double aveugle | Br J Clin Pharmacol | Mianserine vs doxépine dans la dépression avec anxiété : amélioration substantielle avec les deux, sans différence constante |
| [2864794](https://pubmed.ncbi.nlm.nih.gov/2864794/) | 1985 | Essai multicentrique en double aveugle | Acta Psychiatr Scand Suppl | Mianserine vs nomifensine chez 61 patients déprimés |
| [29530157](https://pubmed.ncbi.nlm.nih.gov/29530157/) | 2016 | Revue systématique / méta-analyse | J Prim Health Care | Antidépresseurs dans la dépression en soins primaires |
| [38379028](https://pubmed.ncbi.nlm.nih.gov/38379028/) | 2024 | Analyse comparative | Acta Psychiatr Scand | Réponses comparées à 17 antidépresseurs dans le trouble dépressif majeur |
| [6805758](https://pubmed.ncbi.nlm.nih.gov/6805758/) | 1982 | Rapport de cas | Br Med J | Agranulocytose induite par la mianserine |

---

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61179297 | MIANSERINE VIATRIS 10 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 60854845 | MIANSERINE ARROW 30 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ARROW GENERIQUES | Active |
| 61207871 | MIANSERINE SANDOZ 30 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 61290963 | MIANSERINE ZENTIVA 60 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZENTIVA FRANCE | Active |
| 61668199 | MIANSERINE TEVA 30 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | TEVA SANTE | Active |
| 62667488 | MIANSERINE ARROW 10 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 62766454 | MIANSERINE ARROW 60 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ARROW GENERIQUES | Active |
| 63211473 | MIANSERINE BIOGARAN 30 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 63896696 | MIANSERINE EG 30 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 64930226 | MIANSERINE SANDOZ 60 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 65168309 | MIANSERINE TEVA 60 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | TEVA SANTE | Active |
| 65525152 | MIANSERINE VIATRIS 30 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS SANTE | Active |
| 66268344 | MIANSERINE EG 10 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 66556019 | MIANSERINE CRISTERS 60 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | CRISTERS | Active |
| 66711708 | MIANSERINE CRISTERS 10 mg, comprimé pelliculé | Comprimé pelliculé | CRISTERS | Active |
| 67450809 | MIANSERINE ZENTIVA 30 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZENTIVA FRANCE | Active |
| 67579330 | MIANSERINE CRISTERS 30 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | CRISTERS | Active |
| 67788604 | MIANSERINE TEVA 10 mg, comprimé pelliculé | Comprimé pelliculé | TEVA SANTE | Active |
| 68313699 | MIANSERINE VIATRIS 60 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | VIATRIS SANTE | Active |
| 68494783 | MIANSERINE BIOGARAN 10 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

---

<!-- review:begin fr-lsmpc-20261225-mianserin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de MIANSERINE ARROW 30 mg, comprimé pelliculé sécable (code CIS 60854845), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Episodes dépressifs majeurs (c’est-à-dire caractérisés).

Source : [MIANSERINE ARROW 30 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60854845/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60854845 ; date d'AMM : 2002-01-08 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-mianserin-1 -->

## Considérations de Sécurité

- **Interactions et pharmacologie** : l'interrogation a porté sur 11 entrées, qui sont des cibles pharmacologiques (récepteurs 5-HT, récepteurs α1-adrénergiques, LPA1, NET) et non des interactions médicamenteuses cliniques classées. Elles ne permettent pas d'établir de niveau de risque.
- **Signal de sécurité issu de la littérature** : un rapport de cas d'agranulocytose induite par la mianserine (PMID 6805758) est présent. Une surveillance hématologique est donc à considérer.
- **Population pédiatrique** : aucune donnée de sécurité chez le nourrisson n'est disponible.

Pour les mises en garde et contre-indications, veuillez consulter la notice.

---

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Les indications voisines (dysthymie, mélancolie, dépression névrotique) relèvent plutôt d'une extension de l'indication d'origine que d'un véritable repositionnement ; elles pourraient faire l'objet de questions de recherche (niveau L3-L4), mais avec des preuves indirectes ou anciennes.

<!-- review:begin fr-lic-20261106-mianserin-2 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « **Justification :** / La prédiction pour le torticolis paroxystique bénin du nourrisson repose uniquement sur le score du modèle (niveau L5), sans essai ni publication, avec un lien mécanistique spéculatif, une population nourrisson sans données de sécurité et une AMM annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-mianserin-2 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer le texte de la notice (mises en garde, contre-indications) auprès de l'ANSM : ce point est bloquant pour tout dépistage de sécurité.
- Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank).
- Pour le torticolis du nourrisson : établir un lien mécanistique documenté (par exemple avec CACNA1A et la physiopathologie migraineuse) et disposer de données de sécurité pédiatriques avant toute évaluation.
- Pour les indications dépressives voisines : rechercher des essais contrôlés spécifiques à la mianserine, plus récents que les études actuelles.

<!-- review:begin fr-lic-20261106-mianserin-3 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Obtenir les données détaillées sur le mécanisme d'action (par exemple via DrugBank). / Vérifier les raisons de l'annulation de l'AMM et le statut de commercialisation actuel. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-mianserin-3 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits.

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « De plus, la mianserine n'est plus commercialisée en France sous la forme recensée et aucune donnée de sécurité n'est disponible chez le nour » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « La prédiction pour le torticolis paroxystique bénin du nourrisson repose uniquement sur le score du modèle (niveau L5), sans essai ni public » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-06 | Supprimé : « Vérifier les raisons de l'annulation de l'AMM et le statut de commercialisation actuel » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de MIANSERINE ARROW 30 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [MIANSERINE ARROW 30 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60854845/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

