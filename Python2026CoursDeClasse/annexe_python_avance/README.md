# Annexe : Python avancé

> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06

Cette annexe n'est pas au programme des 12 séances. Elle s'adresse aux étudiants qui veulent aller plus loin, en autonomie, ou à un éventuel module de suite. Chaque partie indique ses prérequis dans le parcours principal.

| Partie | Thème | Il faut avoir vu |
|---|---|---|
| [A1](A1_fonctions_avancees/) | Portée, closures, `*args`, `lambda`, `partial`, décorateurs | Chapitre 1 |
| [A2](A2_objets_avances/) | Variables de classe, MRO, méthodes spéciales, `@dataclass`, `ABC`, `Protocol` | Chapitre 4 |
| [A3](A3_structures_avancees/) | Notation O, copies profondes, générateurs, `itertools`, `collections` | Chapitre 2 |
| [A4](A4_modules_packaging/) | `sys.path`, packages, imports circulaires, `pyproject.toml` | Chapitre 5 |
| [A5](A5_fichiers_avances/) | TOML, YAML, écrire un context manager | Chapitre 3 |
| [A6](A6_erreurs_logging_debug/) | Hiérarchie des exceptions, exception groups, `logging`, `pdb` | Chapitre 3 |
| [A7](A7_concurrence/) | GIL, threads, processus, `asyncio` | Chapitres 1 à 5 |
| [A8](A8_tests_qualite/) | `parametrize`, fixtures, mocks, `mypy`, `ruff` | Chapitre 5 |
| [A9](A9_python_moderne/) | Versions de Python, annotations de types, `dataclass`, `match` | Chapitres 1 à 4 |

Chaque dossier de partie contient ses notebooks et ses slides. Les QCM sont dans [`qcm/`](qcm/). Sept projets sont proposés dans [`projets/`](projets/) :

| Projet | Sujet | Il faut avoir vu |
|---|---|---|
| P1 | Mini-package installable | Chapitre 5, A4 |
| P2 | Logger configurable | A6 |
| P3 | Suite de tests `pytest` complète | A4, A8 |
| P4 | Web scraper asynchrone | A7, A8 |
| P5 | Mini-ORM SQLite | A2, A8 |
| P6 | Validateur CSV avec exception groups | A6, A8 |
| P7 | Décorateur `@retry` avec backoff | A1, A8 |
