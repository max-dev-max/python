# Projet 03 : Validateur de fichier CSV


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, projet 03*
>
> **Il faut avoir vu :** chapitres 1 à 3 (après la séance 7)

## Pourquoi ce projet ?

Un fichier de données réel contient toujours des erreurs. Un bon outil les signale **toutes** d'un coup, et ne s'arrête pas à la première.

## Objectif

Écris un programme `valider.py` qui lit un fichier CSV d'utilisateurs (`nom`, `email`, `age`), vérifie chaque ligne, et écrit un rapport lisible dans `rapport.txt`.

## Exemple attendu

```text
Rapport de validation

Ligne 3 : email invalide (bob.example)
Ligne 5 : age invalide (-2)
Ligne 5 : nom manquant
Ligne 7 : age invalide (abc)

4 erreurs sur 10 lignes.
```

## Étapes conseillées

1. Crée à la main un petit fichier `utilisateurs.csv`, avec des erreurs volontaires.
2. Lis-le avec `csv.DictReader`, et affiche chaque ligne.
3. Écris une fonction par règle : `nom_valide(nom)`, `email_valide(email)`, `age_valide(age)`.
4. Écris `verifier_ligne(ligne)`, qui renvoie la liste des erreurs de cette ligne.
5. Rassemble les erreurs, avec le numéro de ligne, puis écris le rapport.
6. Fais en sorte qu'un fichier absent affiche un message clair, et ne provoque pas de plantage.

## Indice

`enumerate(csv.DictReader(f), start=2)` donne le numéro de ligne dans le fichier. Pour l'âge, `try` / `except ValueError` autour de `int(age)`. Pour l'e-mail, une règle simple suffit : `"@" in email`.

## Livrables

- Le code Python
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage

## Pour aller plus loin

Écris aussi un fichier `propre.csv`, qui ne contient que les lignes valides. Un rapport au format JSON serait lui aussi facile à ajouter.
