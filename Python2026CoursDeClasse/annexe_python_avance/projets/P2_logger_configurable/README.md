# Projet P2 : Logger configurable


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, annexe, projet P2*
>
> **Il faut avoir vu :** annexe A6

## Pourquoi ce projet ?

Tous les vrais programmes ont besoin de journaux. Une fois écrite, cette fonction te suivra dans tous tes projets.

## Objectif

Écris une fonction `setup_logger(name, level, fichier)` qui retourne un logger configuré : console et fichier, rotation à 5 Mo, 3 sauvegardes, horodatage au format ISO. Démontre-le dans un script qui journalise à 3 niveaux différents.

## Exemple attendu

```text
2026-11-06T10:15:02 [INFO] app: Démarrage
2026-11-06T10:15:02 [WARNING] app: Espace disque faible
2026-11-06T10:15:03 [ERROR] app: Fichier introuvable
```

## Étapes conseillées

1. Commence par un logger qui écrit dans la console.
2. Ajoute un `RotatingFileHandler`.
3. Choisis un format, avec `datefmt="%Y-%m-%dT%H:%M:%S"`.
4. Vérifie qu'appeler deux fois `setup_logger` ne double pas les messages.

## Indice

Si les messages apparaissent en double, regarde `logger.handlers` et `logger.propagate` (annexe A6, notebook 02).

## Livrables

- Le code Python
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage

## Pour aller plus loin

Écris les journaux au format JSON, une ligne par message.
