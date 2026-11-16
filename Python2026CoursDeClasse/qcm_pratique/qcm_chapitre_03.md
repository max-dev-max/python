# QCM Chapitre 03 : Fichiers et exceptions


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 12 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Que garantit `with open(...) as f:` ?

- A. Que le fichier sera fermé, même en cas d'erreur
- B. Que le fichier existe
- C. Qu'aucune erreur ne sera levée
- D. Que le fichier sera en UTF-8

<details><summary>Réponse</summary> **A**. C'est tout l'intérêt du bloc `with`.</details>

---

## Q2
Que se passe-t-il si on ouvre un fichier existant avec le mode `"w"` ?

- A. Une erreur est levée
- B. On écrit à la fin
- C. Son contenu est effacé
- D. Rien n'est écrit

<details><summary>Réponse</summary> **C**. `w` repart d'un fichier vide : c'est une source classique de perte de données.</details>

---

## Q3
Que fait le mode `"a"` de `open` ?

- A. Il efface le contenu
- B. Il ajoute à la fin du fichier
- C. Il ouvre en lecture seule
- D. Il lève une erreur si le fichier existe

<details><summary>Réponse</summary> **B**. `a` comme *append*.</details>

---

## Q4
Pourquoi écrit-on souvent `ligne.strip()` en lisant un fichier ligne par ligne ?

- A. Pour lire plus vite
- B. Pour fermer le fichier
- C. Pour convertir la ligne en nombre
- D. Pour enlever le retour à la ligne à la fin

<details><summary>Réponse</summary> **D**. Chaque ligne lue contient encore son `\n`.</details>

---

## Q5
Pourquoi préciser `encoding="utf-8"` ?

- A. Pour lire plus vite
- B. Parce que l'encodage par défaut dépend du système
- C. Pour compresser le fichier
- D. Parce qu'UTF-8 est obligatoire en Python

<details><summary>Réponse</summary> **B**. Sous Windows, le défaut peut être `cp1252` : « Lomé » se relit alors « LomÃ© ».</details>

---

## Q6
Qu'affiche ce code ?

```python
from pathlib import Path
print(Path("data/raw/f.csv").stem)
```

- A. `f.csv`
- B. `data/raw`
- C. `f`
- D. `.csv`

<details><summary>Réponse</summary> **C**. `stem` est le nom du fichier sans son extension.</details>

---

## Q7
Avec `csv.DictReader`, quel est le type de `ligne["age"]` pour une ligne `Alice,30` ?

- A. `str`
- B. `float`
- C. Cela dépend de la valeur
- D. `int`

<details><summary>Réponse</summary> **A**. Le CSV ne connaît que du texte : c'est à toi de convertir avec `int()`.</details>

---

## Q8
Quel format choisir pour enregistrer une configuration avec des listes et des dictionnaires imbriqués ?

- A. CSV
- B. Un fichier texte, une valeur par ligne
- C. Une image
- D. JSON

<details><summary>Réponse</summary> **D**. JSON conserve l'imbrication et les types.</details>

---

## Q9
Qu'affiche ce code, dans l'ordre ?

```python
try:
    print("A")
    1 / 0
    print("B")
except ZeroDivisionError:
    print("C")
finally:
    print("D")
```

- A. A, B, D
- B. A, C
- C. A, B, C, D
- D. A, C, D

<details><summary>Réponse</summary> **D**. L'erreur saute directement à `except`, sans exécuter `B`, et `finally` s'exécute toujours.</details>

---

## Q10
Quelle exception obtient-on en ouvrant en lecture un fichier qui n'existe pas ?

- A. `ValueError`
- B. `FileNotFoundError`
- C. `KeyError`
- D. `NameError`

<details><summary>Réponse</summary> **B**. C'est celle qu'il faut viser dans le `except`.</details>

---

## Q11
Que fait `raise ValueError("Note invalide")` ?

- A. Il déclenche une erreur, avec ce message
- B. Il affiche le message et continue
- C. Il ignore l'erreur suivante
- D. Il corrige la valeur

<details><summary>Réponse</summary> **A**. Si personne ne l'intercepte, le programme s'arrête.</details>

---

## Q12
Pourquoi éviter `except Exception:` ?

- A. C'est plus lent
- B. Ce n'est plus autorisé en Python 3
- C. Cela cache aussi tes propres bugs
- D. Cela ferme les fichiers ouverts

<details><summary>Réponse</summary> **C**. Une faute de frappe dans le `try` serait attrapée, et tu ne la verrais jamais.</details>

---

