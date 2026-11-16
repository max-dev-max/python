# Projet 01 : Calculatrice


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, projet 01*
>
> **Il faut avoir vu :** chapitre 1 (après la séance 4)

## Pourquoi ce projet ?

Ton premier vrai programme : il pose des questions, décide, répète, et ne plante pas. Il réunit tout ce que tu as appris au chapitre 1.

## Objectif

Écris un programme `calc.py` qui demande un nombre, une opération (`+`, `-`, `*`, `/`), puis un second nombre, et qui affiche le résultat. Il recommence jusqu'à ce que l'utilisateur tape `q`.

## Exemple attendu

```text
Premier nombre (ou q pour quitter) : 2
Opération : +
Second nombre : 3
Résultat : 5.0

Premier nombre (ou q pour quitter) : 5
Opération : /
Second nombre : 0
Erreur : division par zéro

Premier nombre (ou q pour quitter) : q
Au revoir !
```

## Étapes conseillées

1. Écris une fonction `calculer(a, operation, b)`, qui renvoie le résultat. Teste-la à la main, sans `input`.
2. Traite la division par zéro avec un simple `if`, qui renvoie un message.
3. Traite aussi le cas d'une opération inconnue.
4. Ajoute les `input`, pour une seule opération.
5. Ajoute la boucle `while`, et la sortie avec `q`.

## Indice

Un fichier `.py` se lance dans le terminal : `python calc.py`. N'oublie pas que `input` renvoie toujours du texte : `float(...)` pour calculer. Si l'utilisateur tape autre chose qu'un nombre, le programme s'arrêtera sur une `ValueError` : c'est normal pour l'instant, tu sauras le gérer au chapitre 3.

## Livrables

- Le code Python
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage

## Pour aller plus loin

Ajoute la puissance et le reste. Garde les 5 derniers calculs, et affiche-les quand l'utilisateur tape `h`, après avoir vu les listes.
