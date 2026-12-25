---
layout: default
title: Ofloxacin
parent: Prédiction du modèle uniquement (L5)
nav_order: 554
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "ofloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder", "punctate epithelial keratoconjunctivitis"]
description: "Ofloxacin : nouvelle indication prédite, Syndrome d'hyperviscosité polyclonale (polyclonal hyperviscosity syndrome) (niveau de preuve L5). Indication d'origine : Non renseignée dans les données local…"
---

# Ofloxacin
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

## Ofloxacin: Syndrome d'hyperviscosité polyclonale (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## Résumé en Une Phrase

L'ofloxacine est une fluoroquinolone antibactérienne, initialement utilisée pour traiter notamment les infections urinaires, les bronchites, les pneumonies bactériennes et les diarrhées infectieuses.
Le modèle TxGNN lui attribue un score très élevé pour plusieurs nouvelles indications. La première prédiction (**syndrome d'hyperviscosité polyclonale**) n'est soutenue par aucune preuve. La piste la plus plausible parmi les dix prédictions examinées est la **peste septicémique**, appuyée par **10 publications** (études in vitro et chez l'animal, dont certaines hors sujet) et **aucun essai clinique**.

> Remarque : le modèle classe en rang 1 le syndrome d'hyperviscosité polyclonale. Faute de toute preuve et de tout mécanisme plausible, ce rang 1 n'est pas retenu comme piste pertinente. Ce rapport met en avant la peste septicémique (rang 8), seule prédiction disposant d'un corpus de preuves substantiel, tout en présentant la prédiction de rang 1 de façon transparente.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite (rang 1 du modèle) | Syndrome d'hyperviscosité polyclonale (polyclonal hyperviscosity syndrome) |
| Nouvelle Indication Retenue pour l'analyse | Polyclonal hyperviscosity syndrome |
| Score de Prédiction TxGNN | 0.9991 |
| Niveau de Preuve | L5 pour le rang 1 ; L4 pour la peste septicémique |
| Statut de Marché en France | Commercialisé (autorisations valides : 19 sur 20) |
| Nombre d'AMM | 20 (valides : 19) |
| Décision Recommandée | Hold (rang 1) ; question de recherche pour la peste septicémique |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon la rubrique « Clinical Pharmacology » des informations de prescription approuvées par la FDA américaine (Prescribing Information) pour Ofloxacin (traduction non officielle) : « L'ofloxacine exerce son activité antibactérienne en inhibant l'ADN gyrase, une topoisomérase bactérienne. L'ADN gyrase est une enzyme essentielle qui contrôle la topologie de l'ADN et participe à la réplication, à la réparation, à la désactivation et à la transcription de l'ADN. » Texte original en anglais : "Ofloxacin exerts its antibacterial activity by inhibiting DNA gyrase, a bacterial topoisomerase. DNA gyrase is an essential enzyme which controls DNA topology and assists in DNA replication, repair, deactivation, and transcription." ([DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de), version du 2026-10-23 ; consulté le 2026-11-19). D'après les connaissances générales, l'ofloxacine est une fluoroquinolone qui inhibe l'ADN gyrase et la topoisomérase IV bactériennes, ce qui bloque la réplication de l'ADN des bactéries sensibles.

**Prédiction de rang 1 (hyperviscosité polyclonale).** Aucun lien mécanistique plausible n'existe : cette affection est due à un excès d'immunoglobulines, sur lequel l'ofloxacine n'a aucun effet connu. Il en va de même pour l'hyperamylasémie, l'analbuminémie congénitale, l'incompatibilité de groupe sanguin, les maladies hématologiques prémalignes ou congénitales et la gammapathie monoclonale. La neuropathie périphérique acquise associée à une maladie hématologique est même contraire au profil de l'ofloxacine, car les fluoroquinolones peuvent provoquer des neuropathies périphériques.

**Peste septicémique (rang 8).** Ici, le lien est biologiquement plausible : *Yersinia pestis* est sensible aux fluoroquinolones in vitro, et des modèles animaux (souris, primates) montrent une activité. Il s'agit toutefois d'une extension du spectre antibactérien existant de l'ofloxacine, plutôt que d'un véritable repositionnement mécanistique.

**Kératoconjonctivite épithéliale ponctuée (rang 10).** La plausibilité est indirecte (prévention d'une surinfection par voie ophtalmique) ; l'origine de cette affection est souvent virale ou allergique.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré actuellement.

## Preuves de la Littérature

Pour la peste septicémique (10 publications les plus pertinentes sur les 12 retrouvées) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [9517950](https://pubmed.ncbi.nlm.nih.gov/9517950/) | 1998 | Étude animale | Antimicrob Agents Chemother | Modèle murin de peste pulmonaire : comparaison de la streptomycine à des antibiotiques peu utilisés en clinique |
| [16127904](https://pubmed.ncbi.nlm.nih.gov/16127904/) | 2002 | Étude animale | Antibiot Khimioter | Efficacité de l'ofloxacine en prophylaxie et traitement de la peste expérimentale chez la souris ; CMI de 0,08 mg/L |
| [8203841](https://pubmed.ncbi.nlm.nih.gov/8203841/) | 1994 | Étude animale | Antimicrob Agents Chemother | Comparaison de l'ofloxacine et d'autres antibiotiques dans l'infection murine à *Y. pestis* |
| [11871319](https://pubmed.ncbi.nlm.nih.gov/11871319/) | 2001 | Étude animale | Antibiot Khimioter | Évaluation d'antibactériens dans la peste bubonique expérimentale chez le singe |
| [10987101](https://pubmed.ncbi.nlm.nih.gov/10987101/) | 2000 | Étude animale | Antibiot Khimioter | Prévention combinée d'urgence (fluoroquinolones) et spécifique (vaccin) de la peste chez la souris |
| [8540736](https://pubmed.ncbi.nlm.nih.gov/8540736/) | 1995 | In vitro | Antimicrob Agents Chemother | Sensibilité de 78 souches de *Y. pestis* : ceftriaxone et ciprofloxacine les plus actives, puis ofloxacine |
| [8913481](https://pubmed.ncbi.nlm.nih.gov/8913481/) | 1996 | In vitro | Antimicrob Agents Chemother | 100 isolats humains : lévofloxacine et ofloxacine très actives (CMI90 < 0,03 µg/mL) |
| [18644132](https://pubmed.ncbi.nlm.nih.gov/18644132/) | 2008 | Microbiologie (résistance) | BMC Microbiol | Identification de déterminants candidats de résistance aux antibiotiques chez *Y. pestis* |
| [13677133](https://pubmed.ncbi.nlm.nih.gov/13677133/) | 2003 | Microbiologie (résistance) | Antibiot Khimioter | Mutants de la peste résistants à la rifampicine et aux quinolones |
| [19121669](https://pubmed.ncbi.nlm.nih.gov/19121669/) | 2008 | Microbiologie (hors sujet) | Trans R Soc Trop Med Hyg | Résistance aux fluoroquinolones chez *Burkholderia pseudomallei* ; hors sujet |

Pour les autres prédictions, les seules références retrouvées sont sans pertinence réelle : [22808724](https://pubmed.ncbi.nlm.nih.gov/22808724/) (2012, streptocoques bêta-hémolytiques résistants à la bacitracine, correspondance fortuite pour l'incompatibilité de groupe sanguin), [11858365](https://pubmed.ncbi.nlm.nih.gov/11858365/) (2002, cas de discite à *S. lugdunensis* traité par ofloxacine chez un patient atteint de myélome, correspondance fortuite pour la gammapathie monoclonale) et [16670489](https://pubmed.ncbi.nlm.nih.gov/16670489/) (2006, cas d'ulcère vernal en bouclier guéri après débridement, sans lien démontré avec l'ofloxacine).

## Informations de Marché en France

Les AMM recensées figurent dans le tableau ci-dessous ; le texte d'indication n'est pas renseigné.

<!-- review:begin fr-lic-20261106-ofloxacin-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Les 19 AMM recensées sont annulées. Les 5 premières sont listées ci-dessous ; le texte d'indication n'est pas renseigné. » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Le tableau des AMM de cette page est désormais généré à partir des données BDPM ; la mention du nombre d'AMM affichées dans l'ancien tableau et les nombres d'AMM écrits en dur sont retirés. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-ofloxacin-1 -->

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 63535151 | OFLOXACINE VIATRIS 1,5 mg/0,5 mL, solution auriculaire en récipient unidose | Solution | VIATRIS SANTE | Active |
| 65376801 | OFLOXACINE EVOLUGEN 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EVOLUPHARM | Active |
| 62461303 | OFLOXACINE ALMUS 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | BIOGARAN | Active |
| 63286593 | OFLOXACINE CRISTERS 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | CRISTERS | Active |
| 65021031 | OFLOXACINE SANDOZ 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SANDOZ | Active |
| 68399214 | OFLOCET 1,5 mg/0,5 ml, solution auriculaire en récipient unidose | Solution | TAMRISA ACCESS (FRANCE) | Active |
| 61768203 | OFLOXACINE ZENTIVA 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ZENTIVA FRANCE | Active |
| 61118807 | QUINOFREE 1,5 mg/0,5 ml, collyre en récipient unidose | Collyre | THEA | Active |
| 63222377 | MONOFLOCET 200 mg, comprimé pelliculé | Comprimé pelliculé | TAMRISA ACCESS (FRANCE) | Active |
| 61875707 | OFLOXACINE VIATRIS 200 mg/40 ml, solution pour perfusion | Solution pour perfusion | VIATRIS SANTE | Active |
| 65080478 | OFLOXACINE VIATRIS 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | VIATRIS SANTE | Active |
| 69918249 | MONOOX 1,5 mg/0,5 ml, collyre en solution en récipient unidose | Collyre en solution | HORUS PHARMA | Active |
| 68270924 | OFLOXACINE ARROW 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | ARROW GENERIQUES | Active |
| 62038794 | OFLOXACINE EG 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | EG LABO - LABORATOIRES EUROGENERICS | Active |
| 60151697 | OFLOXACINE BIOGARAN 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | BIOGARAN | Active |
| 66484819 | OFLOCET 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | TAMRISA ACCESS (FRANCE) | Active |
| 61932026 | OFLOXACINE TEVA 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | TEVA SANTE | Active |
| 61784766 | EXOCINE 0,3 POUR CENT, collyre | Collyre en solution | ABBVIE | Active |
| 66256370 | OFLOXACINE BIOGARAN 1,5 mg/0,5 ml, solution pour instillation auriculaire en récipient un… | Solution | BIOGARAN | Active |
| 62485553 | OFLOXACINE SUN 200 mg, comprimé pelliculé sécable | Comprimé pelliculé sécable | SUN PHARMA FRANCE | Abrogée |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les autres formes recensées comprennent des solutions auriculaires, des collyres (par exemple QUINOFREE, MONOOX, EXOCINE), une solution pour perfusion et des comprimés (OFLOCET, MONOFLOCET).

<!-- review:begin fr-lsmpc-20261225-ofloxacin-1 -->

## Indications autorisées en France

Le texte ci-dessous est repris littéralement de la rubrique 4.1 Indications thérapeutiques du résumé des caractéristiques du produit (RCP) français de OFLOXACINE BIOGARAN 200 mg, comprimé pelliculé sécable (code CIS 60151697), publié par l'ANSM (Base de données publique des médicaments). Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction de cette page. D'autres médicaments contenant la même substance active peuvent avoir une indication autorisée différente.

> OFLOXACINE BIOGARAN est indiqué dans le traitement des infections bactériennes suivantes (voir rubriques 4.4 et 5.1). Une attention particulière doit être portée aux informations disponibles sur la résistance bactérienne à l’ofloxacine avant d'initier le traitement.

Source : [OFLOXACINE BIOGARAN 200 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60151697/extrait), rubrique 4.1 Indications thérapeutiques ; code CIS 60151697 ; date d'AMM : 2003-04-25 ; consulté le 2026-12-25.

<!-- review:end fr-lsmpc-20261225-ofloxacin-1 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : syndrome du QT long (y compris familial), torsades de pointes, insuffisance et maladies hépatiques, lésions hépatiques d'origine médicamenteuse, épilepsie, maladies et insuffisance rénales, tendinite et périarthrite, neuropathie périphérique, myasthénie grave et maladies de la jonction neuromusculaire, rhabdomyolyse, diabète et acidocétose diabétique, carence en potassium, thrombocytopénie, leucopénie, anémie, colite à *Clostridium difficile*, entérocolite nécrosante périnatale.
- **Interactions médicamenteuses** : 383 interactions recensées. Les interactions de niveau majeur incluent l'hydrocortisone, la dexaméthasone, la bétaméthasone, la triamcinolone (risque tendineux), le bupropion et le chlorpropamide. Parmi les interactions modérées figurent les antidiabétiques (metformine, pioglitazone, acarbose, alogliptine, canagliflozine, albiglutide), la famotidine, le lopéramide, l'acide acétylsalicylique, ainsi que des sels de calcium et de potassium (chélation).

Veuillez consulter la notice pour les mises en garde et contre-indications officielles, qui n'ont pas pu être obtenues.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- Pour le rang 1 et la plupart des autres prédictions, le score élevé du modèle n'est étayé par aucun essai, aucune publication pertinente ni mécanisme plausible (niveau L5).
- La peste septicémique (L4) repose sur des données in vitro et animales uniquement, sans essai humain, et correspond à une extension du spectre antibactérien connu.

**Pour avancer, les éléments suivants sont nécessaires :**
- Récupérer les mises en garde et contre-indications de la notice ANSM (lacune bloquante pour le criblage de sécurité).
- Obtenir les données sur le mécanisme d'action via DrugBank.
- Pour la peste : confronter les données aux recommandations de traitement existantes et à des données cliniques humaines.
- Clarifier le statut réglementaire et la disponibilité de formulations (voie systémique) en France.
- Ne pas poursuivre les prédictions de rang 1 à 7 et 9 sans nouvelles données biologiques.

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « Les 19 AMM recensées sont annulées » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de l'étiquetage américain | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé | [DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de) |
| 2026-12-25 | La rubrique 4.1 Indications thérapeutiques du RCP français de OFLOXACINE BIOGARAN 200 mg, comprimé pelliculé sécable est citée | Section sourcée ajoutée | [OFLOXACINE BIOGARAN 200 mg, comprimé pelliculé sécable — RCP (ANSM — BDPM)](https://base-donnees-publique.medicaments.gouv.fr/medicament/60151697/extrait) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

