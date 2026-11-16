# QCM Annexe A1 : Fonctions avancées et décorateurs


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Qu'affiche ce code ?

```python
def multiplicateur(n):
    def f(x):
        return x * n
    return f

triple = multiplicateur(3)
print(triple(5))
```

- A. 8
- B. 3
- C. 5
- D. 15

<details><summary>Réponse</summary> **D**. `triple` a emporté `n = 3` dans sa closure : 5 × 3 = 15.</details>

---

## Q2
Qu'affiche ce code ?

```python
def ajouter(item, liste=[]):
    liste.append(item)
    return liste

ajouter(1)
print(ajouter(2))
```

- A. `[2]`
- B. `[1]`
- C. `[1, 2]`
- D. `[]`

<details><summary>Réponse</summary> **C**. La liste par défaut est créée une seule fois, à la définition, puis partagée entre les appels.</details>

---

## Q3
Qu'affiche ce code ?

```python
def f(*args, **kwargs):
    print(args, kwargs)

f(1, 2, x=3)
```

- A. `(1, 2) {'x': 3}`
- B. `(1, 2, 3) {}`
- C. `[1, 2] {'x': 3}`
- D. `() {'x': 3}`

<details><summary>Réponse</summary> **A**. `*args` ramasse les arguments sans nom dans un tuple, `**kwargs` les arguments nommés dans un dictionnaire.</details>

---

## Q4
Avec `def addition(a, b, c): ...`, à quoi équivaut `addition(*[1, 2, 3])` ?

- A. `addition([1, 2, 3])`
- B. `addition(1, 2, 3)`
- C. `addition(a=[1, 2, 3])`
- D. Cela lève une erreur

<details><summary>Réponse</summary> **B**. À l'appel, `*` déballe la liste en trois arguments distincts.</details>

---

## Q5
Qu'affiche ce code ?

```python
print(sorted([-5, 3, -1], key=abs))
```

- A. `[-5, -1, 3]`
- B. `[3, -1, -5]`
- C. `[-1, 3, -5]`
- D. `[1, 3, 5]`

<details><summary>Réponse</summary> **C**. `key=abs` trie selon la valeur absolue, mais les valeurs d'origine sont conservées.</details>

---

## Q6
Qu'affiche ce code ?

```python
from functools import partial

def puissance(base, exp):
    return base ** exp

carre = partial(puissance, exp=2)
print(carre(5))
```

- A. 25
- B. 10
- C. 32
- D. 7

<details><summary>Réponse</summary> **A**. `partial` fixe `exp=2` : `carre(5)` revient à `puissance(5, exp=2)`.</details>

---

## Q7
Qu'affiche ce code ?

```python
print(list(filter(lambda x: x % 2 == 0, range(5))))
```

- A. `[1, 3]`
- B. `[False, True, False, True, False]`
- C. `[0, 1, 2, 3, 4]`
- D. `[0, 2, 4]`

<details><summary>Réponse</summary> **D**. `filter` garde les éléments pour lesquels la fonction renvoie vrai.</details>

---

## Q8
À quoi équivaut `@timer` placé au-dessus de `def f(): ...` ?

- A. `timer = f(timer)`
- B. `f = timer(f)`
- C. `f = timer()`
- D. `timer(f)`, sans affectation

<details><summary>Réponse</summary> **B**. Le nom `f` désigne désormais ce que renvoie `timer(f)`, c'est-à-dire le wrapper.</details>

---

## Q9
À quoi sert `@functools.wraps(func)` dans un décorateur ?

- A. À mesurer le temps d'exécution
- B. À mettre les résultats en cache
- C. À conserver le nom et la documentation de la fonction d'origine
- D. À autoriser plusieurs décorateurs

<details><summary>Réponse</summary> **C**. Sans lui, `f.__name__` vaudrait `'wrapper'`.</details>

---

## Q10
Combien de fonctions imbriquées faut-il pour écrire un décorateur avec paramètres comme `@retry(3)` ?

- A. 3
- B. 1
- C. 2
- D. 4

<details><summary>Réponse</summary> **A**. Une pour la configuration, une pour la fonction à décorer, une pour les arguments de chaque appel.</details>

---

