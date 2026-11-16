# Projet P3 : Suite de tests pytest complète


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, annexe, projet P3*
>
> **Il faut avoir vu :** annexes A4 et A8

## Pourquoi ce projet ?

Écrire des tests pour du code existant est souvent le meilleur moyen de le comprendre, et d'y trouver des bugs.

## Objectif

Pour le module `monpkg` du projet P1, écris au moins 10 tests pytest avec fixtures, paramétrage et un mock. Vise 100 % de couverture (`pytest --cov`).

## Exemple attendu

```text
$ pytest --cov=monpkg
========= 12 passed in 0.08s =========
TOTAL      24      0   100%
```

## Étapes conseillées

1. Liste les comportements à vérifier, y compris les cas limites.
2. Écris les tests les plus simples, puis factorise avec `parametrize`.
3. Ajoute une fixture partagée dans `conftest.py`.
4. Ajoute à `monpkg` une fonction qui appelle une API, et teste-la avec `patch`.
5. Lance la couverture, et regarde les lignes jamais exécutées.

## Indice

Une couverture de 100 % ne prouve pas que tout marche : regarde ce que tes `assert` contrôlent. Casse volontairement une fonction : un test doit échouer.

## Livrables

- Le code Python
- Les tests `pytest`
- `requirements.txt`
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage
- **Tests** : des tests pytest qui passent et qui contrôlent les résultats
- **Qualité** : `ruff check` ne signale rien de critique

## Pour aller plus loin

Mets en place `pre-commit` pour lancer `ruff` et `mypy` à chaque commit.
