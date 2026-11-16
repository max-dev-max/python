# QCM Annexe A2 : Objets avancés


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Dans une méthode, que désigne `self` ?

- A. La classe elle-même
- B. L'objet sur lequel la méthode est appelée
- C. Le module courant
- D. La classe parente

<details><summary>Réponse</summary> **B**. `c.crediter(50)` revient à `Compte.crediter(c, 50)`.</details>

---

## Q2
Qu'affiche ce code ?

```python
class Compte:
    taux = 0.1

a = Compte()
b = Compte()
a.taux = 0.5
print(b.taux)
```

- A. 0.5
- B. `None`
- C. 0.1
- D. Une erreur est levée

<details><summary>Réponse</summary> **C**. `a.taux = 0.5` crée un attribut propre à `a`. `b` lit toujours celui de la classe.</details>

---

## Q3
À quoi sert `super().__init__(...)` dans une classe fille ?

- A. À créer une nouvelle classe
- B. À supprimer la méthode de la classe parente
- C. À rendre la classe abstraite
- D. À exécuter le constructeur de la classe parente

<details><summary>Réponse</summary> **D**. On réutilise l'initialisation du parent au lieu de la recopier.</details>

---

## Q4
Qu'affiche ce code ?

```python
class A:
    def saluer(self): return "A"
class B(A):
    def saluer(self): return "B"
class C(A):
    def saluer(self): return "C"
class D(B, C):
    pass

print(D().saluer())
```

- A. B
- B. A
- C. C
- D. D

<details><summary>Réponse</summary> **A**. L'ordre de recherche (MRO) est D, B, C, A : Python s'arrête à B.</details>

---

## Q5
Une `Voiture` possède un `Moteur` qu'on veut pouvoir remplacer. Quelle conception choisir ?

- A. `class Voiture(Moteur)`
- B. `class Moteur(Voiture)`
- C. Un attribut `self.moteur` dans `Voiture`
- D. Une variable globale `moteur`

<details><summary>Réponse</summary> **C**. Une voiture « a un » moteur, elle n'« est » pas un moteur : c'est de la composition.</details>

---

## Q6
Que faut-il écrire dans une classe pour que `v1 + v2` fonctionne sur ses objets ?

- A. `__plus__`
- B. `__add__`
- C. `__sum__`
- D. `__iadd__` uniquement

<details><summary>Réponse</summary> **B**. Python traduit `v1 + v2` en `v1.__add__(v2)`.</details>

---

## Q7
Une classe ne définit ni `__str__` ni `__repr__`. Qu'affiche `print(obj)` ?

- A. Une erreur
- B. Les attributs de l'objet
- C. `None`
- D. Un texte du type `<__main__.Vecteur object at 0x...>`

<details><summary>Réponse</summary> **D**. C'est l'affichage par défaut. Définir `__repr__` le rend utile.</details>

---

## Q8
Parmi ces méthodes, laquelle `@dataclass` ne génère-t-il PAS par défaut ?

- A. `__lt__`
- B. `__init__`
- C. `__repr__`
- D. `__eq__`

<details><summary>Réponse</summary> **A**. Il faut `order=True` pour obtenir `__lt__` et pouvoir trier les objets.</details>

---

## Q9
`Forme` hérite de `ABC` et déclare une méthode `@abstractmethod`. Que fait `Forme()` ?

- A. Il crée un objet vide
- B. Il renvoie `None`
- C. Il lève `TypeError`
- D. Il crée la méthode manquante

<details><summary>Réponse</summary> **C**. Une classe abstraite ne peut pas être instanciée tant qu'une méthode abstraite n'est pas écrite.</details>

---

## Q10
`Cercle` possède une méthode `aire()` mais n'hérite pas de `Mesurable(Protocol)`. Que répond mypy si on passe un `Cercle` là où `Mesurable` est attendu ?

- A. Erreur : il faut hériter de `Mesurable`
- B. Aucune erreur : la forme de l'objet suffit
- C. Erreur : `Protocol` n'existe qu'à l'exécution
- D. Il exige une classe abstraite

<details><summary>Réponse</summary> **B**. C'est le duck typing statique : seule compte la présence de la méthode.</details>

---

