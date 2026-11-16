# QCM Annexe A9 : Python moderne et typage


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Les annotations de types sont-elles vérifiées quand le programme s'exécute ?

- A. Oui, toujours
- B. Oui, avec `python -O`
- C. Seulement pour les fonctions publiques
- D. Non, seuls des outils comme mypy les vérifient

<details><summary>Réponse</summary> **D**. Python les ignore à l'exécution.</details>

---

## Q2
Qu'affiche ce code ?

```python
def double(x: int) -> int:
    return x * 2

print(double("ab"))
```

- A. `abab`
- B. `TypeError`
- C. `None`
- D. `4`

<details><summary>Réponse</summary> **A**. L'annotation ne change rien à l'exécution, et `"ab" * 2` est parfaitement valide.</details>

---

## Q3
Quelle annotation signifie « un entier ou rien » à partir de Python 3.10 ?

- A. `int or None`
- B. `int?`
- C. `int | None`
- D. `int & None`

<details><summary>Réponse</summary> **C**. `Optional[int]` est l'ancienne écriture équivalente.</details>

---

## Q4
Comment annoter une liste de nombres à virgule, depuis Python 3.9 ?

- A. `list(float)`
- B. `list[float]`
- C. `[float]`
- D. `List<float>`

<details><summary>Réponse</summary> **B**. Il n'est plus nécessaire d'importer `List` depuis `typing`.</details>

---

## Q5
Que se passe-t-il si on modifie un attribut d'une `@dataclass(frozen=True)` ?

- A. La valeur change
- B. Rien, l'affectation est ignorée
- C. L'objet est recopié
- D. `FrozenInstanceError` est levée

<details><summary>Réponse</summary> **D**. L'objet est immuable, ce qui permet aussi de le hacher.</details>

---

## Q6
Que permet principalement `slots=True` ?

- A. De réduire la mémoire de chaque objet
- B. De rendre l'objet immuable
- C. De trier les objets
- D. D'accélérer l'import

<details><summary>Réponse</summary> **A**. Les objets n'ont plus de `__dict__`.</details>

---

## Q7
Pourquoi écrire `notes: list[float] = field(default_factory=list)` ?

- A. Pour trier la liste
- B. Pour que chaque objet ait sa propre liste
- C. Pour rendre la liste immuable
- D. Pour accélérer les calculs

<details><summary>Réponse</summary> **B**. C'est le même piège que la valeur par défaut mutable d'une fonction.</details>

---

## Q8
Qu'affiche ce code ?

```python
def f(p):
    match p:
        case (0, 0):
            return "origine"
        case (x, 0):
            return "axe"
        case _:
            return "autre"

print(f((0, 0)))
```

- A. axe
- B. autre
- C. origine
- D. Une erreur est levée

<details><summary>Réponse</summary> **C**. Le `case (x, 0)` conviendrait aussi, mais le premier qui correspond gagne.</details>

---

## Q9
Que représente `case _:` dans un `match` ?

- A. Le cas par défaut, qui correspond à tout
- B. Une variable nommée `_` obligatoire
- C. Une erreur de syntaxe
- D. Le cas d'une valeur vide

<details><summary>Réponse</summary> **A**. C'est l'équivalent d'un `else`.</details>

---

## Q10
Qu'affiche ce code ?

```python
match [1, 2, 3]:
    case [premier, *reste]:
        print(reste)
```

- A. `1`
- B. `[1, 2, 3]`
- C. `2`
- D. `[2, 3]`

<details><summary>Réponse</summary> **D**. `*reste` ramasse tout ce qui suit le premier élément.</details>

---

