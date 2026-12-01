---
layout: default
title: Imipenem
parent: Prédiction du modèle uniquement (L5)
nav_order: 393
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "imipenem"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "sinusitis", "chronic rhinosinusitis", "typhoid fever", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "eosinophilia-myalgia syndrome"]
description: "Imipenem : nouvelle indication prédite, Sclérodermie diffuse (diffuse scleroderma) (niveau de preuve L5). En France, AMM dans la BDPM : 9 (valides : 9)"
---

# Imipenem
{: .fs-9 }

Niveau de preuve: **L5** | Indications prédites: **9** 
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

## Imipenem: Sclérodermie diffuse (diffuse scleroderma)
{: .text-alpha }

## Résumé en Une Phrase

L'imipénem (associé à la cilastatine) est un antibiotique de la famille des carbapénèmes, utilisé à l'origine contre des infections bactériennes graves : pneumonie bactérienne, péritonite, endocardite, arthrite bactérienne et endométrite.
Le modèle TxGNN prédit qu'il pourrait être efficace pour la **sclérodermie diffuse** (score le plus élevé), mais **aucun essai clinique ni aucune publication** ne soutient cette prédiction ; elle repose uniquement sur le modèle.
Parmi les dix indications prédites, les pistes les mieux documentées sont de nature infectieuse (fièvre typhoïde, salmonellose, infection à *Staphylococcus aureus*), mais les preuves restent indirectes.

## Aperçu Rapide

| Élément | Contenu |
|------|------|
| Indication Originale | Non renseignée dans les données locales |
| Nouvelle Indication Prédite | Sclérodermie diffuse (diffuse scleroderma) |
| Score de Prédiction TxGNN | 0.9999 |
| Niveau de Preuve | L5 |
| Statut de Marché en France | Commercialisé (autorisations valides : 9 sur 9) |
| Nombre d'AMM | 9 (valides : 9) |
| Décision Recommandée | Hold |

## Pourquoi Cette Prédiction est-elle Raisonnable ?

Selon ChEMBL (EMBL-EBI), le mécanisme d'action enregistré pour Imipenem est (traduction non officielle) : « Inhibiteur des protéines bactériennes de liaison aux pénicillines ». Texte original en anglais : "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708), CC BY-SA 3.0 ; consulté le 2026-11-19). Sur la base des informations connues, l'imipénem est un carbapénème à large spectre : il inhibe les protéines de liaison aux pénicillines des bactéries et résiste à de nombreuses bêta-lactamases. Son efficacité est établie dans les infections bactériennes graves, mais il n'a pas de mécanisme antifibrosant ou immunomodulateur connu.

Pour la sclérodermie diffuse, le score très élevé du modèle ressemble donc à un **artefact du réseau de connaissances** plutôt qu'à une piste biologiquement plausible. Il ne faut pas le considérer comme un signal thérapeutique.

Les autres prédictions sont plus cohérentes avec le profil antibactérien du médicament :
- **Fièvre typhoïde, fièvre paratyphoïde, salmonellose** : plausibles, car les carbapénèmes sont une option reconnue contre les souches de *Salmonella* résistantes (XDR). Les données disponibles se limitent toutefois à des études de sensibilité et à un cas clinique.
- **Infection à *S. aureus*** : l'imipénème seul n'est pas actif contre le SARM ; seule une utilisation en association (synergie) est envisageable.
- **Sinusites et rhinosinusite chronique** : l'imipénème est un agent parentéral réservé aux infections graves, peu adapté à ces indications courantes.
- **Néoplasme des sinus paranasaux, syndrome éosinophilie-myalgie** : aucun lien mécanistique plausible.

## Preuves d'Essais Cliniques

Aucun essai clinique associé n'est enregistré pour la sclérodermie diffuse.

À titre indicatif, deux essais de phase 4 existent pour une autre indication prédite (infection à *Staphylococcus aureus*) :

| Numéro d'Essai | Phase | Statut | Inscription | Résultats Principaux |
|---------|------|------|------|---------|
| [NCT00871104](https://clinicaltrials.gov/study/NCT00871104) | Phase 4 | Terminé | 50 | Fosfomycine + imipénème versus vancomycine dans l'endocardite infectieuse à SARM ; aucun résultat fourni |
| [NCT01356472](https://clinicaltrials.gov/study/NCT01356472) | Phase 4 | Inconnu | 60 | Linézolide seul ou associé à un carbapénème contre le SARM dans la pneumonie sous ventilation ; le carbapénème n'est pas précisé comme étant l'imipénème |

## Preuves de la Littérature

Aucune littérature associée n'est disponible actuellement pour la sclérodermie diffuse.

À titre indicatif, pour la fièvre typhoïde (indication prédite n° 6) :

| PMID | Année | Type | Revue | Résultats Principaux |
|------|-----|------|------|---------|
| [39991360](https://pubmed.ncbi.nlm.nih.gov/39991360/) | 2025 | Étude clinique | Cureus | Place des carbapénèmes comme dernier recours dans la typhoïde MDR/XDR à Peshawar |
| [36277244](https://pubmed.ncbi.nlm.nih.gov/36277244/) | 2022 | Observationnelle | Infect Drug Resist | Monothérapie versus association dans la typhoïde XDR au Pakistan |
| [19208884](https://pubmed.ncbi.nlm.nih.gov/19208884/) | 2009 | In vitro | J Med Microbiol | CMI des carbapénèmes (dont l'imipénème) contre 210 souches de *Salmonella* |
| [15707075](https://pubmed.ncbi.nlm.nih.gov/15707075/) | 2003 | Cas clinique | J Med Liban | Rhabdomyolyse et infection à *S. typhi* traitées avec succès par imipénème/cilastatine et hémodialyse |
| [40212028](https://pubmed.ncbi.nlm.nih.gov/40212028/) | 2025 | Cohorte | Open Forum Infect Dis | Tendances de la typhoïde et émergence de souches XDR au Pakistan |

Ces travaux constituent des preuves indirectes (surveillance de la résistance, cas isolés) et ne démontrent pas l'efficacité clinique de l'imipénème.

## Informations de Marché en France

<!-- licenses:begin -->

| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |
|------|------|------|------|------|
| 69426034 | IMIPENEM CILASTATINE VIATRIS 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | VIATRIS SANTE | Active |
| 64326051 | IMIPENEM/CILASTATINE TAMRISA 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | TAMRISA ACCESS (FRANCE) | Active |
| 62866789 | IMIPENEM/CILASTATINE ARROW 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | EUGIA PHARMA (MALTA) (MALTE) | Active |
| 65336568 | IMIPENEM CILASTATINE PANPHARMA 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | PANMEDICA | Active |
| 65465495 | IMIPENEM/CILASTATINE SUN 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | SUN PHARMA FRANCE | Active |
| 67697019 | IMIPENEM/CILASTATINE KABI 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | FRESENIUS KABI FRANCE | Active |
| 65140320 | IMIPENEM/CILASTATINE ACS DOBFAR 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | ACS DOBFAR (ITALIE) | Active |
| 63848121 | IMIPENEM/CILASTATINE HIKMA 500 mg/500 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | HIKMA FARMACEUTICA (PORTUGAL) | Active |
| 65172663 | RECARBRIO 500 mg/500 mg/250 mg, poudre pour solution pour perfusion | Poudre pour solution pour perfusion | MERCK SHARP & DOHME (PAYS-BAS) | Active |

Source : Base de données publique des médicaments (BDPM), statut administratif de l'AMM ; AMM actives en premier.

<!-- licenses:end -->

Les AMM recensées (dont Recarbrio, association avec le relébactam) et leur statut à jour figurent dans l'Aperçu rapide et dans le tableau ci-dessus. Le médicament est commercialisé.

<!-- review:begin fr-lic-20261201s-imipenem-2 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Au total, 9 AMM sont recensées, toutes valides (dont Recarbrio, association avec le relébactam). » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-imipenem-2 -->

## Considérations de Sécurité

- **Contre-indications issues du graphe de connaissances** (et non du texte de la notice) : épilepsie, maladie rénale, pyo-uretère, colite à *Clostridium difficile*, entérocolite nécrosante périnatale.
- **Interactions médicamenteuses** : 15 interactions recensées.
  - **Majeures** : bupropion, iohexol, iopamidol.
  - **Modérées** : théophylline, aminophylline, dyphylline, oxtriphylline, warfarine, dicoumarol, ciclosporine, acide mycophénolique, pémétrexed, éthinylestradiol, lindane, polyéthylène glycol (3350 avec électrolytes).

Les mises en garde et contre-indications officielles de la notice n'ont pas pu être consultées ; veuillez vous référer à la notice pour les informations de sécurité complètes.

## Conclusion et Prochaines Étapes

**Décision : Hold**

**Justification :**
- La prédiction principale (sclérodermie diffuse) repose uniquement sur le score du modèle TxGNN (apprentissage profond) (niveau L5), sans essai ni publication, et sans mécanisme plausible. Les pistes infectieuses (typhoïde, salmonellose, infection à *S. aureus* en association) sont plus crédibles mais restent au stade de questions de recherche (L3 à L4).

<!-- review:begin fr-lic-20261201s-imipenem-1 -->

> **Correction de vérification (2026-12-01)**: Texte initial : « Les 9 AMM françaises sont valides. » Corrigé : les nombres et statuts d'AMM écrits en dur ont été retirés (vérification du 2026-12-01), car ils changent avec les données hebdomadaires de la BDPM ; les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement).

<!-- review:end fr-lic-20261201s-imipenem-1 -->

**Pour avancer, les éléments suivants sont nécessaires :**
- Données sur le mécanisme d'action et sur les mises en garde et contre-indications officielles de la notice (ANSM)
- Pour la sclérodermie diffuse : preuves précliniques démontrant un effet antifibrosant ou immunomodulateur, sinon abandon de cette piste
- Pour les infections à *Salmonella* résistantes : études cliniques comparatives spécifiques à l'imipénème, face au méropénème et à l'azithromycine
- Pour l'infection à SARM : publication des résultats de l'essai NCT00871104
- Clarification du statut réglementaire en France et de la disponibilité réelle du produit

<!-- review:begin fr-lic-20261106-imipenem-1 -->

> **Correction de vérification (2026-11-06)**: Texte initial : « Clarification du statut réglementaire en France (AMM annulées) et de la disponibilité réelle du produit » Supprimé : l'affirmation selon laquelle les AMM seraient abrogées, annulées ou non valides ne correspondait pas aux données d'AMM (Base de données publique des médicaments (BDPM), au 2026-11-06). Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché. Source: [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt).

<!-- review:end fr-lic-20261106-imipenem-1 -->

<!-- review:begin log -->

## Journal de vérification

Voici le journal de vérification de cette page : affirmations contrôlées à partir des données officielles d'AMM (Base de données publique des médicaments (BDPM)). Les corrections se limitent aux faits de base ; les prédictions du modèle, les niveaux de preuve et les conclusions n'ont pas été réécrits. La phrase indiquant que les données sur le mécanisme d'action n'étaient pas disponibles a été remplacée par un extrait des informations de prescription officielles ou de la base de données citées (avec traduction non officielle).

| Date de vérification | Élément | Action | Source |
|------|------|------|------|
| 2026-11-06 | Supprimé : « (AMM annulées) » | Corrigé (révisé le 2026-11-24 ; version antérieure conservée dans le journal) | [Base de données publique des médicaments (BDPM) – CIS_bdpm](https://base-donnees-publique.medicaments.gouv.fr/index.php/download/file/CIS_bdpm.txt) |
| 2026-11-19 | Phrase « données sur le mécanisme d'action non disponibles » remplacée par un extrait de la base de données ChEMBL | Phrase indiquant l'absence de données sur le mécanisme d'action remplacée par un extrait sourcé (révisé le 2026-11-20 ; version antérieure conservée dans le journal) | [ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708) |
| 2026-12-01 | phrase « 9 AMM valides » supprimée | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |
| 2026-12-01 | « toutes valides » retiré | Corrigé | [Base de données publique des médicaments (BDPM) – CIS_bdpm.txt et CIS_COMPO_bdpm.txt](https://base-donnees-publique.medicaments.gouv.fr/telechargement) |

<!-- review:end log -->

## Avertissement

Ce contenu est uniquement destiné à la recherche et ne constitue pas un avis médical.
Une validation clinique est requise avant toute application clinique.

---

