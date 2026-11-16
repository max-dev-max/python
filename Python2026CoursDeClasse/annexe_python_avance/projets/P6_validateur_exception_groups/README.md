# Projet P6 : Validateur CSV avec exception groups


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, annexe, projet P6*
>
> **Il faut avoir vu :** annexes A6 et A8

## Pourquoi ce projet ?

Le projet 3 du parcours principal renvoyait une liste de messages. Ici, chaque erreur devient une vraie exception, que le code appelant peut traiter par type.

## Objectif

Reprends le validateur du projet 3. Lève un `ExceptionGroup` qui agrège toutes les erreurs, traite-le avec `except*`, et produis un rapport Markdown.

## Exemple attendu

```text
# Rapport de validation

- Ligne 3 : email invalide 'bob.example'
- Ligne 5 : age négatif (-2)
- Ligne 5 : nom manquant

**3 erreurs sur 10 lignes.**
```

## Étapes conseillées

1. Crée tes exceptions : `class EmailInvalide(ValueError)`, en gardant le numéro de ligne dans le message.
2. Écris une fonction de validation par règle, qui lève une exception précise.
3. Rassemble les erreurs d'une ligne, puis de tout le fichier, dans un `ExceptionGroup`.
4. Traite le groupe avec `except*`, et génère le rapport.
5. Écris des tests, avec la fixture `tmp_path`.

## Indice

Commence avec un petit fichier CSV de test, qui contient une erreur de chaque type.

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

Rends les règles configurables à partir d'un fichier TOML (annexe A5).
