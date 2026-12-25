---
layout: default
title: Prednisolone
parent: Preuves élevées (L1-L2)
nav_order: 625
evidence_level: L2
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "PREDNISOLONE"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
description: "Prednisolone : nouvelle indication prédite, Pelade (alopecia areata) (niveau de preuve L2). En France, AMM dans la BDPM : au moins 20"
---

# Prednisolone
{: .fs-9 }

Niveau de preuve: **L2** | Indications prédites: **9** 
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

## Prednisolone: Pelade (alopecia areata)
{: .text-alpha }

## Résumé en Une Phrase

La prednisolone est un glucocorticoïde initialement utilisé pour traiter des maladies auto-immunes et inflammatoires (maladie de Crohn, insuffisance surrénalienne, leucémie lymphoblastique aiguë, entre autres).
Le modèle TxGNN prédit qu'elle pourrait être efficace pour la **pelade (alopecia areata)**.
Aucun essai clinique n'est enregistré, mais **20 publications** soutiennent actuellement cette direction, dont un essai randomisé contrôlé contre placebo, une méta-analyse en réseau et des revues systématiques.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Pelade (alopecia areata) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L2 |
| Statut de Marché en France | Commercialisé (autorisations valides : au moins 19) |
| Nombre d'AMM | au moins 20 |
| Décision Recommandée | Proceed with Guardrails |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Prednisolone (traduction non officielle) : « La prednisolone est un médicament stéroïde corticosurrénalien de synthèse doté de propriétés principalement glucocorticoïdes. Certaines de ces propriétés reproduisent les actions physiologiques des glucocorticostéroïdes endogènes, mais d'autres ne reflètent pas nécessairement l'une quelconque des fonctions normales des hormones surrénaliennes ; elles ne sont observées qu'après l'administration de fortes doses thérapeutiques du médicament. » Texte original en anglais : "Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug." ([DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1), version du 2025-06-03 ; consulté le 2026-11-19). Sur la base des informations connues, la prednisolone est un glucocorticoïde de synthèse. Son efficacité dans plusieurs maladies auto-immunes et inflammatoires est établie, et sur le plan mécanistique elle pourrait être applicable à la pelade.

La pelade est une maladie auto-immune où les lymphocytes T attaquent les follicules pileux, avec effondrement du privilège immun folliculaire. La prednisolone freine l'activation des lymphocytes T et la signalisation des cytokines pro-inflammatoires, ce qui correspond au mécanisme de la maladie et aux indications auto-immunes existantes du médicament. Une étude de la littérature suggère aussi une baisse du TNF-α sous corticothérapie pulsée.

Limites importantes : le bénéfice est souvent non durable à l'arrêt du traitement (rechutes fréquentes), et la toxicité cumulée des corticoïdes limite l'usage prolongé.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [15692475](https://pubmed.ncbi.nlm.nih.gov/15692475/) | 2005 | ECR | J Am Acad Dermatol | Prednisolone orale en pulses contre placebo dans la pelade ; premier essai randomisé contrôlé sur le sujet |
| [37870096](https://pubmed.ncbi.nlm.nih.gov/37870096/) | 2023 | Méta-analyse en réseau | Cochrane Database Syst Rev | Comparaison des traitements de la pelade (immunosuppresseurs, stimulants de la repousse, immunothérapie de contact) |
| [30191561](https://pubmed.ncbi.nlm.nih.gov/30191561/) | 2019 | Revue systématique | Australas J Dermatol | Évaluation des traitements systémiques de la pelade, niveau de preuve variable |
| [37992355](https://pubmed.ncbi.nlm.nih.gov/37992355/) | 2023 | Revue | Dermatol Pract Concept | Efficacité, rechutes et effets indésirables de la corticothérapie en pulses |
| [36461625](https://pubmed.ncbi.nlm.nih.gov/36461625/) | 2023 | Revue | Pediatr Dermatol | Schémas de corticothérapie pulsée chez l'enfant, non standardisés |
| [21572877](https://pubmed.ncbi.nlm.nih.gov/21572877/) | 2009 | Cohorte | Dermato-endocrinology | Pulses de prednisolone à dose moyenne ; efficacité aux stades précoces mais effets indésirables menant à l'arrêt |
| [28140540](https://pubmed.ncbi.nlm.nih.gov/28140540/) | 2017 | Cohorte | J Dtsch Dermatol Ges | Corticothérapie séquentielle forte puis faible dose dans la pelade sévère de l'enfant ; rechute à l'arrêt |
| [26179196](https://pubmed.ncbi.nlm.nih.gov/26179196/) | 2015 | Étude de suivi | Dermatol Ther | Pulses oraux associés à des corticoïdes topiques chez l'enfant, suivi à long terme |
| [30294905](https://pubmed.ncbi.nlm.nih.gov/30294905/) | 2019 | Étude de mécanisme | J Cosmet Dermatol | Modification des taux sériques et tissulaires de TNF-α, mécanisme possible des pulses de corticoïdes |
| [32779249](https://pubmed.ncbi.nlm.nih.gov/32779249/) | 2020 | Étude rétrospective | J Eur Acad Dermatol Venereol | Taux de poursuite de l'azathioprine, du méthotrexate et de la ciclosporine comme épargneurs de corticoïdes (138 patients) |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 62743861 | PREDNISOLONE ZENTIVA 20 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | ZENTIVA FRANCE | Active |
| 69864424 | PREDNISOLONE SANDOZ 20 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | SANDOZ | Active |
| 67537107 | PREDNISOLONE VIATRIS 20 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | VIATRIS SANTE | Active |
| 65569519 | DELIPROCT, suppositoire | Suppositoire | KARO PHARMA (SUEDE) | Active |
| 69345098 | DERINOX, solution pour pulvérisation nasale | Solution pour pulvérisation | DESMA PHARMA | Active |
| 61335351 | PREDNISOLONE ARROW 20 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | ARROW GENERIQUES | Active |
| 61539350 | PREDNISOLONE EG 20 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 62002809 | SOLUPRED 5 mg, comprimé orodispersible | Comprimé orodispersible | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 62597050 | PREDNISOLONE BIOGARAN 20 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | BIOGARAN | Active |
| 63080629 | PREDNISOLONE CRISTERS 20 mg, comprimé orodispersible | Comprimé orodispersible | CRISTERS | Active |
| 63226984 | SOLUPRED 20 mg, comprimé orodispersible | Comprimé orodispersible | CHEPLAPHARM ARZNEIMITTEL (ALLEMAGNE) | Active |
| 64949002 | PREDNISOLONE TEVA 20 mg, comprimé effervescent sécable | Comprimé effervescent(e) sécable | TEVA SANTE | Active |
| 65009278 | PREDNISOLONE ARROW 20 mg, comprimé orodispersible | Comprimé orodispersible | ARROW GENERIQUES | Active |
| 65424299 | PREDNISOLONE EVOLUGEN 20 mg, comprimé orodispersible | Comprimé orodispersible | EVOLUPHARM | Active |
| 65788737 | PREDNISOLONE SANDOZ 20 mg, comprimé orodispersible | Comprimé orodispersible | SANDOZ | Active |
| 66203873 | PREDNISOLONE VIATRIS 20 mg, comprimé orodispersible | Comprimé orodispersible | VIATRIS SANTE | Active |
| 66216486 | PREDNISOLONE BIOGARAN 20 mg, comprimé orodispersible | Comprimé orodispersible | BIOGARAN | Active |
| 66730562 | PREDNISOLONE EG 20 mg, comprimé orodispersible | Comprimé orodispersible | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67411585 | PREDNISOLONE TEVA 20 mg, comprimé orodispersible | Comprimé orodispersible | TEVA SANTE | Active |
| 65398438 | PREDNISOLONE ZENTIVA 20 mg, comprimé orodispersible | Comprimé orodispersible | ZENTIVA FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.
Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-prednisolone-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de PREDNISOLONE ARROW 20 mg, comprimé effervescent sécable (code CIS 61335351), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> AFFECTIONS OU MALADIES :
> · COLLAGENOSES – CONNECTIVITES :
> o poussées évolutives de maladies systémiques, notamment : lupus érythémateux disséminé, vascularite, polymyosite, sarcoïdose viscérale.
> · DERMATOLOGIQUES :
> o dermatoses bulleuses auto-immunes sévères, en particulier pemphigus et pemphigoïde bulleuse ;

Source : [PREDNISOLONE ARROW 20 mg, comprimé effervescent sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61335351/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 61335351 ; date d'AMM : 2002-11-28 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-prednisolone-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (relations médicament-maladie, et non texte de notice) : hypertension, épilepsie, insuffisance cardiaque congestive, hyperglycémie, porphyries, kératite herpétique, rougeole, déficits hypophysaires et hypogonadisme hypogonadotrope, entre autres.
- **Interactions médicamenteuses** (100 interactions recensées, extrait) :
  - Majeure : adalimumab
  - Modérées : ibuprofène, kétorolac, nifédipine, isotrétinoïne, éthinylestradiol, zidovudine, acarbose, acétazolamide, acébutolol, aldesleukine, alemtuzumab, aliskiren
  - Mineures : formotérol, salbutamol
- **Effets indésirables rapportés dans la littérature** : toxicité cumulative des corticoïdes lors d'un usage prolongé, entraînant parfois l'arrêt du traitement.

Les mises en garde et contre-indications issues de la notice ne sont pas disponibles ; veuillez consulter la notice.

## Conclusion et Prochaines Étapes

**Décision : Proceed with Guardrails**

**Justification :**
- Un essai randomisé contre placebo, une méta-analyse en réseau et plusieurs revues soutiennent l'usage des corticoïdes systémiques dans la pelade (niveau L2). Les rechutes à l'arrêt et la toxicité cumulée imposent un encadrement strict.

**Pour avancer, les éléments suivants sont nécessaires :**
- Notice officielle (ANSM) pour les mises en garde et contre-indications, indispensable avant tout dépistage de sécurité
- Données détaillées sur le mécanisme d'action (DrugBank)
- Clarification du statut réglementaire : le médicament est commercialisé en France, avec de nombreuses AMM valides, donc vérifier la disponibilité de présentations valides
- Compatibilité des voies d'administration (orale, topique) pour l'indication visée
- Protocole de surveillance de sécurité (tension, glycémie, croissance chez l'enfant) et stratégie d'épargne cortisonique

<!-- review:begin fr-lic-20261124-prednisolone-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « avec 5 AMM valides sur 5, » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-prednisolone-1 -->

## Autres indications prédites (pour information)

| Maladie prédite | Score TxGNN | Niveau de preuve | Recommandation |
|------|------|------|------|
| Mucinose folliculaire (alopecia mucinosa) | 0,9999 | L5 | Hold |
| Folliculite décalvante de Quinquaud | 0,9998 | L5 | Hold |
| Effluvium télogène | 0,9998 | L5 | Hold |

Le syndrome néphrotique corticosensible présente le niveau de preuve le plus élevé (L1), mais la littérature fournie porte surtout sur les formes corticorésistantes. Cette indication mérite une évaluation distincte.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de PREDNISOLONE ARROW 20 mg, comprimé effervescent sécable est citée | Section sourcée ajoutée | [PREDNISOLONE ARROW 20 mg, comprimé effervescent sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/61335351/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

