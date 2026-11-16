# QCM Annexe A8 : Tests et qualité de code


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Quels noms permettent à pytest de trouver un test tout seul ?

- A. Fichier `tests.txt`, fonction `run_*`
- B. Fichier `main.py`, fonction `check_*`
- C. Fichier `test_*.py`, fonction `test_*`
- D. Tout fichier contenant `assert`

<details><summary>Réponse</summary> **C**. C'est ce qu'on appelle la découverte automatique.</details>

---

## Q2
Dans quel ordre écrit-on les trois temps d'un test ?

- A. Vérifier, agir, préparer
- B. Préparer, agir, vérifier
- C. Agir, préparer, vérifier
- D. Préparer, vérifier, agir

<details><summary>Réponse</summary> **B**. C'est le schéma *Arrange, Act, Assert*.</details>

---

## Q3
Combien de tests pytest compte-t-il pour ce code ?

```python
@pytest.mark.parametrize("a, b, attendu", [(2, 3, 5), (-1, 1, 0), (0, 0, 0)])
def test_addition(a, b, attendu):
    assert addition(a, b) == attendu
```

- A. 3
- B. 1
- C. 6
- D. 9

<details><summary>Réponse</summary> **A**. Un test par jeu de données : si l'un échoue, tu sais lequel.</details>

---

## Q4
Quel test réussit ?

- A. `with pytest.raises(ValueError): 1 / 0`
- B. `with pytest.raises(TypeError): 1 / 0`
- C. `with pytest.raises(KeyError): 1 / 0`
- D. `with pytest.raises(ZeroDivisionError): 1 / 0`

<details><summary>Réponse</summary> **D**. Le test réussit si l'exception annoncée est bien levée.</details>

---

## Q5
Quel est le scope par défaut d'une fixture ?

- A. `session`
- B. `module`
- C. `function`
- D. `class`

<details><summary>Réponse</summary> **C**. Une nouvelle instance par test : c'est ce qui garantit leur indépendance.</details>

---

## Q6
Que signifie `@pytest.fixture(scope="session")` ?

- A. Une nouvelle fixture à chaque test
- B. Une seule fixture pour tout le lancement de pytest
- C. Une fixture par fichier
- D. La fixture est désactivée

<details><summary>Réponse</summary> **B**. Utile pour une ressource coûteuse à créer, comme une connexion à une base de données.</details>

---

## Q7
Dans une fixture, à quoi sert le code placé après `yield` ?

- A. Au nettoyage, une fois le test terminé
- B. À préparer le test
- C. À choisir le scope
- D. À ignorer le test

<details><summary>Réponse</summary> **A**. Il s'exécute même si le test a échoué.</details>

---

## Q8
Que fait `patch("requests.get")` dans un test ?

- A. Il corrige un bug de requests
- B. Il installe requests
- C. Il rend les appels plus rapides sur le réseau
- D. Il remplace `requests.get` par une doublure pendant le test

<details><summary>Réponse</summary> **D**. Le test ne dépend plus d'Internet.</details>

---

## Q9
Quel outil signale un `import os` jamais utilisé ?

- A. mypy
- B. pytest
- C. ruff
- D. pip

<details><summary>Réponse</summary> **C**. Un linter repère ce type de problème sans exécuter le code.</details>

---

## Q10
Que prouve une couverture de 100 % ?

- A. Que le code est correct
- B. Que chaque ligne a été exécutée par un test
- C. Qu'il n'y a plus de bug
- D. Que les types sont corrects

<details><summary>Réponse</summary> **B**. Une ligne exécutée n'est pas forcément une ligne vérifiée : la qualité des `assert` compte aussi.</details>

---

