# QCM Chapitre 01 : Premiers pas


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 20 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
À quoi sert l'interpréteur Python ?

- A. À dessiner l'interface d'un programme
- B. À lire ton code et à l'exécuter
- C. À corriger automatiquement tes erreurs
- D. À connecter ton ordinateur à Internet

<details><summary>Réponse</summary> **B**. Il traduit le code source en actions pour l'ordinateur, ligne par ligne.</details>

---

## Q2
Qu'est-ce qu'un environnement Python ?

- A. Une version de Python et ses bibliothèques, séparées des autres projets
- B. Le dossier où tu ranges tes notebooks
- C. Un éditeur de code
- D. Une connexion à un serveur distant

<details><summary>Réponse</summary> **A**. Chaque projet peut ainsi avoir ses propres versions, sans conflit.</details>

---

## Q3
Le terminal affiche `'python' n'est pas reconnu...`. Quelle est la cause la plus probable ?

- A. Ton code contient une erreur
- B. Ton ordinateur est trop ancien
- C. Il manque une bibliothèque
- D. Le dossier de Python n'est pas dans le PATH, ou Python n'est pas installé

<details><summary>Réponse</summary> **D**. Le terminal ne sait pas où trouver le programme. Le code n'est pas en cause.</details>

---

## Q4
Dans un notebook, que fait `Maj + Entrée` ?

- A. Exécute la cellule et passe à la suivante
- B. Supprime la cellule
- C. Sauvegarde le notebook
- D. Ajoute une cellule de texte

<details><summary>Réponse</summary> **A**. `Ctrl + Entrée` exécute en restant sur la même cellule.</details>

---

## Q5
Une cellule contient `x = 1`, la suivante `x = x + 1`. Tu lances la première une fois, puis la seconde trois fois. Que vaut `x` ?

- A. 2
- B. 3
- C. 4
- D. 1

<details><summary>Réponse</summary> **C**. Le kernel exécute dans l'ordre où tu lances les cellules : 1, puis 2, 3, 4.</details>

---

## Q6
Que renvoie `type("12")` ?

- A. `<class 'int'>`
- B. `<class 'str'>`
- C. `<class 'float'>`
- D. `<class 'bool'>`

<details><summary>Réponse</summary> **B**. Les guillemets en font du texte, même s'il ne contient que des chiffres.</details>

---

## Q7
Que vaut `7 // 2` ?

- A. 3.5
- B. 1
- C. 4
- D. 3

<details><summary>Réponse</summary> **D**. `//` est la division entière. `7 / 2` donnerait 3.5 et `7 % 2` donnerait 1.</details>

---

## Q8
Qu'affiche ce code ?

```python
print(int(3.9))
```

- A. 4
- B. 3.9
- C. 3
- D. Une erreur est levée

<details><summary>Réponse</summary> **C**. `int()` coupe la partie décimale, il n'arrondit pas.</details>

---

## Q9
Qu'affiche ce code ?

```python
print("20" + "1")
```

- A. 201
- B. 21
- C. `"20" "1"`
- D. Une erreur est levée

<details><summary>Réponse</summary> **A**. Deux textes : `+` les colle.</details>

---

## Q10
Qu'affiche ce code ?

```python
age = 20
print(f"{age + 1} ans")
```

- A. `age + 1 ans`
- B. `{age + 1} ans`
- C. `20 ans`
- D. `21 ans`

<details><summary>Réponse</summary> **D**. Les accolades d'une f-string acceptent un calcul.</details>

---

## Q11
Quel est le type de la valeur renvoyée par `input()` quand l'utilisateur tape 20 ?

- A. `int`
- B. `str`
- C. `float`
- D. Cela dépend de ce qui est tapé

<details><summary>Réponse</summary> **B**. `input` renvoie toujours du texte : il faut le convertir pour calculer.</details>

---

## Q12
Quel signe compare deux valeurs ?

- A. `==`
- B. `=`
- C. `:=`
- D. `equals`

<details><summary>Réponse</summary> **A**. `=` donne une valeur à une variable, `==` compare.</details>

---

## Q13
Qu'affiche ce code ?

```python
note = 18
if note >= 10:
    print("Passable")
elif note >= 16:
    print("Très bien")
```

- A. Très bien
- B. Passable, puis Très bien
- C. Passable
- D. Rien

<details><summary>Réponse</summary> **C**. Python s'arrête au premier « oui » : il ne lit jamais le `elif`.</details>

---

## Q14
Qu'affiche ce code ?

```python
print(5 > 3 and 2 > 4)
```

- A. `True`
- B. `False`
- C. `None`
- D. 5

<details><summary>Réponse</summary> **B**. `and` exige que les deux conditions soient vraies.</details>

---

## Q15
Qu'affiche ce code ?

```python
for i in range(3):
    print(i)
```

- A. 1, 2, 3
- B. 0, 1, 2, 3
- C. 0, 1, 2
- D. 3, 3, 3

<details><summary>Réponse</summary> **C**. `range(3)` commence à 0, et la fin est exclue.</details>

---

## Q16
Qu'affiche ce code ?

```python
total = 0
for i in range(1, 4):
    total = total + i
print(total)
```

- A. 10
- B. 3
- C. 4
- D. 6

<details><summary>Réponse</summary> **D**. 1 + 2 + 3 : le 4 est exclu.</details>

---

## Q17
Qu'affiche ce code ?

```python
n = 3
while n > 0:
    n = n - 1
print(n)
```

- A. 0
- B. 1
- C. 3
- D. -1

<details><summary>Réponse</summary> **A**. La boucle s'arrête dès que `n > 0` est faux, donc à 0.</details>

---

## Q18
Qu'affiche ce code ?

```python
def f(a):
    print(a * 2)

x = f(3)
print(x)
```

- A. 6, puis 6
- B. 6, puis `None`
- C. `None`, puis 6
- D. Une erreur est levée

<details><summary>Réponse</summary> **B**. `print` affiche 6, mais ne rend rien. Sans `return`, la fonction renvoie `None`.</details>

---

## Q19
Qu'affiche ce code ?

```python
def f(a, b=2):
    return a * b

print(f(3), f(3, 5))
```

- A. 6 6
- B. 3 15
- C. 6 15
- D. Une erreur est levée

<details><summary>Réponse</summary> **C**. `b` vaut 2 si on ne le donne pas, sinon la valeur donnée.</details>

---

## Q20
Après avoir défini `def f():` avec `x = 1` à l'intérieur, puis appelé `f()`, que fait `print(x)` en dehors de la fonction ?

- A. Il affiche 1
- B. Il affiche `None`
- C. Il affiche 0
- D. Il lève une `NameError`

<details><summary>Réponse</summary> **D**. Une variable créée dans une fonction disparaît à la fin de l'appel.</details>

---

