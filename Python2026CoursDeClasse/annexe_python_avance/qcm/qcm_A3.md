# QCM Annexe A3 : Structures avancées


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 6 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Quel est le coût de `x in ma_liste` ?

- A. O(n)
- B. O(1)
- C. O(n²)
- D. Il ne dépend que de la valeur de `x`

<details><summary>Réponse</summary> **A**. Il faut parcourir la liste : deux fois plus de données, deux fois plus long.</details>

---

## Q2
Pourquoi ne peut-on pas utiliser une liste comme clé de dictionnaire ?

- A. Elle est trop longue
- B. Elle n'a pas de nom
- C. Elle n'est pas triée
- D. Elle peut changer, donc son hash ne serait pas stable

<details><summary>Réponse</summary> **D**. Une clé doit être immuable : texte, nombre, tuple.</details>

---

## Q3
Qu'affiche ce code ?

```python
a = [[1], [2]]
b = a.copy()
b[0].append(9)
print(a)
```

- A. `[[1], [2]]`
- B. `[[1, 9], [2]]`
- C. `[[1], [2], 9]`
- D. `[[9], [2]]`

<details><summary>Réponse</summary> **B**. Une copie superficielle partage ses sous-listes avec l'original.</details>

---

## Q4
Qu'affiche ce code ?

```python
print(["pair" if n % 2 == 0 else "impair" for n in [1, 2]])
```

- A. `['pair', 'impair']`
- B. `['pair']`
- C. `['impair', 'pair']`
- D. `['impair']`

<details><summary>Réponse</summary> **C**. `A if c else B` devant le `for` choisit une valeur pour chaque élément.</details>

---

## Q5
Qu'affiche ce code ?

```python
gen = (x for x in range(3))
print(list(gen), list(gen))
```

- A. `[0, 1, 2] []`
- B. `[0, 1, 2] [0, 1, 2]`
- C. `[] []`
- D. Une erreur est levée

<details><summary>Réponse</summary> **A**. Un générateur s'épuise après un seul parcours.</details>

---

## Q6
Que faut-il faire avant d'utiliser `itertools.groupby` ?

- A. Convertir en ensemble
- B. Rien de particulier
- C. Trier selon la même clé
- D. Inverser la liste

<details><summary>Réponse</summary> **C**. `groupby` ne regroupe que les éléments consécutifs.</details>

---

