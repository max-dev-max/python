"""Tests du corrigé de référence du projet de synthèse."""
import pytest

from analyse import Vente, ca_par_categorie, chiffre_affaires, creer_vente, meilleur_produit


def exemple():
    return [
        Vente("2026-01-01", "Cahier", "Papeterie", 2, 500, "Lomé"),
        Vente("2026-01-02", "Atlas", "Livres", 1, 9000, "Accra"),
        Vente("2026-01-03", "Stylo", "Papeterie", 10, 150, "Lomé"),
    ]


def ligne(**modifs):
    base = {"date": "2026-01-01", "produit": "Cahier", "categorie": "Papeterie",
            "quantite": "2", "prix_unitaire": "500", "ville": "Lomé"}
    base.update(modifs)
    return base


def test_montant():
    assert Vente("2026-01-01", "Cahier", "Papeterie", 2, 500, "Lomé").montant() == 1000


def test_chiffre_affaires():
    assert chiffre_affaires(exemple()) == 11500


def test_chiffre_affaires_sans_vente():
    assert chiffre_affaires([]) == 0


def test_ca_par_categorie():
    assert ca_par_categorie(exemple()) == {"Papeterie": 2500, "Livres": 9000}


def test_meilleur_produit():
    assert meilleur_produit(exemple()) == ("Atlas", 9000)


def test_ligne_valide():
    assert creer_vente(ligne()).montant() == 1000


@pytest.mark.parametrize("modif", [{"produit": ""}, {"quantite": "abc"}, {"quantite": "0"}, {"prix_unitaire": "-1"}])
def test_ligne_invalide(modif):
    with pytest.raises(ValueError):
        creer_vente(ligne(**modif))
