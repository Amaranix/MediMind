"""Génère un rapport d'avancement hebdomadaire au format du rapport n°1.

Usage (depuis la racine du dépôt) :
    backend/.venv/Scripts/python RapportAvancement/generer_rapport.py S2

Le contenu de chaque semaine est dans SEMAINES ci-dessous ; le contexte et le
planning sont dans RapportAvancement/CONTEXTE.md (à enrichir chaque semaine).
"""

import html
import sys
from pathlib import Path

import fitz  # PyMuPDF, déjà installé avec le backend

ICI = Path(__file__).parent
VERT = "#1b5e3a"

SEMAINES = {
    "S2": {
        "date": "18 novembre 2026",
        "objectif": "Conformément au planning, cette deuxième semaine visait la constitution des données du "
        "projet (radiographies publiques et dossiers synthétiques) et la mise en place du socle applicatif : "
        "base de données, authentification, API, interface et déploiement par conteneurs.",
        "travaux": [
            ("Sous-ensemble NIH ChestX-ray14",
             "Sélection de séries de radiographies thoraciques d’adultes (plusieurs clichés par patient) "
             "pour le suivi longitudinal ; script de téléchargement et de sélection reproductible.", "Terminé"),
            ("Sous-ensemble RSNA Pneumonia",
             "Téléchargement via l’API Kaggle et sélection d’un jeu d’évaluation externe de 1 500 "
             "radiographies d’adultes (500 positives) pour mesurer l’imagerie hors données d’entraînement.", "Terminé"),
            ("Générateur de dossiers synthétiques",
             "36 patients sur 3 parcours cliniques (asthme, BPCO, fibrose), documents PDF natifs, scans et "
             "photos (biologie, EFR, comptes rendus, ordonnances), 3 gabarits de laboratoire + 1 gabarit "
             "tenu à l’écart pour l’évaluation ; vérité terrain et découpage dev/test (graine 42).", "Terminé"),
            ("Schéma de base de données",
             "Modèle relationnel PostgreSQL 16 (patients, documents, mesures, traitements, événements, "
             "radiographies, alertes, jobs, audit) avec SQLAlchemy 2 et migrations Alembic.", "Terminé"),
            ("Authentification et isolation",
             "Connexion par jeton, mots de passe hachés, rôles médecin/administrateur ; chaque médecin "
             "n’accède qu’à ses propres patients. Journal d’audit et table de jobs.", "Terminé"),
            ("Socle API et frontend",
             "API FastAPI (routes sous /api, schémas Pydantic v2) et squelette React + TypeScript + Vite + "
             "Tailwind (connexion, navigation, liste des patients).", "Terminé"),
            ("Docker Compose et intégration continue",
             "Quatre services (base, backend, frontend, proxy HTTPS Caddy) lancés par une seule commande ; "
             "pipeline CI (lint et tests automatiques à chaque envoi sur le dépôt).", "Terminé"),
        ],
        "livrables": [
            "Sous-ensembles NIH ChestX-ray14 et RSNA prêts à l’emploi.",
            "36 dossiers synthétiques générés avec leur vérité terrain et le découpage dev/test.",
            "Application démarrable par « docker compose up » jusqu’à l’écran de connexion.",
            "Pipeline d’intégration continue opérationnel.",
        ],
        "difficultes": [
            "Téléchargement Kaggle de RSNA interrompu plusieurs fois : ajout de reprises automatiques ; "
            "archive supprimée après extraction pour libérer l’espace disque.",
            "Conflit de nom entre les colonnes « date » des modèles et le type Python : annotation "
            "explicite avec dt.date.",
            "Image Docker du backend devant inclure le référentiel clinique : contexte de construction placé "
            "à la racine du dépôt avec une liste blanche (.dockerignore).",
        ],
        "suivante": [
            "Module A – ingestion : téléversement des documents, extraction du texte (PDF natifs et OCR "
            "Tesseract pour les scans et photos), classification du type de document.",
            "Extraction structurée des valeurs (biologie, EFR, traitements, événements) et normalisation "
            "des paramètres et des unités.",
            "Écran de validation des valeurs par le médecin et première évaluation de l’extraction (dev).",
            "Début des modules B et D : API de séries et premières courbes d’évolution.",
        ],
        "global": "Le projet est conforme au planning prévisionnel : les données et le socle applicatif sont "
        "en place, ce qui permet de démarrer les modules fonctionnels la semaine prochaine.",
    },
    "S3": {
        "date": "25 novembre 2026",
        "objectif": "Cette troisième semaine visait le module A (ingestion des documents du patient) et le "
        "démarrage des modules B et D (évolution des mesures, traitements, alertes).",
        "travaux": [
            ("Téléversement et fiche patient",
             "Création du patient (refus des moins de 18 ans), dépôt de documents, traitement en tâche de fond.", "Terminé"),
            ("Extraction du texte",
             "PDF natifs avec PyMuPDF ; scans et photos par OCR Tesseract (français) avec redressement et "
             "binarisation.", "Terminé"),
            ("Classification et extraction structurée",
             "Règles et expressions régulières d’abord, LLM local (Ollama, llama3.2:3b) en repli ; "
             "biologie, EFR, comptes rendus, traitements, événements.", "Terminé"),
            ("Normalisation",
             "Paramètres, unités canoniques (mg/dL → mg/L, µmol/L…) et contexte de mesure (pré/post-BD).", "Terminé"),
            ("Écran de validation",
             "Le médecin valide ou corrige chaque valeur ; seules les valeurs validées alimentent les courbes.", "Terminé"),
            ("Évaluation de l’extraction (dev)",
             "F1 sur le jeu de développement : PDF natifs 1,000 ; scans 0,936 ; photos 0,953.", "Terminé"),
            ("Courbes, frise et tendances",
             "API de séries, courbes par période, frise des traitements et événements, tendances "
             "Theil-Sen et 8 règles d’alerte sourcées.", "Terminé"),
        ],
        "livrables": [
            "Chaîne complète dépôt → extraction → validation.",
            "Écran d’évolution : courbes, frise, tendances et alertes.",
        ],
        "difficultes": [
            "Qualité de l’OCR sur les scans (chiffres de numération, valeurs d’EFR) : prétraitement de l’image "
            "et confiance plafonnée imposant une validation une par une.",
            "Collisions de préfixes entre noms de paramètres dans les expressions régulières : motifs ancrés "
            "sur le contexte.",
        ],
        "suivante": [
            "Module C – imagerie : scores TorchXRayVision, Grad-CAM, incertitude, visionneuse comparative.",
            "Module E : dossier de faits et fiche pré-consultation (gabarit et PDF).",
            "Tableau de bord unique du patient (MVP).",
        ],
        "global": "Le projet est conforme au planning : les modules A, B et D sont fonctionnels.",
    },
    "S4": {
        "date": "2 décembre 2026",
        "objectif": "Cette quatrième semaine visait l’imagerie (module C), la fiche pré-consultation "
        "(module E) et l’intégration dans un tableau de bord unique : livraison du MVP.",
        "travaux": [
            ("Analyse des radiographies",
             "Scores TorchXRayVision (CPU), carte Grad-CAM, incertitude par 7 variantes du modèle.", "Terminé"),
            ("Visionneuse comparative et courbe des scores",
             "Comparaison de deux clichés et évolution des scores dans le temps.", "Terminé"),
            ("Évaluation externe de l’imagerie",
             "RSNA, 1 500 images : AUC pneumonie 0,773 [0,750 ; 0,797] (cible 0,75).", "Terminé"),
            ("Fiche pré-consultation",
             "Dossier de faits calculés par le code, fiche par gabarit avec sources numérotées, export PDF A4.", "Terminé"),
            ("Rédaction par LLM et vérificateur",
             "Essai de reformulation par le LLM local contrôlée par un vérificateur (unités, tendances, "
             "sigles, termes interdits).", "Terminé"),
            ("Garde-fous et tableau de bord",
             "Bandeau « aide à la décision », traçabilité des versions de modèle, écran patient unique.", "Terminé"),
        ],
        "livrables": [
            "MVP démontrable : ingestion, évolution, alertes, imagerie et fiche sur un même écran.",
        ],
        "difficultes": [
            "Rédaction par le LLM local peu fiable (1 synthèse acceptée sur 12 par le vérificateur) : "
            "fonction retirée de l’application, la fiche reste produite par gabarit (décision T35).",
            "Boucles du LLM en sortie JSON : passage à une génération en texte simple.",
        ],
        "suivante": [
            "Compléments : comparaison de périodes, export des graphiques, annotations des radiographies, "
            "assistant du dossier cité, recalage avec carte de différence.",
            "Qualité et sécurité : tests de bout en bout, limitation des tentatives de connexion, jeu de démo.",
        ],
        "global": "Le MVP est livré à la fin de la semaine 4, conformément au planning.",
    },
    "S5": {
        "date": "9 décembre 2026",
        "objectif": "Cette cinquième semaine visait les fonctionnalités complémentaires, la qualité, la "
        "sécurité et l’évaluation finale sur les patients de test jamais utilisés.",
        "travaux": [
            ("Compléments", "Tableau dernière/précédente/variation, export PNG/PDF, comparaison de deux "
             "périodes, jugement d’évolution et annotations des radiographies.", "Terminé"),
            ("Assistant du dossier", "Réponses calculées et citées (sans LLM), recherche de passages "
             "(multilingual-e5-small) ; 60/60 réponses justes et citées.", "Terminé"),
            ("Recalage des radiographies", "Recalage de deux clichés et carte de différence.", "Terminé"),
            ("Sécurité", "HTTPS, en-têtes CSP, limitation des connexions, suppression en cascade, "
             "recherche de secrets.", "Terminé"),
            ("Tests et reproductibilité", "146 tests backend (91 % de couverture), tests de bout en bout "
             "Playwright, budgets de performance, installation vérifiée sur clone neuf.", "Terminé"),
            ("Évaluation finale", "Extraction F1 0,974 ; normalisation 98,3 % ; alertes 24/24 ; imagerie "
             "AUC 0,773 ; ablations de la fiche et de l’extraction ; fiche des modèles.", "Terminé"),
        ],
        "livrables": [
            "Version gelée v1.0-rc.",
            "Rapport d’évaluation et fiche des modèles.",
        ],
        "difficultes": [
            "Épuisement du pool de connexions à la base sous charge : pool agrandi (décision T38).",
            "Recherche de l’assistant attirée par les en-têtes des documents : suppression des en-têtes "
            "et seuil de similarité 0,83.",
            "Tests de bout en bout instables (concurrence) : attentes explicites sur les réponses.",
        ],
        "suivante": [
            "Test d’utilité (protocole écrit), documentation technique, rapport final.",
            "Vidéo de démonstration, diapositives et répétition de la soutenance.",
        ],
        "global": "L’application est complète et évaluée ; la dernière semaine est consacrée aux livrables.",
    },
    "S6": {
        "date": "16 décembre 2026",
        "objectif": "Cette sixième semaine visait les livrables : documentation, rapport final, vidéo et "
        "préparation de la soutenance.",
        "travaux": [
            ("Test d’utilité",
             "Séance menée selon le protocole écrit à l’avance : préparation d’une consultation avec et sans "
             "l’outil (temps, justesse des réponses) et questionnaire SUS ; résultats intégrés au rapport "
             "d’évaluation.", "Terminé"),
            ("Documentation technique",
             "README avec captures d’écran et démarrage rapide, dossier de conception, architecture, "
             "fiche des modèles et checklist de sécurité.", "Terminé"),
            ("Rapport final",
             "Rédaction complète : contexte, état de l’art, conception, réalisation, évaluation, limites "
             "et perspectives ; relecture avec l’encadrant.", "Terminé"),
            ("Vidéo de démonstration",
             "Enregistrement du scénario de démonstration sur le patient fictif A01 (dépôt d’un bilan, "
             "validation, courbes, alertes, radiographies, fiche, assistant).", "Terminé"),
            ("Préparation de la soutenance",
             "Diapositives, répartition de la parole, questions probables du jury, répétitions et "
             "vérification de la machine de soutenance.", "Terminé"),
        ],
        "livrables": [
            "Rapport final et rapport d’évaluation complets.",
            "Vidéo de démonstration (et copie de secours pour la soutenance).",
            "Diapositives de soutenance.",
        ],
        "difficultes": [
            "Recrutement de participants pour le test d’utilité dans un délai court : évaluation proxy, "
            "sans clinicien, présentée comme telle dans le rapport.",
            "Démonstration dépendante de la machine (Docker, modèles) : vidéo de secours et vérification "
            "préalable de la machine de soutenance.",
        ],
        "suivante": [
            "Recette complète de l’application par le binôme, fonctionnalité par fonctionnalité, à l’aide "
            "d’un tutoriel de test.",
            "Corrections issues de la recette et version finale v1.0.",
            "Fiche technique du projet et préparation finale de la soutenance.",
        ],
        "global": "Les livrables sont prêts ; la dernière semaine est consacrée à la recette de l’application "
        "et à la version finale, conformément au planning.",
    },
    "S7": {
        "date": "23 décembre 2026",
        "objectif": "Cette dernière semaine visait la recette de l’application (vérifier chaque fonctionnalité "
        "dans les conditions d’un utilisateur), les corrections qui en découlent et la version finale.",
        "travaux": [
            ("Tutoriel de recette",
             "Guide de test de 26 pages, illustré de captures réelles : parcours complet de la connexion à "
             "l’administration (dépôt, validation, évolution, alertes, radiographies, fiche, assistant, "
             "suppression), avec une liste de contrôle par section.", "Terminé"),
            ("Recette de l’application",
             "Parcours complet du tutoriel sur le patient fictif A01, remis à son état initial entre deux "
             "passages par le script de démonstration.", "Terminé"),
            ("Correction : unités à la validation",
             "Le médecin peut désormais corriger une valeur dans l’unité imprimée sur le document (ex. "
             "créatinine 0,94 mg/dL) ; conversion automatique vers l’unité de référence (9,4 mg/L) et bornes "
             "plausibles affichées dans les deux unités (décision T41, test automatisé ajouté).", "Terminé"),
            ("Limite documentée : assistant",
             "Une question hors sujet peut faire remonter des passages peu pertinents (similarité juste au-dessus "
             "du seuil de 0,83) ; limite consignée dans le rapport.", "Terminé"),
            ("Fiche technique",
             "Document de synthèse : architecture, technologies retenues et alternatives écartées, décisions "
             "clés, résultats chiffrés, limites et questions probables du jury.", "Terminé"),
            ("Visuels des maquettes",
             "Captures des 6 écrans de la maquette initiale, pour comparer conception et réalisation dans le "
             "rapport.", "Terminé"),
            ("Version finale",
             "147 tests automatisés au vert, application reconstruite, étiquetage de la version v1.0.", "Terminé"),
        ],
        "livrables": [
            "Tutoriel de recette (PDF).",
            "Fiche technique du projet (PDF).",
            "Version v1.0 de l’application, installable par une seule commande.",
        ],
        "difficultes": [
            "Confusion possible entre l’unité imprimée et l’unité de référence lors de la correction d’une "
            "valeur : corrigée par le choix de l’unité de saisie.",
            "Recette répétable : chaque passage modifie les données de démonstration ; remise à zéro par "
            "suppression du dossier et rechargement scripté.",
        ],
        "suivante": [
            "Soutenance du projet devant le jury.",
        ],
        "global": "Le projet est terminé : l’application a été recettée et corrigée, et l’ensemble des livrables "
        "est prêt pour la soutenance.",
    },
}

CSS = f"""
* {{ font-family: sans-serif; }}
body {{ font-size: 10pt; color: #222; }}
h1 {{ color: {VERT}; font-size: 21pt; font-weight: bold; margin: 4pt 0 0 0; }}
.sous {{ color: #555; font-size: 11.5pt; margin: 0; }}
h2 {{ color: {VERT}; font-size: 12pt; font-weight: bold; margin: 10pt 0 3pt 0;
      border-bottom: 1px solid {VERT}; }}
table {{ border-collapse: collapse; width: 100%; }}
td, th {{ border: 1px solid #ccc; padding: 3pt 5pt; vertical-align: top; font-size: 9.5pt; }}
.id td.k {{ background: #eef5f0; font-weight: bold; width: 32%; }}
th {{ color: {VERT}; font-weight: bold; text-align: left; }}
td.t {{ font-weight: bold; }}
p, li {{ margin: 2pt 0; }}
"""


def e(s):
    return html.escape(s)


def page_html(n, s):
    ident = [
        ("Filière", "5ème année Ingénierie Informatique et Réseaux (5IIR) – Option IA &amp; Data"),
        ("Groupe", "Groupe 3"),
        ("Étudiants", "Lamzouri Ishak – Amrani Ismail"),
        ("Encadrant", "M. Chergui Adil"),
        ("Année universitaire", "2026 / 2027"),
        ("Rapport", f"n°{n} – Semaine {n} (S{n})"),
        ("Date", e(s["date"])),
    ]
    rows = "".join(f'<tr><td class="k">{k}</td><td>{v}</td></tr>' for k, v in ident)
    work = "".join(f'<tr><td class="t">{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>'
                   for a, b, c in s["travaux"])

    def ul(items):
        return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

    return f"""
<img src="logoEmsi.jpeg" width="300" height="66"/>
<h1>RAPPORT D’AVANCEMENT HEBDOMADAIRE</h1>
<p class="sous">Projet de Fin d’Année (PFA) – MediMind AI</p>
<p class="sous">Plateforme de suivi longitudinal du patient respiratoire</p>
<br/>
<table class="id">{rows}</table>
<h2>1. Objectif de la semaine</h2><p>{e(s["objectif"])}</p>
<h2>2. Travaux réalisés</h2>
<table><tr><th width="24%">Tâche</th><th>Description</th><th width="12%">Statut</th></tr>{work}</table>
<h2>3. Livrables de la semaine</h2>{ul(s["livrables"])}
<h2>4. Difficultés rencontrées</h2>{ul(s["difficultes"])}
<h2>5. {"Planning de la semaine suivante (S" + str(n + 1) + ")" if f"S{n + 1}" in SEMAINES else "Suite"}</h2>{ul(s["suivante"])}
<h2>6. Avancement global</h2><p>{e(s["global"])}</p>
"""


def build(code):
    n = int(code[1:])
    s = SEMAINES[code]
    out = ICI / f"Rapport_avancement_{code}_MediMind_AI.pdf"
    story = fitz.Story(page_html(n, s), user_css=CSS, archive=fitz.Archive(str(ICI / "assets")))
    a4 = fitz.paging_rect if hasattr(fitz, "paging_rect") else fitz.paper_rect("a4")
    writer = fitz.DocumentWriter(str(out))
    more = True
    while more:
        dev = writer.begin_page(a4)
        more, _ = story.place(fitz.Rect(56, 34, a4.width - 56, a4.height - 50))
        story.draw(dev)
        writer.end_page()
    writer.close()

    doc = fitz.open(out)
    font = fitz.Font(fontfile="C:/Windows/Fonts/arial.ttf")
    for i, page in enumerate(doc):
        page.wrap_contents()  # DocumentWriter leaves a flipped matrix; isolate it before adding the footer
        y = a4.height - 25
        left = f"Rapport d’avancement n°{n} – MediMind AI"
        right = f"EMSI – 5IIR – Groupe 3 – 2026/2027 – Page {i + 1}"
        tw = fitz.TextWriter(page.rect, color=(0.4, 0.4, 0.4))
        tw.append((56, y), left, font=font, fontsize=8)
        tw.append((a4.width - 56 - font.text_length(right, 8), y), right, font=font, fontsize=8)
        tw.write_text(page)
    doc.set_metadata({"title": f"Rapport d’avancement n°{n} – MediMind AI",
                      "author": "Lamzouri Ishak, Amrani Ismail"})
    doc.saveIncr()
    print(out, doc.page_count, "page(s)")


# Calendrier : (rapport, date, phases de docs/ROADMAP.md présentées, intitulé)
CALENDRIER = [
    ("S1", "11/11", [0], "Cadrage, jeu de données, environnement"),
    ("S2", "18/11", [1, 2], "Données et socle applicatif"),
    ("S3", "25/11", [3, 4], "Ingestion ; courbes, tendances, alertes"),
    ("S4", "02/12", [5, 6], "Imagerie, fiche, tableau de bord (MVP)"),
    ("S5", "09/12", [7, 8, 9], "Compléments, qualité, évaluation finale"),
    ("S6", "16/12", [10], "Livrables et soutenance"),
    ("S7", "23/12", [], "Recette et version finale"),
]
NB_PHASES = 11  # phases 0 à 10 de la roadmap

DASH_CSS = """
:root { --bg:#f6f8f7; --card:#fff; --ink:#1d2421; --muted:#5f6b66; --line:#dfe6e2;
        --accent:#1b5e3a; --soft:#e6f1ea; --todo:#c9d3ce; }
@media (prefers-color-scheme: dark) { :root { --bg:#121614; --card:#1b201e; --ink:#e7ecea;
        --muted:#9aa7a1; --line:#2c3430; --accent:#5cbf86; --soft:#1f3328; --todo:#3a4440; } }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font:15px/1.5 system-ui, sans-serif; }
main { max-width:980px; margin:0 auto; padding:24px 16px 48px; }
header { display:flex; gap:16px; align-items:center; flex-wrap:wrap; }
header img { height:52px; background:#fff; padding:4px; border-radius:6px; }
h1 { margin:0; font-size:22px; color:var(--accent); } h2 { font-size:16px; margin:28px 0 10px; }
.muted { color:var(--muted); font-size:13px; }
.kpis { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:12px; margin-top:20px; }
.card { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px 16px; }
.big { font-size:28px; font-weight:700; color:var(--accent); font-variant-numeric:tabular-nums; }
.bar { height:8px; background:var(--todo); border-radius:4px; overflow:hidden; margin-top:8px; }
.bar > i { display:block; height:100%; background:var(--accent); }
.weeks { display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:8px; }
.week { border:1px solid var(--line); border-radius:10px; padding:10px 12px; background:var(--card); }
.week.done { border-color:var(--accent); }
.week.current { background:var(--soft); border:2px solid var(--accent); }
.week.todo { opacity:.6; }
.week b { display:block; } .tag { font-size:12px; font-weight:600; color:var(--accent); }
.week.todo .tag { color:var(--muted); }
table { width:100%; border-collapse:collapse; background:var(--card); border-radius:10px; overflow:hidden; }
th, td { text-align:left; padding:8px 10px; border-bottom:1px solid var(--line); vertical-align:top; }
th { font-size:13px; color:var(--muted); }
.st { white-space:nowrap; font-weight:600; color:var(--accent); }
.st.wip { color:#b26b00; }
ul { margin:0; padding-left:20px; }
.cols { display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:12px; }
"""


def tableau_de_bord(code):
    """Écrit Avancement.html : état d'avancement à la date du rapport `code`."""
    n = int(code[1:])
    s = SEMAINES[code]
    phases_faites = sum(len(p) for c, _, p, _ in CALENDRIER if int(c[1:]) <= n)
    pct = round(100 * phases_faites / NB_PHASES)
    faits = sum(1 for t in s["travaux"] if t[2] == "Terminé")
    semaines = ""
    for c, d, p, titre in CALENDRIER:
        k = int(c[1:])
        etat, tag = ("done", "Présenté") if k < n else ("current", "Dernier rapport") if k == n else ("todo", "Prévu")
        semaines += (f'<div class="week {etat}"><span class="tag">{tag}</span><b>{c} · {d}</b>'
                     f'{e(titre)}<div class="muted">{"Phase(s) " + ", ".join(map(str, p)) if p else "Recette"}</div></div>')
    travaux = "".join(
        f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td>'
        f'<td class="st{"" if c == "Terminé" else " wip"}">{e(c)}</td></tr>' for a, b, c in s["travaux"])

    def ul(items):
        return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

    page = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Avancement MediMind AI</title><style>{DASH_CSS}</style></head><body><main>
<header><img src="assets/logoEmsi.jpeg" alt="EMSI"><div><h1>Avancement du projet – MediMind AI</h1>
<div class="muted">État au rapport n°{n} ({e(s["date"])}) · Lamzouri Ishak – Amrani Ismail · Encadrant : M. Chergui Adil</div></div></header>
<section class="kpis">
<div class="card"><div class="muted">Semaine</div><div class="big">{n} / {len(CALENDRIER)}</div>
<div class="bar"><i style="width:{round(100 * n / len(CALENDRIER))}%"></i></div></div>
<div class="card"><div class="muted">Phases de la roadmap présentées</div><div class="big">{phases_faites} / {NB_PHASES} · {pct} %</div>
<div class="bar"><i style="width:{pct}%"></i></div></div>
<div class="card"><div class="muted">Tâches de la semaine terminées</div><div class="big">{faits} / {len(s["travaux"])}</div>
<div class="bar"><i style="width:{round(100 * faits / len(s["travaux"]))}%"></i></div></div>
</section>
<h2>Calendrier des rapports</h2><div class="weeks">{semaines}</div>
<h2>Objectif de la semaine {n}</h2><p>{e(s["objectif"])}</p>
<h2>Travaux réalisés</h2><table><tr><th>Tâche</th><th>Description</th><th>Statut</th></tr>{travaux}</table>
<div class="cols">
<div><h2>Livrables</h2><div class="card">{ul(s["livrables"])}</div></div>
<div><h2>Difficultés rencontrées</h2><div class="card">{ul(s["difficultes"])}</div></div>
</div>
<h2>Prévu la semaine suivante (S{n + 1})</h2><div class="card">{ul(s["suivante"])}</div>
<h2>Avancement global</h2><p>{e(s["global"])}</p>
</main></body></html>"""
    out = ICI / "Avancement.html"
    out.write_text(page, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    build(sys.argv[1].upper())
    tableau_de_bord(sys.argv[1].upper())
