# Projet P5 : Mini-ORM SQLite


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, annexe, projet P5*
>
> **Il faut avoir vu :** annexes A2 et A8

## Pourquoi ce projet ?

Django et SQLAlchemy transforment des objets Python en lignes de base de données. Écrire une version miniature te montre comment ils fonctionnent (cours 8).

## Objectif

Définis une classe `Model` (ABC) avec les méthodes `save()`, `find(id)` et `all()`. Crée une classe `Etudiant(Model)` avec `@dataclass`. Persiste les données dans une base SQLite via `sqlite3`.

## Exemple attendu

```text
e = Etudiant(nom="Alice", note=14)
e.save()
print(Etudiant.find(e.id))
print(len(Etudiant.all()))
```

## Étapes conseillées

1. Découvre `sqlite3` avec l'indice ci-dessous.
2. Écris d'abord `Etudiant` sans héritage : une table, `save`, `find`, `all`.
3. Extrais ce qui est générique dans `Model`.
4. Utilise `dataclasses.fields` pour construire les requêtes à partir des champs.
5. Teste avec une base en mémoire : `sqlite3.connect(":memory:")`.

## Indice

SQLite est inclus dans Python :

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE etudiant (id INTEGER PRIMARY KEY, nom TEXT, note REAL)")
conn.execute("INSERT INTO etudiant (nom, note) VALUES (?, ?)", ("Alice", 14))
print(conn.execute("SELECT * FROM etudiant").fetchall())
```

> **Attention.** Utilise toujours des `?` : ne construis jamais une requête avec une f-string à partir de données reçues, c'est la porte ouverte à l'injection SQL.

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

Ajoute `delete()` et un filtre : `Etudiant.where(note__gte=10)`.
