---
layout: default
title: Clopidogrel
parent: Prédiction du modèle uniquement (L5)
nav_order: 189
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "CLOPIDOGREL"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "rheumatoid arthritis"]
description: "Clopidogrel : nouvelle indication prédite, Migraine with brainstem aura (niveau de preuve L5). En France, AMM dans la BDPM : 18 (valides : 16)"
---

# Clopidogrel
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **7** 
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

## Clopidogrel: Migraine with brainstem aura
{: .text-alpha }

## Résumé en Une Phrase

Le clopidogrel est un antiagrégant plaquettaire, initialement utilisé pour le traitement du **syndrome coronarien aigu**, de l'infarctus du myocarde avec sus-décalage du segment ST et de l'embolie intracrânienne.
Le modèle TxGNN le prédit comme potentiellement efficace pour la **migraine** (la prédiction de rang 1, la migraine avec aura du tronc cérébral, repose sur des preuves indirectes ; la migraine au sens large est la mieux étayée).
Les données compilées pour ce rapport comptent **6 essais cliniques** et **22 publications** pour la migraine, dont plusieurs essais randomisés, mais les bénéfices semblent limités à des sous-populations (foramen ovale perméable, fermeture de communication interauriculaire).

## Aperçu Rapide

Ce rapport retient la **migraine** (« migraine disorder », rang 2 de TxGNN) comme indication principale à évaluer, car c'est la prédiction la mieux documentée. La prédiction de rang 1 (migraine avec aura du tronc cérébral) est un sous-type de cette même pathologie, sans aucun essai enregistré.

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Migraine with brainstem aura |
| Score de Prédiction TxGNN | 0.9944 |
| Niveau de Preuve | L5 (migraine) ; L3 (migraine avec aura du tronc cérébral) |
| Statut de Marché en France | Commercialisé (autorisations valides : 16 sur 18) |
| Nombre d'AMM | 18 (valides : 16) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Mechanism of Action » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Clopidogrel (traduction non officielle) : « Le clopidogrel est un inhibiteur de l'activation et de l'agrégation plaquettaires par la liaison irréversible de son métabolite actif à la classe P2Y 12 des récepteurs de l'ADP sur les plaquettes. » Texte original en anglais : "Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227), version du 2025-05-30 ; consulté le 2026-11-19). Sur la base des informations connues, le clopidogrel est un inhibiteur du récepteur plaquettaire P2Y12, dont l'efficacité dans le syndrome coronarien aigu est établie ; mécanistiquement, il pourrait être applicable à certaines formes de migraine.

L'hypothèse est la suivante : chez les patients porteurs d'un foramen ovale perméable ou d'un shunt droite-gauche, des micro-emboles ou des médiateurs libérés par les plaquettes (par exemple la sérotonine) pourraient déclencher la dépression corticale envahissante à l'origine de l'aura. En réduisant l'activation plaquettaire, le clopidogrel pourrait diminuer ces déclencheurs. Des études précliniques chez la souris suggèrent aussi un rôle des récepteurs P2Y12 dans des modèles de migraine.

Ce lien reste toutefois indirect : l'indication originale est cardiovasculaire et le bénéfice observé concerne surtout la migraine associée à un shunt ou apparue après fermeture septale. Pour le sous-type « avec aura du tronc cérébral », les preuves sont extrapolées de la littérature sur la migraine avec aura en général.

## Preuves d'Essais Cliniques

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT05546320](https://clinicaltrials.gov/study/NCT05546320) | Phase 2 | Terminé | 1000 | Comparaison anticoagulation vs antiagrégant vs traitement antimigraineux dans la migraine avec FOP (COMPETE) |
| [NCT00799045](https://clinicaltrials.gov/study/NCT00799045) | Phase 4 | Terminé | 220 | Clopidogrel ajouté à l'aspirine pour prévenir la migraine après fermeture de CIA (CANOA) |
| [NCT02938182](https://clinicaltrials.gov/study/NCT02938182) | Phase 4 | Inconnu | 50 | Efficacité prophylactique du clopidogrel dans la migraine avec shunt droite-gauche |
| [NCT04946734](https://clinicaltrials.gov/study/NCT04946734) | Phase 3 | Actif, non en recrutement | 440 | Fermeture du FOP vs traitement médical dans la migraine (SPRING) ; indirect pour le clopidogrel |
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | Terminé | 664 | Fermeture du FOP ou anticoagulants vs antiagrégants pour prévenir la récidive d'AVC ; migraine non critère principal |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | Non applicable | Arrêté | 7 | Dispositif d'occlusion septale pour la migraine ; essai sur dispositif, peu informatif |

## Preuves de la Littérature

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [42526943](https://pubmed.ncbi.nlm.nih.gov/42526943/) | 2026 | ECR multicentrique | BMJ | Traitement antithrombotique pour la migraine chez des patients avec FOP |
| [26551304](https://pubmed.ncbi.nlm.nih.gov/26551304/) | 2015 | ECR | JAMA | CANOA : clopidogrel + aspirine vs aspirine seule sur la migraine après fermeture de CIA |
| [32965476](https://pubmed.ncbi.nlm.nih.gov/32965476/) | 2021 | ECR (suivi 1 an) | JAMA Cardiol | CANOA à un an : moins de nouvelles migraines sous clopidogrel pendant 3 mois ; devenir après arrêt évalué |
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | ECR pilote | Cephalalgia | Clopidogrel en prophylaxie de la migraine |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | Revue systématique | Headache | Rôle des antithrombotiques dans la prévention de la migraine |
| [40144614](https://pubmed.ncbi.nlm.nih.gov/40144614/) | 2025 | Revue systématique | Indian J Thorac Cardiovasc Surg | Céphalées de novo après fermeture transcathéter de CIA |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | Cohorte | J Investig Med | Clopidogrel 75 mg/j en complément dans la migraine réfractaire avec FOP |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Revue rétrospective | Neurology | Thiénopyridines chez des migraineux avec FOP |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | Revue rétrospective | Cephalalgia | Clopidogrel en traitement principal chez des migraineux avec shunt droite-gauche |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | Cohorte | Heart | Réduction de la migraine avec aura sous clopidogrel après fermeture de FOP/CIA |

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 61767507 | CLOPIDOGREL KRKA 75 mg, comprimé pelliculé | Comprimé pelliculé | KRKA (SLOVENIE) | Active |
| 63564053 | PLAVIX 75 mg, comprimé pelliculé | Comprimé pelliculé | SANOFI WINTHROP INDUSTRIE | Active |
| 68519902 | CLOPIDOGREL ZENTIVA 75 mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA (REPUBLIQUE TCHEQUE) | Active |
| 60562855 | PLAVIX 300 mg, comprimé pelliculé | Comprimé pelliculé | SANOFI WINTHROP INDUSTRIE | Active |
| 61952274 | DUOPLAVIN 75 mg/75 mg, comprimé pelliculé | Comprimé pelliculé | SANOFI WINTHROP INDUSTRIE | Active |
| 60124999 | CLOPIDOGREL ZF 75 mg, comprimé pelliculé | Comprimé pelliculé | ZYDUS FRANCE | Active |
| 63356668 | CLOPIDOGREL TEVA 75 mg, comprimé pelliculé | Comprimé pelliculé | TEVA (PAYS-BAS) | Active |
| 66324953 | CLOPIDOGREL ARROW 75 mg, comprimé pelliculé | Comprimé pelliculé | ARROW GENERIQUES | Active |
| 67036338 | CLOPIDOGREL SANDOZ 75 mg, comprimé pelliculé | Comprimé pelliculé | SANDOZ | Active |
| 67233727 | CLOPIDOGREL EG LABO 75 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 67971897 | CLOPIDOGREL ACCORD 75 mg, comprimé pelliculé | Comprimé pelliculé | ACCORD HEALTHCARE FRANCE | Active |
| 68437921 | CLOPIDOGREL ALMUS PHARMA 75 mg, comprimé pelliculé | Comprimé pelliculé | ALMUS FRANCE | Active |
| 62103929 | CLOPIDOGREL/ACIDE ACETYLSALICYLIQUE ZENTIVA 75 mg/75mg, comprimé pelliculé | Comprimé pelliculé | ZENTIVA FRANCE | Active |
| 62175120 | CLOPIDOGREL/ACIDE ACETYLSALICYLIQUE EG 75 mg/75 mg, comprimé pelliculé | Comprimé pelliculé | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 63415515 | CLOPIDOGREL/ACIDE ACETYLSALICYLIQUE BIOGARAN 75 mg/75 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Active |
| 65519167 | CLOPIDOGREL/ACIDE ACETYLSALICYLIQUE VIATRIS 75 mg/75 mg, comprimé pelliculé | Comprimé pelliculé | VIATRIS (IRLANDE) | Active |
| 64132502 | CLOPIDOGREL TAW PHARMA 75 mg, comprimé pelliculé | Comprimé pelliculé | TAW PHARMA (IRLANDE) | Abrogée |
| 65534176 | CLOPIDOGREL BGR 75 mg, comprimé pelliculé | Comprimé pelliculé | BIOGARAN | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-clopidogrel-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de CLOPIDOGREL ZF 75 mg, comprimé pelliculé (code CIS 60124999), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> Prévention secondaire des événements athérothrombotiques
> Le clopidogrel est indiqué :
> · chez les patients adultes souffrant d’un infarctus du myocarde (datant de quelques jours à moins de 35 jours), d’un accident vasculaire cérébral ischémique (datant de plus de 7 jours et de moins de 6 mois) ou d’une artériopathie oblitérante des membres inférieurs établie ;
> · chez les patients adultes souffrant d’un syndrome coronaire aigu :

Source : [CLOPIDOGREL ZF 75 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60124999/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60124999 ; date d'AMM : 2012-07-24 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-clopidogrel-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : insuffisance hépatique aiguë, hépatite, trouble de la coagulation, traumatisme, purpura thrombopénique, ulcère gastroduodénal actif, hémorragie intracrânienne.
- **Interactions médicamenteuses** (100 interactions recensées ; principales) :
  - Majeures : oméprazole, ésoméprazole, rabéprazole, répaglinide, pioglitazone, lopéramide.
  - Modérées : acide acétylsalicylique, clarithromycine, cimétidine, morphine, bupropion, lansoprazole, pantoprazole, fenfluramine, dexfenfluramine, éluxadoline, opium, sibutramine.
  - Mineures : dexlansoprazole, glimépiride.
- **Risque hémorragique** : un risque de saignement est soulevé dans les données de la littérature (par ex. hémarthrose, hémorragie intracérébrale avec certains AINS), ce qui limite une recommandation plus ferme.

Les mises en garde de la notice ne sont pas disponibles : veuillez consulter la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Plusieurs essais randomisés (CANOA, essai pilote, COMPETE) suggèrent un bénéfice, mais dans des contextes particuliers (FOP, fermeture septale), avec des résultats mitigés et sans essai de Phase 3 testant directement le clopidogrel dans la migraine. Les preuves pour la migraine avec aura du tronc cérébral sont indirectes et il n'existe aucun essai enregistré. De plus, la plupart des AMM françaises sont valides (statut des AMM : voir l'Aperçu rapide), mais les données de sécurité de la notice manquent, ce qui bloque le criblage de sécurité.

<!-- review:begin fr-lic-20261124-clopidogrel-1 -->

> **Correction de vérification (2026-11-24)**: Texte initial : « les 5 AMM françaises sur 5 sont valides » Corrigé d'après la BDPM (fichiers complets du 2026-11-24) : les AMM de ce médicament ont été complétées par code de substance BDPM (certaines n'étaient pas reprises dans les données compilées) ; les chiffres actuels figurent dans l'Aperçu rapide. Les nombres d'AMM écrits en dur dans le texte corrigé sont retirés : le nombre et le statut à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché, générés à partir des données BDPM. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261124-clopidogrel-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupération des mises en garde et contre-indications de la notice (ANSM)
- Données détaillées sur le mécanisme d'action (DrugBank)
- Essai de Phase 3 ciblant les patients migraineux avec FOP ou shunt droite-gauche
- Évaluation du rapport bénéfice/risque hémorragique et des interactions (notamment inhibiteurs de la pompe à protons)
- Clarification du statut réglementaire en France

<!-- review:begin fr-lic-20261106-clopidogrel-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées) » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-clopidogrel-1 -->

**Autres prédictions (preuves faibles, Hold) :** arthrose (L4, seule une étude observationnelle suggère que le clopidogrel est un comparateur moins favorable que le ticagrelor), polyarthrite rhumatoïde (L4, signaux de sécurité), tendinite, myosite fibreuse, myosite granulomateuse idiopathique et susceptibilité à l'arthrose (L5, prédiction du modèle seule).

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |
| 2026-11-24 | Nombre d'AMM mis à jour | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de CLOPIDOGREL ZF 75 mg, comprimé pelliculé est citée | Section sourcée ajoutée | [CLOPIDOGREL ZF 75 mg, comprimé pelliculé — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60124999/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

