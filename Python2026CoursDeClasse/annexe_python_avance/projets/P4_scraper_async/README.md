# Projet P4 : Web scraper asynchrone


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, annexe, projet P4*
>
> **Il faut avoir vu :** annexes A7 et A8

## Pourquoi ce projet ?

C'est le cas d'école de l'asynchrone : beaucoup d'attente réseau, très peu de calcul. Et le gain se mesure au chronomètre.

## Objectif

Avec `httpx.AsyncClient`, télécharge en concurrence les en-têtes HTTP de 50 URLs (avec `asyncio.Semaphore(10)`). Compare le temps avec une version synchrone.

## Exemple attendu

```text
Synchrone  : 24.1 s
Asynchrone : 2.7 s (8.9 fois plus rapide)
Échecs : 2 / 50
```

## Étapes conseillées

1. Écris d'abord une version synchrone, simple et lente.
2. Écris la version `async`, sans limite.
3. Ajoute le sémaphore, et un `timeout`.
4. Fais en sorte qu'une URL en échec n'arrête pas les autres.
5. Teste la logique avec un mock, sans appeler Internet.

## Indice

Sois poli : n'envoie pas 50 requêtes au même petit site. `https://httpbin.org/delay/1` est conçu pour les tests. Avec `asyncio.gather(..., return_exceptions=True)`, une erreur n'arrête pas les autres.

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

Ajoute des nouvelles tentatives avec le décorateur du projet P7.
