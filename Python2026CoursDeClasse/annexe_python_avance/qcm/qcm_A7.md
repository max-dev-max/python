# QCM Annexe A7 : Concurrence et asynchrone


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Que garantit le GIL de CPython (hors version *free-threaded*) ?

- A. Qu'un seul thread à la fois exécute du code Python
- B. Qu'un seul processus tourne sur la machine
- C. Que le code est deux fois plus rapide
- D. Qu'aucun thread ne peut attendre le réseau

<details><summary>Réponse</summary> **A**. D'où l'absence de gain des threads sur un calcul Python pur.</details>

---

## Q2
Cinq téléchargements qui attendent chacun 1 s sont lancés avec des threads. Combien de temps cela prend-il environ ?

- A. 5 s
- B. 2,5 s
- C. 0,2 s
- D. 1 s

<details><summary>Réponse</summary> **D**. L'attente ne demande pas le GIL : les cinq attentes se chevauchent.</details>

---

## Q3
Pour un calcul lourd écrit en Python pur, que choisir ?

- A. Des threads
- B. `asyncio`
- C. Plusieurs processus
- D. `time.sleep`

<details><summary>Réponse</summary> **C**. Chaque processus a son propre interpréteur et son propre GIL.</details>

---

## Q4
Dans quel ordre `as_completed(futures)` fournit-il les résultats ?

- A. L'ordre de soumission
- B. L'ordre de fin des tâches
- C. L'ordre alphabétique
- D. Un ordre inverse de la soumission

<details><summary>Réponse</summary> **B**. Tu reçois chaque résultat dès qu'il est prêt.</details>

---

## Q5
Dans quel ordre `ex.map(f, items)` fournit-il les résultats ?

- A. L'ordre de `items`
- B. L'ordre de fin des tâches
- C. Un ordre aléatoire
- D. Du plus court au plus long

<details><summary>Réponse</summary> **A**. Il peut donc attendre une tâche lente, même si les suivantes sont déjà finies.</details>

---

## Q6
Sous Windows, pourquoi `Pool.map` sur une fonction définie dans une cellule peut-il bloquer un notebook ?

- A. Windows interdit les processus
- B. `Pool` ne fonctionne qu'avec des threads
- C. Les notebooks n'ont pas de mémoire
- D. Le processus fils ne peut pas réimporter une fonction définie dans une cellule

<details><summary>Réponse</summary> **D**. Il faut la placer dans un fichier `.py`, puis l'importer.</details>

---

## Q7
Trois tâches attendent 0,5 s, 0,3 s et 0,4 s. Combien de temps prend `asyncio.gather` ?

- A. 1,2 s
- B. 0,4 s
- C. Environ 0,5 s
- D. 0,3 s

<details><summary>Réponse</summary> **C**. La durée totale est celle de la tâche la plus longue.</details>

---

## Q8
Que provoque `time.sleep(1)` dans une coroutine ?

- A. Rien de particulier
- B. Il bloque toute la boucle d'événements
- C. Il ne suspend que cette coroutine
- D. Il lève une erreur

<details><summary>Réponse</summary> **B**. Il faut écrire `await asyncio.sleep(1)`, qui rend la main aux autres tâches.</details>

---

## Q9
Avec `async def f(): ...`, que fait l'appel `f()` sans `await` ?

- A. Il exécute f
- B. Il exécute f en arrière-plan
- C. Il lève une erreur
- D. Il crée un objet coroutine sans rien exécuter

<details><summary>Réponse</summary> **D**. Python affiche d'ailleurs un avertissement : *coroutine was never awaited*.</details>

---

## Q10
Lequel de ces énoncés décrit `asyncio` ?

- A. Concurrence sur un seul thread
- B. Parallélisme sur tous les cœurs
- C. Un processus par tâche
- D. Un thread par tâche

<details><summary>Réponse</summary> **A**. Un seul serveur, plusieurs tables : les tâches avancent à tour de rôle, à chaque `await`.</details>

---

