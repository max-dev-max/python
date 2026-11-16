# Projet 04 : Mini-bibliothèque


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, projet 04*
>
> **Il faut avoir vu :** chapitres 1 à 4 (après la séance 8)

## Pourquoi ce projet ?

Des livres, des membres, des emprunts : c'est le cas parfait pour des classes. Chaque objet garde ses données et sait ce qu'il peut faire.

## Objectif

Écris un fichier `bibliotheque.py`, avec une classe `Livre`, une classe `Membre` et une classe `Bibliotheque`, qui permet d'ajouter des livres, d'emprunter, de rendre, et de chercher par auteur.

## Exemple attendu

```text
b = Bibliotheque()
b.ajouter(Livre("Une si longue lettre", "Bâ"))
ana = Membre("Ana")
b.emprunter("Une si longue lettre", ana)
print(b.disponibles())
# []
b.emprunter("Une si longue lettre", Membre("Bob"))
# ValueError : ce livre est déjà emprunté
```

## Étapes conseillées

1. Écris `Livre` : un titre, un auteur, et un attribut `emprunteur` qui vaut `None` au départ. Ajoute `__str__`.
2. Écris `Membre` : un nom, et la liste des livres qu'il a empruntés.
3. Écris `Bibliotheque` : une liste de livres, avec `ajouter`, `chercher_par_auteur` et `disponibles`.
4. Ajoute `emprunter(titre, membre)` et `rendre(titre)`. Lève une `ValueError` pour un livre inconnu ou déjà emprunté.
5. Écris un petit scénario à la fin du fichier, pour vérifier que tout fonctionne.

## Indice

Une `Bibliotheque` **a des** livres (composition) : ce n'est pas de l'héritage. Commence par faire marcher `Livre` tout seul, avant de passer aux autres classes.

## Livrables

- Le code Python
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage

## Pour aller plus loin

Limite un membre à 3 emprunts. Enregistre la bibliothèque dans un fichier JSON, et recharge-la au démarrage.
