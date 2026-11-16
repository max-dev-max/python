# Projet 06 : Pipeline : de l'API au fichier CSV


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, projet 06*
>
> **Il faut avoir vu :** chapitres 1 à 7 (après la séance 11)

## Pourquoi ce projet ?

Extraire, transformer, charger : c'est le quotidien de la data, et le travail préparatoire de tout projet de machine learning (cours 2).

## Objectif

Avec `requests`, télécharge des données depuis une API publique, nettoie-les avec pandas, et exporte un CSV propre. Affiche l'avancement, et gère les erreurs réseau. Deux pistes sans clé : l'API de GitHub (chapitre 7, notebook 03), ou la liste des pays de la Banque mondiale, `https://api.worldbank.org/v2/country?format=json`.

## Exemple attendu

```text
Extraction : 250 lignes reçues
Transformation : 3 lignes incomplètes retirées
Chargement : donnees.csv écrit (247 lignes)
```

## Étapes conseillées

1. Écris trois fonctions séparées : `extraire()`, `transformer(donnees)`, `charger(df, chemin)`.
2. Enregistre une réponse de l'API dans un fichier JSON : tu développeras sans appeler le réseau à chaque essai.
3. Nettoie : colonnes utiles, valeurs manquantes, types.
4. Ajoute la gestion des erreurs réseau et des messages d'avancement.
5. Teste `transformer` avec un petit `DataFrame` écrit à la main.

## Indice

Une API publique peut changer ou limiter ses accès : vérifie sa documentation, et prévois le cas où elle ne répond pas.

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

## Pour aller plus loin

Ajoute un graphique avec matplotlib, et une commande qui lance tout le pipeline.
