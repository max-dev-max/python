# Projet P7 : Décorateur @retry avec backoff


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, annexe, projet P7*
>
> **Il faut avoir vu :** annexes A1 et A8

## Pourquoi ce projet ?

Sur le réseau, tout échoue un jour, et réessayer suffit souvent. Attendre de plus en plus longtemps entre deux essais évite d'achever un serveur déjà surchargé.

## Objectif

Écris `@retry(n=3, backoff=2.0, exceptions=(ConnectionError,))`, qui retente une fonction avec un délai exponentiel. Tests pytest inclus.

## Exemple attendu

```text
Essai 1 échoué, nouvelle tentative dans 1.0 s
Essai 2 échoué, nouvelle tentative dans 2.0 s
Essai 3 réussi
```

## Étapes conseillées

1. Pars du décorateur `retry` de l'annexe A1 (notebook 03).
2. Ajoute l'attente : 1 s, puis 2 s, puis 4 s.
3. Vérifie qu'une exception non prévue est relancée immédiatement.
4. Teste sans attendre : remplace `time.sleep` avec `patch`.

## Indice

Pour tester, crée une fonction qui échoue deux fois, puis réussit : `mock = MagicMock(side_effect=[ConnectionError, ConnectionError, "ok"])`. Attention : avec la bibliothèque `requests`, il faudra attraper `requests.ConnectionError`, qui n'est pas le `ConnectionError` intégré à Python.

## Livrables

- Le code Python
- Les tests `pytest`
- `requirements.txt`
- Un court `README.md` : comment lancer ton programme, et ce que tu as appris

## Critères d'évaluation

- **Correction** : le code fait ce qu'il doit faire
- **Lisibilité** : noms explicites, petites fonctions, structure claire
- **Robustesse** : les entrées invalides sont gérées, sans plantage
- **Tests** : des tests pytest qui passent et qui contrôlent les résultats
- **Qualité** : `ruff check` ne signale rien de critique

## Pour aller plus loin

Ajoute un peu de hasard au délai (*jitter*), et une version `async`.
