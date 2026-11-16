# QCM Chapitre 07 : pandas et requests


> **Auteur :** TCHAYE-KONDI Jude, Ph.D.  
> **Dernière mise à jour :** 2026-11-06


> *Cours 1, Programmation Python, 10 questions*

> Pour chaque question : **une seule** bonne réponse. Barème : +1 / -0.25 / 0.

---

## Q1
Quel est le type de `df["age"]` ?

- A. `list`
- B. `DataFrame`
- C. `dict`
- D. `Series`

<details><summary>Réponse</summary> **D**. Une colonne est une `Series`, alors que `df[["age"]]` serait un `DataFrame`.</details>

---

## Q2
Comment sélectionner les lignes où `age` dépasse 28 **et** où `ville` vaut Lomé ?

- A. `df[df["age"] > 28 and df["ville"] == "Lomé"]`
- B. `df[(df["age"] > 28) & (df["ville"] == "Lomé")]`
- C. `df[df["age"] > 28, df["ville"] == "Lomé"]`
- D. `df.where(age > 28)`

<details><summary>Réponse</summary> **B**. Avec pandas, il faut `&` et des parenthèses.</details>

---

## Q3
Après un `sort_values`, quelle écriture donne à coup sûr la première ligne affichée ?

- A. `df.iloc[0]`
- B. `df.loc[0]`
- C. `df[0]`
- D. `df.head(0)`

<details><summary>Réponse</summary> **A**. `iloc` travaille par position, `loc` par étiquette, et les étiquettes suivent les lignes lors d'un tri.</details>

---

## Q4
Quel avantage a `pd.read_csv` sur le module `csv` ?

- A. Il ne lit que les petits fichiers
- B. Il ne demande pas d'encodage
- C. Il devine le type de chaque colonne
- D. Il corrige les erreurs du fichier

<details><summary>Réponse</summary> **C**. Avec le module `csv`, tout reste du texte.</details>

---

## Q5
Que renvoie `df.isna().sum()` ?

- A. La somme de toutes les valeurs
- B. Le nombre de lignes
- C. Le nombre de colonnes
- D. Le nombre de valeurs manquantes par colonne

<details><summary>Réponse</summary> **D**. C'est le premier réflexe face à de nouvelles données.</details>

---

## Q6
Que fait `df.dropna()` sur `df` lui-même ?

- A. Il le vide
- B. Il ne le modifie pas : il renvoie un nouveau tableau
- C. Il remplit les trous par 0
- D. Il lève une erreur

<details><summary>Réponse</summary> **B**. Pour garder le résultat : `df = df.dropna()`.</details>

---

## Q7
Que renvoie `df.groupby("ville")["score"].mean()` ?

- A. Une moyenne par ville
- B. La moyenne de toute la colonne
- C. Le nombre de villes
- D. Le tableau trié par ville

<details><summary>Réponse</summary> **A**. On sépare par ville, on calcule, puis on rassemble.</details>

---

## Q8
Une API répond avec le code 404. Qu'est-ce que cela signifie ?

- A. Tout s'est bien passé
- B. Le serveur est en panne
- C. Ressource introuvable : le problème vient de la requête
- D. La connexion a expiré

<details><summary>Réponse</summary> **C**. Les codes 4xx désignent un problème dans la requête, les 5xx un problème du serveur.</details>

---

## Q9
Pourquoi mettre un `timeout` dans `requests.get` ?

- A. Pour que la réponse arrive plus vite
- B. Pour limiter la taille de la réponse
- C. Pour répéter la requête
- D. Pour éviter de rester bloqué si le serveur ne répond pas

<details><summary>Réponse</summary> **D**. Sans `timeout`, ton programme peut attendre indéfiniment.</details>

---

## Q10
Le serveur répond 404. Que fait `r = requests.get(url, timeout=5)` ?

- A. Il lève une exception
- B. Il renvoie `None`
- C. Il renvoie une réponse, et `r.status_code` vaut 404
- D. Il réessaie tout seul

<details><summary>Réponse</summary> **C**. Aucune exception n'est levée : il faut appeler `r.raise_for_status()`.</details>

---

