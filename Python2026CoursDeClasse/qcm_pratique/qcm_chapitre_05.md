# QCM Chapitre 05 : Modules, environnements et tests


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Après `import math as m`, comment appeler la racine carrée ?

- A. `math.sqrt(4)`
- B. `sqrt(4)`
- C. `m.sqrt(4)`
- D. `as.sqrt(4)`

<details><summary>Réponse</summary> **C**. L'alias remplace le nom du module.</details>

---

## Q2
Après `from math import sqrt`, comment appeler la racine carrée ?

- A. `sqrt(4)`
- B. `math.sqrt(4)`
- C. `from.sqrt(4)`
- D. `import.sqrt(4)`

<details><summary>Réponse</summary> **A**. Le nom est importé directement.</details>

---

## Q3
Ton dossier contient un fichier `random.py`. Que charge `import random` depuis un script de ce dossier ?

- A. Toujours la bibliothèque standard
- B. Une erreur est levée
- C. Les deux
- D. Ton fichier `random.py`

<details><summary>Réponse</summary> **D**. Python regarde d'abord dans le dossier du script.</details>

---

## Q4
Quand on lance `python outils.py`, que vaut `__name__` dans ce fichier ?

- A. `"outils"`
- B. `"__main__"`
- C. `"python"`
- D. `None`

<details><summary>Réponse</summary> **B**. Si le fichier est importé, `__name__` vaut au contraire `"outils"`.</details>

---

## Q5
Que fait `python -m venv .venv` ?

- A. Il active un environnement
- B. Il crée un environnement, sans l'activer
- C. Il installe NumPy
- D. Il met Python à jour

<details><summary>Réponse</summary> **B**. Il faut ensuite l'activer, et ce dans chaque nouveau terminal.</details>

---

## Q6
À quoi sert `pip freeze > requirements.txt` ?

- A. À désinstaller les paquets
- B. À bloquer les mises à jour de Python
- C. À enregistrer les versions exactes installées
- D. À compresser l'environnement

<details><summary>Réponse</summary> **C**. Une autre machine pourra recréer le même environnement avec `pip install -r requirements.txt`.</details>

---

## Q7
Que fait `assert 2 + 2 == 5` ?

- A. Il lève une `AssertionError`
- B. Il affiche `False`
- C. Il corrige le calcul
- D. Rien

<details><summary>Réponse</summary> **A**. `assert` ne fait rien si la condition est vraie, et s'arrête sinon.</details>

---

## Q8
Quels noms permettent à pytest de trouver un test tout seul ?

- A. Fichier `tests.txt`, fonction `run_*`
- B. Fichier `main.py`, fonction `check_*`
- C. Tout fichier contenant `assert`
- D. Fichier `test_*.py`, fonction `test_*`

<details><summary>Réponse</summary> **D**. C'est ce qu'on appelle la découverte automatique.</details>

---

## Q9
Dans quel ordre écrit-on les trois temps d'un test ?

- A. Vérifier, agir, préparer
- B. Préparer, agir, vérifier
- C. Agir, préparer, vérifier
- D. Préparer, vérifier, agir

<details><summary>Réponse</summary> **B**. Préparer les données, appeler la fonction, vérifier le résultat.</details>

---

## Q10
Quel test réussit ?

- A. `with pytest.raises(ValueError): 1 / 0`
- B. `with pytest.raises(TypeError): 1 / 0`
- C. `with pytest.raises(ZeroDivisionError): 1 / 0`
- D. `with pytest.raises(KeyError): 1 / 0`

<details><summary>Réponse</summary> **C**. Le test réussit si l'exception annoncée est bien levée.</details>

---

