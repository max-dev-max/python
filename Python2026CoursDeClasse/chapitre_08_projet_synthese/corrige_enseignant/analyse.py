"""Analyse des ventes : corrigé de référence du projet de synthèse."""
import csv
import json


class Vente:
    def __init__(self, date, produit, categorie, quantite, prix_unitaire, ville):
        self.date = date
        self.produit = produit
        self.categorie = categorie
        self.quantite = quantite
        self.prix_unitaire = prix_unitaire
        self.ville = ville

    def montant(self):
        return self.quantite * self.prix_unitaire

    def __str__(self):
        return f"{self.date} : {self.quantite} x {self.produit} = {self.montant()} F"


def creer_vente(ligne):
    """Transforme une ligne du CSV en Vente, ou lève ValueError si elle est invalide."""
    if not ligne["produit"].strip():
        raise ValueError("produit manquant")
    quantite = int(ligne["quantite"])
    prix = float(ligne["prix_unitaire"])
    if quantite <= 0:
        raise ValueError(f"quantité invalide ({quantite})")
    if prix < 0:
        raise ValueError(f"prix négatif ({prix})")
    return Vente(ligne["date"], ligne["produit"], ligne["categorie"], quantite, prix, ligne["ville"])


def lire_ventes(chemin):
    """Renvoie la liste des ventes valides et la liste des erreurs rencontrées."""
    ventes = []
    erreurs = []
    with open(chemin, encoding="utf-8") as f:
        for numero, ligne in enumerate(csv.DictReader(f), start=2):
            try:
                ventes.append(creer_vente(ligne))
            except ValueError as e:
                erreurs.append(f"Ligne {numero} : {e}")
    return ventes, erreurs


def chiffre_affaires(ventes):
    total = 0
    for vente in ventes:
        total = total + vente.montant()
    return total


def ca_par_categorie(ventes):
    resultat = {}
    for vente in ventes:
        resultat[vente.categorie] = resultat.get(vente.categorie, 0) + vente.montant()
    return resultat


def meilleur_produit(ventes):
    """Renvoie le produit au plus gros chiffre d'affaires, et ce montant."""
    par_produit = {}
    for vente in ventes:
        par_produit[vente.produit] = par_produit.get(vente.produit, 0) + vente.montant()
    meilleur = None
    maximum = 0
    for produit, montant in par_produit.items():
        if montant > maximum:
            meilleur = produit
            maximum = montant
    return meilleur, maximum


def ecrire_rapport(ventes, erreurs, chemin):
    produit, montant = meilleur_produit(ventes)
    rapport = {
        "ventes_valides": len(ventes),
        "lignes_rejetees": len(erreurs),
        "chiffre_affaires": chiffre_affaires(ventes),
        "par_categorie": ca_par_categorie(ventes),
        "meilleur_produit": {"nom": produit, "montant": montant},
        "erreurs": erreurs,
    }
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(rapport, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    ventes, erreurs = lire_ventes("../donnees/ventes.csv")
    print(f"{len(ventes)} ventes valides, {len(erreurs)} lignes rejetées")
    for erreur in erreurs:
        print(" ", erreur)
    print(f"Chiffre d'affaires : {chiffre_affaires(ventes):.0f} F")
    ecrire_rapport(ventes, erreurs, "rapport.json")
