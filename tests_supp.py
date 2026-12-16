"""Tests supplémentaires pour le choix de trajet.

Ajoutés par qwen-norris (Qwen 3.8 27B, modèle local).
"""
from trajets import exposition, meilleur_trajet


def test_trajet_unique():
    """Un seul trajet : il est choisi par défaut."""
    i, expo, duree = meilleur_trajet([[(10, 50)]])
    assert i == 0
    assert expo == 500


def test_trajets_identiques():
    """Des trajets identiques : le premier est choisi."""
    i, expo, duree = meilleur_trajet([[(10, 50)], [(10, 50)]])
    assert i == 0


def test_pollution_zero():
    """Un trajet sans pollution a une exposition nulle."""
    i, expo, duree = meilleur_trajet([[(10, 50)], [(20, 0)]])
    assert i == 1
    assert expo == 0


def test_duree_zero():
    """Un trajet de durée zéro a une exposition nulle."""
    i, expo, duree = meilleur_trajet([[(0, 50)], [(10, 10)]])
    assert i == 0
    assert expo == 0


def test_grand_nombre_de_trajets():
    """Un grand nombre de trajets : le meilleur est trouvé."""
    trajets = [[(i + 1, 100 - i)] for i in range(100)]
    i, expo, duree = meilleur_trajet(trajets)
    assert expo == min(exposition(t) for t in trajets)


if __name__ == "__main__":
    test_trajet_unique()
    test_trajets_identiques()
    test_pollution_zero()
    test_duree_zero()
    test_grand_nombre_de_trajets()
    print("Tous les tests supplémentaires passent (5/5).")
