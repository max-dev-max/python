# QCM Chapitre 06 : NumPy


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Qu'affiche ce code ?

```python
import numpy as np
print(np.array([1, 2, 3]) * 2)
```

- A. `[1 2 3 1 2 3]`
- B. `[2 4 6]`
- C. `[3 4 5]`
- D. Une erreur est levée

<details><summary>Réponse</summary> **B**. NumPy applique l'opération à chaque élément : c'est la vectorisation.</details>

---

## Q2
Qu'affiche ce code ?

```python
print([1, 2, 3] * 2)
```

- A. `[1, 2, 3, 1, 2, 3]`
- B. `[2, 4, 6]`
- C. `[3, 4, 5]`
- D. `12`

<details><summary>Réponse</summary> **A**. Sur une liste Python, `*` répète la liste. C'est tout le contraire de NumPy.</details>

---

## Q3
Que donne `np.arange(20).reshape(4, 5).shape` ?

- A. `(5, 4)`
- B. `(20,)`
- C. `(4, 5)`
- D. `20`

<details><summary>Réponse</summary> **C**. `shape` s'écrit `(lignes, colonnes)`.</details>

---

## Q4
Qu'affiche ce code ?

```python
import numpy as np
m = np.arange(20).reshape(4, 5)
print(m[1, 2])
```

- A. 2
- B. 12
- C. 6
- D. 7

<details><summary>Réponse</summary> **D**. Ligne 1 (5, 6, 7, 8, 9), colonne 2 : 7.</details>

---

## Q5
Que sélectionne `m[:, 2]` ?

- A. La colonne 2
- B. La ligne 2
- C. Les deux premières lignes
- D. La dernière valeur

<details><summary>Réponse</summary> **A**. Le `:` veut dire « toutes les lignes ».</details>

---

## Q6
Qu'affiche ce code ?

```python
import numpy as np
notes = np.array([12, 5, 18])
print((notes >= 10).sum())
```

- A. 35
- B. 2
- C. 30
- D. 1

<details><summary>Réponse</summary> **B**. Le masque vaut `[True, False, True]`, et `True` compte pour 1.</details>

---

## Q7
Avec une matrice `m` de forme `(4, 5)`, quelle est la forme de `m.sum(axis=0)` ?

- A. `(4,)`
- B. `(4, 5)`
- C. `(5,)`
- D. Un seul nombre

<details><summary>Réponse</summary> **C**. `axis=0` fait disparaître l'axe des lignes : il reste une somme par colonne.</details>

---

## Q8
Qu'affiche ce code ?

```python
import numpy as np
print(np.array([3, 9, 5]).argmax())
```

- A. 9
- B. 3
- C. 5
- D. 1

<details><summary>Réponse</summary> **D**. `argmax` donne la **position** du maximum, et non sa valeur.</details>

---

## Q9
Peut-on additionner une matrice `(3, 3)` et un vecteur `(3,)` ?

- A. Oui, le vecteur est répété sur chaque ligne
- B. Non, les formes doivent être identiques
- C. Seulement avec une boucle
- D. Seulement si le vecteur est nul

<details><summary>Réponse</summary> **A**. C'est le broadcasting.</details>

---

## Q10
Qu'affiche ce code ?

```python
import numpy as np
a = np.array([1, 2, 3])
b = a[:2]
b[0] = 9
print(a[0])
```

- A. 1
- B. 9
- C. 2
- D. Une erreur est levée

<details><summary>Réponse</summary> **B**. Une tranche NumPy est une vue : la modifier modifie l'original.</details>

---

