# QCM Annexe A6 : Erreurs, logging, débogage


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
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
- C. A, C, D
- D. A, B, C, D

<details><summary>Réponse</summary> **C**. L'erreur saute directement à `except`, sans exécuter `B`, et `finally` s'exécute toujours.</details>

---

## Q2
`except Exception:` attrape-t-il `KeyboardInterrupt` (Ctrl+C) ?

- A. Oui, comme toutes les erreurs
- B. Non, car elle hérite directement de `BaseException`
- C. Seulement sous Windows
- D. Seulement dans un notebook

<details><summary>Réponse</summary> **B**. C'est ce qui permet d'interrompre un programme, même s'il contient un `except Exception`.</details>

---

## Q3
Quelles exceptions attrape `except LookupError:` ?

- A. `KeyError` et `IndexError`
- B. `ValueError` et `TypeError`
- C. `KeyError` seulement
- D. Toutes les exceptions

<details><summary>Réponse</summary> **A**. Attraper une exception, c'est attraper aussi toutes ses filles.</details>

---

## Q4
Quand le bloc `else` d'un `try` s'exécute-t-il ?

- A. Toujours
- B. Quand une exception a été attrapée
- C. Avant le `try`
- D. Quand aucune exception n'a été levée

<details><summary>Réponse</summary> **D**. `finally`, lui, s'exécute dans tous les cas.</details>

---

## Q5
Que signifie `raise ConfigError(...) from e` ?

- A. `e` est supprimée
- B. `ConfigError` a été causée par `e`
- C. `e` sera levée ensuite
- D. Les deux sont levées en même temps

<details><summary>Réponse</summary> **B**. Le traceback affiche alors la chaîne complète, et la cause reste accessible dans `__cause__`.</details>

---

## Q6
À quoi sert `except*` ?

- A. À attraper toutes les exceptions
- B. À ignorer une exception
- C. À traiter les erreurs d'un `ExceptionGroup` par type
- D. À relancer une exception

<details><summary>Réponse</summary> **C**. Plusieurs erreurs peuvent être levées ensemble, et chaque clause traite celles de son type.</details>

---

## Q7
Avec `logging.basicConfig(level=logging.INFO)`, quel appel n'affiche rien ?

- A. `log.debug("x")`
- B. `log.info("x")`
- C. `log.warning("x")`
- D. `log.error("x")`

<details><summary>Réponse</summary> **A**. DEBUG (10) est sous le seuil INFO (20).</details>

---

## Q8
Par quelle ligne commencer pour lire un traceback ?

- A. La première
- B. La dernière
- C. Celle qui contient `import`
- D. La ligne du milieu

<details><summary>Réponse</summary> **B**. La dernière dit quelle erreur s'est produite, les précédentes disent par quel chemin on y est arrivé.</details>

---

## Q9
Dans `pdb`, arrêté sur la ligne `a = calcul(3)`, quelle commande entre dans la fonction `calcul` ?

- A. `n`
- B. `c`
- C. `q`
- D. `s`

<details><summary>Réponse</summary> **D**. `n` exécuterait `calcul` d'un coup, et `c` repartirait jusqu'au prochain arrêt.</details>

---

## Q10
Pourquoi ne pas utiliser `assert` pour valider les données d'un utilisateur ?

- A. `assert` est trop lent
- B. `assert` ne fonctionne pas avec du texte
- C. Les `assert` sont retirés avec `python -O`
- D. `assert` n'existe plus depuis Python 3.11

<details><summary>Réponse</summary> **C**. Ils servent à vérifier ce qui ne devrait jamais arriver dans ton propre code.</details>

---

