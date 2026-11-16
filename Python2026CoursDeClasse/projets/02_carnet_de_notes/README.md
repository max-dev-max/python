# Projet 02 : Carnet de notes


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, projet 02*
>
> **Il faut avoir vu :** chapitres 1 et 2 (après la séance 6)

## Pourquoi ce projet ?

Choisir la bonne structure de données, c'est la moitié du travail. Ici, un dictionnaire de listes rend tout le programme simple.

## Objectif

Écris un programme `carnet.py` qui gère les notes d'une classe, avec un menu : ajouter une note, afficher les notes d'un étudiant, afficher la moyenne de chacun, afficher le meilleur étudiant, quitter.

## Exemple attendu

```text
1. Ajouter une note
2. Voir un étudiant
3. Moyennes
4. Meilleur étudiant
5. Quitter
Ton choix : 1
Nom : Alice
Note : 14
Note ajoutée.
Ton choix : 3
Alice : 14.0
Bob : 11.5
```

## Étapes conseillées

1. Décide de ta structure : `carnet = {"Alice": [14, 16], "Bob": [11, 12]}`.
2. Écris une fonction par action : `ajouter_note(carnet, nom, note)`, `moyenne(notes)`, `meilleur(carnet)`.
3. Teste ces fonctions à la main, avec un petit carnet écrit dans le code.
4. Écris le menu avec `while` et `input`.
5. Vérifie les cas pénibles : un étudiant inconnu, un étudiant sans note, un carnet vide.

## Indice

`carnet.get(nom, [])` évite la `KeyError` pour un étudiant inconnu. Pour ajouter une note à un nouvel étudiant : regarde d'abord si son nom est `in carnet`.

## Livrables

- Le code Python
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage

## Pour aller plus loin

Affiche le classement complet, du meilleur au moins bon. Au chapitre 3, tu pourras enregistrer le carnet dans un fichier JSON, pour qu'il survive à la fermeture du programme.
