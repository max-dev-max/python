# Apprendre Python

Ce dossier rassemble des exercices personnels, un parcours de cours Python sous forme de notebooks et de supports PDF, ainsi que des projets pratiques. Le contenu est principalement en français.

## Pour commencer

Si tu débutes, suis les chapitres de `Python2026` dans l'ordre, en commençant par le [chapitre 1](Python2026/chapitre_01_premiers_pas/). Chaque chapitre contient des notebooks Jupyter et, pour les chapitres 1 à 8, un support PDF.

Pour exécuter un script Python depuis un terminal :

```bash
python hello.py
```

Pour travailler avec les notebooks, installe JupyterLab dans un environnement virtuel puis ouvre-le depuis le dossier du projet :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install jupyterlab
jupyter lab
```

Sous Windows, active l'environnement avec `.venv\Scripts\activate` et utilise `python` à la place de `python3` si nécessaire. Certains notebooks demandent des bibliothèques supplémentaires, notamment NumPy, pandas, requests ou pytest. Installe-les au moment d'aborder les chapitres concernés. Les notebooks avancés peuvent aussi utiliser des outils comme PyYAML, mypy et Ruff.

## Parcours principal — `Python2026`

| Chapitre | Contenu | Ressources |
|---|---|---|
| 1. Premiers pas | Environnement, notebooks, variables, texte, conditions, boucles, fonctions et erreurs | [Notebooks](Python2026/chapitre_01_premiers_pas/) · [PDF](Python2026/chapitre_01_premiers_pas/chapitre_01_premiers_pas.pdf) |
| 2. Structures de données | Listes, tuples, dictionnaires, ensembles et compréhensions | [Notebooks](Python2026/chapitre_02_structures_de_donnees/) · [PDF](Python2026/chapitre_02_structures_de_donnees/chapitre_02_structures_de_donnees.pdf) |
| 3. Fichiers et exceptions | Fichiers texte, CSV, JSON et gestion des erreurs | [Notebooks](Python2026/chapitre_03_fichiers_exceptions/) · [PDF](Python2026/chapitre_03_fichiers_exceptions/chapitre_03_fichiers_exceptions.pdf) |
| 4. Classes | Classes, objets, composition et héritage | [Notebooks](Python2026/chapitre_04_classes/) · [PDF](Python2026/chapitre_04_classes/chapitre_04_classes.pdf) |
| 5. Modules, environnements et tests | Imports, environnements virtuels, pip et premiers tests | [Notebooks](Python2026/chapitre_05_modules_venv_tests/) · [PDF](Python2026/chapitre_05_modules_venv_tests/chapitre_05_modules_venv_tests.pdf) |
| 6. NumPy | Tableaux, sélection et calculs vectorisés | [Notebooks](Python2026/chapitre_06_numpy/) · [PDF](Python2026/chapitre_06_numpy/chapitre_06_numpy.pdf) |
| 7. pandas et requests | Manipulation et analyse de tableaux, CSV et appels d'API | [Notebooks](Python2026/chapitre_07_pandas_requests/) · [PDF](Python2026/chapitre_07_pandas_requests/chapitre_07_pandas_requests.pdf) |
| 8. Projet de synthèse | Analyse de ventes à partir d'un CSV, avec tests | [Notebook et données](Python2026/chapitre_08_projet_synthese/) · [PDF](Python2026/chapitre_08_projet_synthese/chapitre_08_projet_synthese.pdf) |

Des [QCM pratiques](Python2026/qcm_pratique/) accompagnent les chapitres 1 à 7.

### Projets du parcours principal

Les consignes sont dans le README de chaque projet :

1. [Calculatrice](Python2026/projets/01_calculatrice/README.md)
2. [Carnet de notes](Python2026/projets/02_carnet_de_notes/README.md)
3. [Validateur de fichier CSV](Python2026/projets/03_validateur_csv/README.md)
4. [Mini-bibliothèque](Python2026/projets/04_mini_bibliotheque/README.md)
5. [Refactoring d'un script existant](Python2026/projets/05_refactoring_legacy/README.md)
6. [Pipeline de l'API au CSV](Python2026/projets/06_pipeline_etl/README.md)

## Annexe — Python avancé

L'[annexe](Python2026/annexe_python_avance/README.md) est destinée à celles et ceux qui ont déjà parcouru les notions correspondantes du cours principal. Elle propose neuf thèmes, des notebooks, des PDF et des [QCM](Python2026/annexe_python_avance/qcm/) :

| Partie | Thèmes |
|---|---|
| [A1 — Fonctions avancées](Python2026/annexe_python_avance/A1_fonctions_avancees/) | Portée, closures, fonctions d'ordre supérieur et décorateurs |
| [A2 — Objets avancés](Python2026/annexe_python_avance/A2_objets_avances/) | Héritage, méthodes spéciales, dataclasses, ABC et Protocol |
| [A3 — Structures avancées](Python2026/annexe_python_avance/A3_structures_avancees/) | Complexité, copies, générateurs, itertools et collections |
| [A4 — Modules et packaging](Python2026/annexe_python_avance/A4_modules_packaging/) | Imports, packages et pyproject.toml |
| [A5 — Fichiers avancés](Python2026/annexe_python_avance/A5_fichiers_avances/) | TOML, YAML et gestionnaires de contexte |
| [A6 — Erreurs et débogage](Python2026/annexe_python_avance/A6_erreurs_logging_debug/) | Exceptions avancées, logging et débogage |
| [A7 — Concurrence](Python2026/annexe_python_avance/A7_concurrence/) | Threads, processus et asyncio |
| [A8 — Tests et qualité](Python2026/annexe_python_avance/A8_tests_qualite/) | pytest, fixtures, mocks, mypy et Ruff |
| [A9 — Python moderne](Python2026/annexe_python_avance/A9_python_moderne/) | Versions, annotations de types, dataclasses et pattern matching |

Sept projets complètent cette annexe : [mini-package](Python2026/annexe_python_avance/projets/P1_mini_package/README.md), [logger configurable](Python2026/annexe_python_avance/projets/P2_logger_configurable/README.md), [suite de tests pytest](Python2026/annexe_python_avance/projets/P3_suite_tests_pytest/README.md), [scraper asynchrone](Python2026/annexe_python_avance/projets/P4_scraper_async/README.md), [mini-ORM SQLite](Python2026/annexe_python_avance/projets/P5_mini_orm_sqlite/README.md), [validateur CSV avec groupes d'exceptions](Python2026/annexe_python_avance/projets/P6_validateur_exception_groups/README.md) et [décorateur retry](Python2026/annexe_python_avance/projets/P7_decorateur_retry/README.md).

## Exercices et autres ressources

- [Notebook semaine 1](semaine1.ipynb) : scripts de la racine et projet de gestion d'inventaire.
- [Notebook semaine 2](semaine2.ipynb) : scripts du dossier `semaine2/`.
- Les scripts `.py` à la racine sont des exercices courts sur les variables, les calculs, les fonctions, les nombres premiers, les listes et les notes.
- Le dossier [`projet semaine 1`](<projet semaine 1/>) contient une application console de gestion d'inventaire.
- [`cours_python/entrainement.ipynb`](cours_python/entrainement.ipynb) est un notebook d'entraînement séparé.
- [`Python 1 Month Program.pdf`](<Python 1 Month Program.pdf>) propose un programme d'étude sur 30 jours, des bases de Python jusqu'à un projet final.
# python
