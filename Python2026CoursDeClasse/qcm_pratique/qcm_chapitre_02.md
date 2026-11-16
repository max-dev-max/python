# QCM Chapitre 02 : Structures de données


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 15 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Avec `notes = [12, 15, 9, 18]`, que vaut `notes[-1]` ?

- A. 12
- B. 18
- C. 9
- D. Une erreur est levée

<details><summary>Réponse</summary> **B**. Les positions négatives comptent depuis la fin.</details>

---

## Q2
Avec `notes = [12, 15, 9, 18]`, que vaut `notes[1:3]` ?

- A. `[15, 9]`
- B. `[12, 15, 9]`
- C. `[15, 9, 18]`
- D. `[12, 15]`

<details><summary>Réponse</summary> **A**. La position 1 est incluse, la position 3 est exclue.</details>

---

## Q3
Que renvoie `notes.sort()` ?

- A. Une nouvelle liste triée
- B. `None`
- C. La plus petite valeur
- D. `True`

<details><summary>Réponse</summary> **B**. `.sort()` modifie la liste sur place. C'est `sorted(notes)` qui renvoie une nouvelle liste.</details>

---

## Q4
Après `a = [1, 2]`, `b = a`, puis `b.append(3)`, que vaut `a` ?

- A. `[1, 2]`
- B. `[3]`
- C. `[1, 2, 3]`
- D. Une erreur est levée

<details><summary>Réponse</summary> **C**. `b = a` ne copie pas la liste : les deux noms désignent le même objet.</details>

---

## Q5
Laquelle de ces structures ne peut pas être modifiée après sa création ?

- A. `list`
- B. `dict`
- C. `set`
- D. `tuple`

<details><summary>Réponse</summary> **D**. Le tuple est figé, d'où `TypeError` si on tente `t[0] = 1`.</details>

---

## Q6
Qu'affiche ce code ?

```python
x, y = (3, 7)
print(y)
```

- A. 7
- B. 3
- C. `(3, 7)`
- D. Une erreur est levée

<details><summary>Réponse</summary> **A**. Le déballage range une valeur par variable.</details>

---

## Q7
Qu'affiche ce code ?

```python
for i, mot in enumerate(["a", "b"], start=1):
    print(i, mot)
```

- A. 0 a, puis 1 b
- B. a 1, puis b 2
- C. 1 a, puis 1 b
- D. 1 a, puis 2 b

<details><summary>Réponse</summary> **D**. `enumerate` donne la position et l'élément, ici à partir de 1.</details>

---

## Q8
Qu'affiche ce code ?

```python
for nom, note in zip(["Ana", "Bob"], [12, 15]):
    print(nom, note)
```

- A. Ana Bob, puis 12 15
- B. Ana 12, puis Bob 15
- C. Ana 15, puis Bob 12
- D. Une erreur est levée

<details><summary>Réponse</summary> **B**. `zip` avance dans les deux listes en même temps.</details>

---

## Q9
Avec `d = {"a": 1}`, que vaut `d.get("b", 0)` ?

- A. `None`
- B. `KeyError`
- C. 0
- D. 1

<details><summary>Réponse</summary> **C**. `.get` renvoie la valeur de secours quand la clé manque.</details>

---

## Q10
Que provoque `d["b"]` avec `d = {"a": 1}` ?

- A. Une `KeyError`
- B. `None`
- C. 0
- D. Il crée la clé

<details><summary>Réponse</summary> **A**. En cas de doute, utilise `in` ou `.get()`.</details>

---

## Q11
Qu'affiche ce code ?

```python
compte = {}
for m in ["a", "b", "a"]:
    compte[m] = compte.get(m, 0) + 1
print(compte["a"])
```

- A. 1
- B. 3
- C. `["a", "a"]`
- D. 2

<details><summary>Réponse</summary> **D**. C'est la recette du comptage : `"a"` apparaît deux fois.</details>

---

## Q12
Que crée l'écriture `{}` ?

- A. Un dictionnaire vide
- B. Un ensemble vide
- C. Une liste vide
- D. Un tuple vide

<details><summary>Réponse</summary> **A**. Pour un ensemble vide, il faut écrire `set()`.</details>

---

## Q13
Que vaut `len({1, 2, 2, 3, 3, 3})` ?

- A. 6
- B. 2
- C. 3
- D. 1

<details><summary>Réponse</summary> **C**. Un ensemble ne conserve que les valeurs uniques : 1, 2 et 3.</details>

---

## Q14
Tu dois tester des milliers de fois si un identifiant appartient à une collection d'un million d'éléments. Que choisis-tu ?

- A. Une liste
- B. Un ensemble
- C. Un tuple
- D. Une liste triée à chaque test

<details><summary>Réponse</summary> **B**. `in` est quasi instantané sur un `set`, alors qu'il parcourt tout sur une liste ou un tuple.</details>

---

## Q15
Que vaut `[x * 2 for x in range(3) if x > 0]` ?

- A. `[0, 2, 4]`
- B. `[2, 4, 6]`
- C. `[1, 2]`
- D. `[2, 4]`

<details><summary>Réponse</summary> **D**. `range(3)` donne 0, 1, 2 ; le filtre retire 0 ; il reste 1 et 2, multipliés par 2.</details>

---

