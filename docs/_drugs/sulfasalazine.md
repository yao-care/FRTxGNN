---
layout: default
title: Sulfasalazine
parent: Prédiction du modèle uniquement (L5)
nav_order: 721
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
monitor_inn: "SULFASALAZINE"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "congenital hypotrichosis with juvenile macular dystrophy", "osteoarthritis", "WHIM syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis"]
description: "Sulfasalazine : nouvelle indication prédite, Brachydactyly-syndactyly syndrome (niveau de preuve L5). En France, AMM dans la BDPM : 1 (valides : 1)"
---

# Sulfasalazine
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

## Sulfasalazine: Brachydactyly-syndactyly syndrome
{: .text-alpha }

## Résumé en Une Phrase

La sulfasalazine est un médicament anti-inflammatoire utilisé à l'origine dans la polyarthrite rhumatoïde, la rectocolite hémorragique et les maladies inflammatoires chroniques de l'intestin.
Le modèle TxGNN la prédit comme potentiellement efficace pour l'**arthrose**, la prédiction la mieux documentée parmi les dix candidates (la première, le syndrome de brachydactylie-syndactylie, n'a aucune preuve).
Aucun essai clinique n'est enregistré, mais **20 publications** ont été retrouvées, dont quatre études précliniques directement pertinentes (cellules, explants de cartilage, modèles animaux).

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Brachydactyly-syndactyly syndrome |
| Score de Prédiction TxGNN | 0.9994 |
| Niveau de Preuve | L5 (arthrose) |
| Statut de Marché en France | Commercialisé (autorisations valides : 1 sur 1) |
| Nombre d'AMM | 1 (valides : 1) |
| Décision Recommandée | Hold (l'arthrose reste une question de recherche) |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Sulfasalazine (traduction non officielle) : « Le mode d'action de la sulfasalazine (SSZ) ou de ses métabolites, l'acide 5-aminosalicylique (5-ASA) et la sulfapyridine (SP), pourrait être lié aux propriétés anti-inflammatoires et/ou immunomodulatrices qui ont été observées dans des modèles animaux et in vitro, à son affinité pour le tissu conjonctif et/ou à la concentration relativement élevée qu'elle atteint dans les liquides séreux, le foie et les parois intestinales, comme l'ont démontré des études autoradiographiques chez l'animal. Dans la rectocolite hémorragique, des études cliniques utilisant l'administration rectale de SSZ, de SP et de 5-ASA ont indiqué que l'action thérapeutique principale pourrait résider dans la fraction 5-ASA. » Texte original en anglais : "The mode of action of sulfasalazine (SSZ) or its metabolites, 5-aminosalicylic acid (5-ASA) and sulfapyridine (SP), may be related to the anti-inflammatory and/or immunomodulatory properties that have been observed in animal and in vitro models, to its affinity for connective tissue, and/or to the relatively high concentration it reaches in serous fluids, the liver and intestinal walls, as demonstrated in autoradiographic studies in animals. In ulcerative colitis, clinical studies utilizing rectal administration of SSZ, SP and 5-ASA have indicated that the major therapeutic action may reside in the 5-ASA moiety." ([DailyMed: Azulfidine En-Tabs (sulfasalazine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b9ef541a-93c8-4428-ba45-398aa0b327d1), version du 2026-10-27 ; consulté le 2026-11-19). Sur la base des informations connues, la sulfasalazine est un anti-inflammatoire immunomodulateur, dont l'efficacité dans les rhumatismes inflammatoires et les maladies inflammatoires de l'intestin est établie.

La littérature préclinique décrit la sulfasalazine comme un inhibiteur de NF-κB et du transporteur cystine/glutamate (système xc-). Dans ce cadre, elle a atténué la destruction du cartilage dans un modèle de rupture du ligament croisé antérieur avec méniscectomie (PMID 26466556), bloqué la libération de protéoglycanes et de collagène par du cartilage stimulé par des cytokines avec une baisse des métalloprotéinases (PMID 19690126), et, sous forme de formulation avec l'acide hyaluronique, réduit l'inflammation et la dégradation du cartilage chez le rat (PMID 29548914).

Le lien avec l'indication d'origine est la composante inflammatoire commune aux affections articulaires. Il reste toutefois indirect : aucune donnée d'efficacité chez l'humain atteint d'arthrose n'a été retrouvée.

Les autres candidates du classement (syndromes malformatifs rares, syndrome WHIM, dysplasies squelettiques, myosclérose, etc.) n'ont aucun essai ni publication et aucun lien mécanistique identifié. La « spondylarthropathie, susceptibilité » correspond à une indication déjà existante, et non à un véritable repositionnement.

## Preuves d'Essais Cliniques

Aucun essai clinique associé enregistré actuellement.

## Preuves de la Littérature

Publications les plus pertinentes pour l'arthrose (aucun ECR retrouvé) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [26466556](https://pubmed.ncbi.nlm.nih.gov/26466556/) | 2016 | Préclinique (modèle animal) | J Orthop Res | La sulfasalazine atténue la destruction du cartilage après section du LCA et méniscectomie, via l'inhibition du transporteur cystine/glutamate |
| [29548914](https://pubmed.ncbi.nlm.nih.gov/29548914/) | 2018 | Préclinique (formulation/in vivo) | Int J Biol Macromol | Acide hyaluronique contenant de la sulfasalazine : libération prolongée jusqu'à 60 jours, réduction de l'inflammation et de la dégradation du cartilage chez le rat |
| [19690126](https://pubmed.ncbi.nlm.nih.gov/19690126/) | 2009 | Préclinique (in vitro/explant) | Rheumatology (Oxford) | Blocage de la libération de protéoglycanes et de collagène par du cartilage stimulé par des cytokines ; baisse des métalloprotéinases |
| [24329131](https://pubmed.ncbi.nlm.nih.gov/24329131/) | 2014 | Préclinique (in vitro) | Mod Rheumatol | Modification du profil protéique des chondrocytes articulaires par la sulfasalazine et le tofacitinib |
| [1673814](https://pubmed.ncbi.nlm.nih.gov/1673814/) | 1991 | Préclinique (in vitro) | Wien Klin Wochenschr | Effet de la sulfasalazine et de ses métabolites sur la libération de prostaglandines et de leucotriènes par du tissu synovial humain |
| [35958605](https://pubmed.ncbi.nlm.nih.gov/35958605/) | 2022 | Revue | Front Immunol | Rôle de la ferroptose dans les arthrites inflammatoires, dont l'arthrose |
| [25413361](https://pubmed.ncbi.nlm.nih.gov/25413361/) | 2014 | Cas-témoins (pharmacogénétique) | BMC Pharmacol Toxicol | Polymorphismes de la NAT dans la spondylarthrite ankylosante chez des patients chinois Han et lien avec les effets indésirables de la sulfasalazine |

Les autres publications retrouvées sont surtout des revues générales de rhumatologie, de peu de pertinence directe.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 67124724 | SALAZOPYRINE 500 mg, comprimé enrobé gastro-résistant | Comprimé enrobé gastro-résistant(e) | PFIZER HOLDING FRANCE | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

<!-- review:begin fr-lsmpc-20261225-sulfasalazine-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de SALAZOPYRINE 500 mg, comprimé enrobé gastro-résistant (code CIS 67124724), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> En gastro-entérologie :
> · Rectocolite hémorragique : traitement d'attaque des poussées et prévention des rechutes.
> · Maladie de Crohn dans sa localisation colique.
> En rhumatologie :
> Polyarthrite rhumatoïde.

Source : [SALAZOPYRINE 500 mg, comprimé enrobé gastro-résistant — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67124724/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 67124724 ; date d'AMM : 1992-03-31 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-sulfasalazine-1 -->

## Considérations de Sécurité

- **Contre-indications (issues du graphe de connaissances, et non du texte de la notice)** : porphyries (héréditaire et métabolisme des porphyrines), maladie rénale, maladie hépatique, maladie de la vésicule biliaire, asthme (intrinsèque et allergique), neutropénie, agranulocytose, anémie aplasique (dont idiopathique), acétylation lente, déficit en G6PD, glycogénose, cystinurie, galactosémie, obstruction des voies urinaires, pyourètre.
- **Interactions médicamenteuses** : 100 interactions recensées. Parmi celles listées, les interactions **majeures** concernent la prilocaïne (topique), les immunoglobulines G humaines (intraveineuses) et la méthénamine. Des interactions modérées concernent notamment l'azathioprine, les AINS (ibuprofène, kétorolac, célécoxib), l'acyclovir, l'amphotéricine B, l'amikacine, les œstrogènes (éthinylestradiol, estradiol), l'alpélisib et l'apalutamide. Une interaction mineure concerne l'acide folique.

Les mises en garde et contre-indications issues de la notice française ne sont pas disponibles : veuillez consulter la notice pour ces informations.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Pour l'arthrose, les preuves se limitent à des études précliniques (niveau L4), sans essai clinique ni donnée d'efficacité chez l'humain. Les neuf autres candidates n'ont aucune preuve (L5) ou correspondent à une indication déjà existante.
- La notice française n'est pas disponible, ce qui bloque l'évaluation de sécurité.

<!-- review:begin fr-lic-20261106-sulfasalazine-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « La notice française n'est pas disponible, ce qui bloque l'évaluation de sécurité, et la seule AMM française est annulée. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-sulfasalazine-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Télécharger et analyser la notice de l'ANSM (mises en garde et contre-indications)
- Obtenir des données détaillées sur le mécanisme d'action (DrugBank)
- Réaliser ou identifier des essais cliniques de phase 2 sur l'arthrose, avec une évaluation de la voie d'administration (par exemple, formulation intra-articulaire avec acide hyaluronique)
- Évaluer le rapport bénéfice/risque, vu les contre-indications hématologiques, hépatiques et rénales et le nombre élevé d'interactions

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « et la seule AMM française est annulée » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Azulfidine En-Tabs (sulfasalazine) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b9ef541a-93c8-4428-ba45-398aa0b327d1) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de SALAZOPYRINE 500 mg, comprimé enrobé gastro-résistant est citée | Section sourcée ajoutée | [SALAZOPYRINE 500 mg, comprimé enrobé gastro-résistant — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/67124724/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

