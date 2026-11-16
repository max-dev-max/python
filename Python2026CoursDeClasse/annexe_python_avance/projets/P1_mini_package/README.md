# Projet P1 : Mini-package installable


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, annexe, projet P1*
>
> **Il faut avoir vu :** chapitre 5, annexe A4

## Pourquoi ce projet ?

Importer ton code depuis n'importe quel dossier, comme NumPy : c'est ce qui sépare un script d'un outil réutilisable.

## Objectif

Crée un package `monpkg` avec `pyproject.toml` (hatchling), une fonction `monpkg.greet(name)`, et installe-le en mode editable. Vérifie qu'il s'importe depuis n'importe où.

## Exemple attendu

```text
$ cd /un/autre/dossier
$ python -c "import monpkg; print(monpkg.greet('Alice'))"
Bonjour Alice !
```

## Étapes conseillées

1. Crée un environnement virtuel, et active-le.
2. Crée la structure `src/monpkg/__init__.py`, `src/monpkg/core.py` et `pyproject.toml`.
3. Écris `greet` dans `core.py`, et expose-la dans `__init__.py`.
4. Lance `pip install -e .`, puis teste depuis un autre dossier.
5. Modifie le message de `greet` et vérifie que le changement est visible sans réinstaller.

## Indice

Le notebook `A4_modules_packaging/02_packages_pyproject.ipynb` contient un `pyproject.toml` complet.

## Livrables

- Le code Python
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage

## Pour aller plus loin

Ajoute une commande dans le terminal via `[project.scripts]` : `saluer Alice`.
