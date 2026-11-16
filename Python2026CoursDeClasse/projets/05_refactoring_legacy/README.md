# Projet 05 : Refactoring d'un script illisible


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, projet 05*
>
> **Il faut avoir vu :** chapitres 1 à 5 (après la séance 9)

## Pourquoi ce projet ?

Tu passeras plus de temps à lire et à améliorer du code existant qu'à en écrire du neuf. La règle d'or : améliorer le code **sans changer ce qu'il fait**.

## Objectif

Le fichier [`legacy.py`](legacy.py) fonctionne, mais il est illisible. Réécris-le avec des noms clairs, de petites fonctions, plusieurs modules et des tests. Le comportement doit rester identique.

## Exemple attendu

```text
$ python verifier_sortie.py legacy.py
Sortie identique à sortie_attendue.txt

$ python verifier_sortie.py ma_version.py
Différence à la ligne 14 :
  attendu : Alice : 14.33 (Bien)
  obtenu  : Alice : 14.3 (Bien)
```

## Étapes conseillées

1. Lance le script, lis-le en entier, et note tout ce qui te gêne.
2. Lance `python verifier_sortie.py legacy.py` : ce sera ton filet de sécurité.
3. Commence par le plus simple : des noms clairs, puis la logique dupliquée dans une fonction.
4. Sépare la lecture du fichier, les calculs et l'affichage.
5. Après **chaque** étape, relance `verifier_sortie.py` sur ta version.
6. Range les fonctions de calcul dans un module, et écris des tests pour chacune.

## Indice

Fichiers fournis : `legacy.py`, `notes.csv`, `sortie_attendue.txt` et `verifier_sortie.py`. Ta version doit accepter le nom du fichier CSV en argument, comme `legacy.py`. Avance par toutes petites étapes. Si la sortie change, tu sauras tout de suite quelle modification en est la cause.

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

Ajoute une option pour écrire le résultat dans un fichier JSON : tu verras combien c'est devenu facile.
