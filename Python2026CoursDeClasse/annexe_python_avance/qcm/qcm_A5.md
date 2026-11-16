# QCM Annexe A5 : Fichiers avancés


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 4 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Que permet `tomllib` ?

- A. Lire et écrire du TOML
- B. Écrire du TOML seulement
- C. Lire du TOML seulement
- D. Convertir du TOML en YAML

<details><summary>Réponse</summary> **C**. Il sert à lire les fichiers de configuration, et n'écrit pas.</details>

---

## Q2
Quel avantage a TOML sur JSON pour un fichier de réglages écrit à la main ?

- A. Il est plus rapide à lire
- B. Il accepte les commentaires
- C. Il gère les images
- D. Il n'a pas besoin de syntaxe

<details><summary>Réponse</summary> **B**. JSON n'accepte pas de commentaires.</details>

---

## Q3
Dans un bloc `with`, quelle méthode est appelée à la sortie, même en cas d'exception ?

- A. `__exit__`
- B. `__enter__`
- C. `__init__`
- D. `__close__`

<details><summary>Réponse</summary> **A**. `__enter__` est appelée à l'entrée, et `__exit__` à la sortie, quoi qu'il arrive.</details>

---

## Q4
Dans une fonction décorée par `@contextmanager`, que représente le `yield` ?

- A. La fin du programme
- B. La valeur de retour finale
- C. La fermeture du fichier
- D. Le moment où le bloc `with` s'exécute

<details><summary>Réponse</summary> **D**. Ce qui précède joue le rôle de `__enter__`, ce qui suit celui de `__exit__`.</details>

---

