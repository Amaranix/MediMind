# Contexte des rapports d'avancement – MediMind AI

> Fichier à enrichir **chaque semaine** avant de produire le rapport. Il sert de mémoire commune : ce qui a été annoncé, ce qui a été livré, ce qui reste.

## Identité (identique sur tous les rapports)

- Projet : PFA – MediMind AI, plateforme de suivi longitudinal du patient respiratoire (aide à la décision, non dispositif médical)
- Filière : 5IIR – Option IA & Data, EMSI, Groupe 3, année 2026/2027
- Étudiants : Lamzouri Ishak – Amrani Ismail · Encadrant : M. Chergui Adil
- Format : 1 PDF par semaine, `Rapport_avancement_Sn_MediMind_AI.pdf`, mêmes 6 sections que le n°1 (objectif, travaux réalisés, livrables, difficultés, planning de la semaine suivante, avancement global)

## Produire un rapport

1. Mettre à jour le journal ci-dessous (ce qui a été fait réellement, difficultés, retours de l'encadrant).
2. Ajuster le contenu de la semaine dans `generer_rapport.py` (dictionnaire `SEMAINES`).
3. Depuis la racine du dépôt : `backend/.venv/Scripts/python RapportAvancement/generer_rapport.py S3` (produit le PDF et met à jour `Avancement.html`)
4. Relire le PDF, puis l'envoyer à l'encadrant.

## Calendrier (7 semaines, un rapport par mercredi)

| Rapport | Date | Phases du `docs/ROADMAP.md` présentées | Statut |
|---|---|---|---|
| S1 | 11/11/2026 | Phase 0 : cadrage, jeu de données, environnement | ✅ envoyé |
| S2 | 18/11/2026 | Phases 1 et 2 : données (NIH, RSNA, 36 dossiers synthétiques) et socle applicatif | ✅ généré |
| S3 | 25/11/2026 | Phases 3 et 4 : ingestion (OCR, extraction, validation) ; courbes, frise, tendances, alertes | ✅ généré (à envoyer à sa date) |
| S4 | 02/12/2026 | Phases 5 et 6 : imagerie, fiche pré-consultation, tableau de bord → **MVP** | ✅ généré (à envoyer à sa date) |
| S5 | 09/12/2026 | Phases 7, 8 et 9 : compléments, qualité/sécurité, évaluation finale, gel v1.0-rc | ✅ généré (à envoyer à sa date) |
| S6 | 16/12/2026 | Phase 10 : test d'utilité, documentation, rapport final, vidéo, préparation de la soutenance | ✅ généré (à envoyer à sa date) |
| S7 | 23/12/2026 | Recette (tutoriel de test), correction des unités à la validation (T41), fiche technique, version v1.0 | ✅ généré (à envoyer à sa date) |

**Logique de présentation** : l'application est déjà terminée, mais chaque rapport ne présente que la tranche prévue ci-dessus, dans l'ordre de la roadmap, pour que l'avancement montré à l'encadrant soit progressif et cohérent avec les annonces du rapport précédent (la section 5 d'un rapport = les travaux de la section 2 du suivant).

## Chiffres de référence (source : `docs/evaluation-report.md`)

À ne citer qu'à partir de la semaine indiquée :
- S3 : extraction en dev, PDF natifs F1 1,000 ; scans 0,936 ; photos 0,953
- S4 : imagerie RSNA, AUC pneumonie 0,773 [0,750 ; 0,797] ; rédaction LLM 1/12 acceptée → retirée (T35)
- S5 : extraction test F1 0,974 ; normalisation 98,3 % ; alertes 24/24 ; assistant 60/60 ; 146 tests, couverture 91 %
- S6 : résultats du test d'utilité (temps, SUS) une fois la séance faite

## Journal hebdomadaire

### S1 (11/11/2026)
- Jeu de données validé, environnement et dépendances installés. Aucune difficulté.

### S2 (18/11/2026)
- Présenté : sous-ensembles NIH et RSNA, générateur (36 patients, 3 parcours, 3 gabarits + T4 tenu à l'écart), schéma de base, authentification et isolation, API/frontend, Docker Compose, CI.
- Difficultés : téléchargement Kaggle interrompu (reprises automatiques), colonnes `date` (annotation `dt.date`), contexte de build Docker à la racine.
- Retours de l'encadrant : *à compléter*

### S3 (25/11/2026)
- *à compléter après la semaine*

### S4 (02/12/2026)
- *à compléter* (démo du MVP à l'encadrant)

### S5 (09/12/2026)
- *à compléter*

### S7 (23/12/2026)
- Recette avec le tutoriel ; retour utilisateur : correction impossible dans l'unité du document → T41 ; fiche technique ; v1.0.

### S6 (16/12/2026)
- *à compléter* : résultats du test d'utilité, état du rapport final, vidéo, diapositives
