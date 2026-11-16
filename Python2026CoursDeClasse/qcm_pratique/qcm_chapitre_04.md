# QCM Chapitre 04 : Les classes


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Quand la méthode `__init__` est-elle appelée ?

- A. À chaque appel de méthode
- B. Quand on crée un objet
- C. Quand on affiche l'objet
- D. À la fin du programme

<details><summary>Réponse</summary> **B**. `Compte("Alice", 100)` crée l'objet, et appelle automatiquement `__init__`.</details>

---

## Q2
Dans une méthode, que désigne `self` ?

- A. La classe parente
- B. Le module courant
- C. La classe elle-même
- D. L'objet sur lequel la méthode est appelée

<details><summary>Réponse</summary> **D**. `c.crediter(50)` revient à `Compte.crediter(c, 50)`.</details>

---

## Q3
Quelle ligne, dans `__init__`, range le nom dans l'objet ?

- A. `self.nom = nom`
- B. `nom = self`
- C. `nom = nom`
- D. `return nom`

<details><summary>Réponse</summary> **A**. Sans `self.`, ce serait une variable locale, perdue à la fin de la fonction.</details>

---

## Q4
Qu'affiche ce code ?

```python
class Compteur:
    def __init__(self):
        self.valeur = 0

    def ajouter(self):
        self.valeur = self.valeur + 1

a = Compteur()
b = Compteur()
a.ajouter()
a.ajouter()
b.ajouter()
print(a.valeur)
```

- A. 3
- B. 1
- C. 2
- D. 0

<details><summary>Réponse</summary> **C**. Chaque objet a ses propres valeurs : `b` n'a aucun effet sur `a`.</details>

---

## Q5
Une méthode est écrite `def crediter(montant):`, sans `self`. Que se passe-t-il pour `c.crediter(50)` ?

- A. Une `TypeError` : Python passe aussi l'objet
- B. Ça marche normalement
- C. La valeur est ignorée
- D. Rien, Python ajoute `self` tout seul

<details><summary>Réponse</summary> **A**. L'objet est passé en premier, et la méthode ne prévoit qu'un seul paramètre.</details>

---

## Q6
Une classe ne définit pas `__str__`. Qu'affiche `print(obj)` ?

- A. Une erreur
- B. Les attributs de l'objet
- C. `None`
- D. Un texte du type `<__main__.Compte object at 0x...>`

<details><summary>Réponse</summary> **D**. C'est l'affichage par défaut. `__str__` le rend utile.</details>

---

## Q7
Que doit faire la méthode `__str__` ?

- A. Afficher le texte avec `print`
- B. Renvoyer un texte avec `return`
- C. Modifier l'objet
- D. Créer un autre objet

<details><summary>Réponse</summary> **B**. C'est `print` qui se charge ensuite de l'afficher.</details>

---

## Q8
À quoi sert `super().__init__(...)` dans une classe fille ?

- A. À créer une nouvelle classe
- B. À supprimer la méthode de la classe parente
- C. À exécuter le constructeur de la classe parente
- D. À rendre la classe privée

<details><summary>Réponse</summary> **C**. On réutilise l'initialisation du parent au lieu de la recopier.</details>

---

## Q9
Qu'affiche ce code ?

```python
class Animal:
    def parler(self):
        return "..."

class Chien(Animal):
    def parler(self):
        return "Wouf"

class Chat(Animal):
    pass

print(Chien().parler(), Chat().parler())
```

- A. Wouf ...
- B. ... ...
- C. Wouf Wouf
- D. Une erreur est levée

<details><summary>Réponse</summary> **A**. `Chien` remplace la méthode, et `Chat` hérite de celle d'`Animal`.</details>

---

## Q10
Une promotion contient des étudiants. Quelle conception choisir ?

- A. `class Promotion(Etudiant)`
- B. `class Etudiant(Promotion)`
- C. Une variable globale
- D. Un attribut `self.etudiants`, qui est une liste d'`Etudiant`

<details><summary>Réponse</summary> **D**. Une promotion « a des » étudiants, elle n'« est » pas un étudiant : c'est de la composition.</details>

---

