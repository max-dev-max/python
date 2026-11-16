# QCM Annexe A4 : Modules et packaging


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 5 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Où Python regarde-t-il en premier lors d'un `import` ?

- A. Dans `sys.modules`, le cache des modules déjà chargés
- B. Dans site-packages
- C. Sur Internet
- D. Dans la bibliothèque standard

<details><summary>Réponse</summary> **A**. Un module déjà chargé n'est jamais relu, ce qui explique qu'une modification ne soit pas prise en compte sans redémarrage.</details>

---

## Q2
Dans `from monpkg.utils.strings import normaliser`, que désigne `strings` ?

- A. Un fichier `strings.py`
- B. Une fonction
- C. Une classe
- D. Un environnement

<details><summary>Réponse</summary> **A**. `monpkg` et `utils` sont des dossiers, `strings` un fichier, `normaliser` un nom défini dedans.</details>

---

## Q3
Quel fichier marque habituellement un dossier comme package ?

- A. `setup.py`
- B. `package.json`
- C. `__init__.py`
- D. `requirements.txt`

<details><summary>Réponse</summary> **C**. Sans lui, on obtient un *namespace package*, un cas plus particulier.</details>

---

## Q4
Quel est l'avantage de `pip install -e .` ?

- A. L'installation est plus sécurisée
- B. Il n'installe aucune dépendance
- C. Il crée un environnement virtuel
- D. Tes modifications sont visibles sans réinstaller

<details><summary>Réponse</summary> **D**. `-e` crée un simple lien vers tes fichiers, au lieu d'une copie.</details>

---

## Q5
Dans un `pyproject.toml`, où déclare-t-on les dépendances ?

- A. Dans `dependencies`, sous `[project]`
- B. Dans `[build-system]` uniquement
- C. Dans `[tool.ruff]`
- D. Dans `[dependencies.python]`

<details><summary>Réponse</summary> **A**. `[build-system]` décrit l'outil de construction du package, pas ce dont il a besoin pour fonctionner.</details>

---

