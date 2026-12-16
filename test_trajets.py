from trajets import exposition, meilleur_trajet, trajet_equilibre

# Trajet rapide le long d'un grand axe, trajet calme par les petites rues.
RAPIDE = [(10, 60), (10, 55)]
CALME = [(12, 20), (13, 18)]


def test_exposition():
    assert exposition(RAPIDE) == 1150
    assert exposition(CALME) == 474


def test_choisit_le_moins_exposant():
    i, expo, duree = meilleur_trajet([RAPIDE, CALME])
    assert i == 1
    assert expo == 474
    assert duree == 25
    print(f"Trajet calme choisi : exposition {expo} contre "
          f"{exposition(RAPIDE)}, pour 5 minutes de plus.")


def test_entrees_invalides_refusees():
    for mauvais in [[], [[(-1, 10)]]]:
        try:
            meilleur_trajet(mauvais)
        except ValueError:
            continue
        raise AssertionError("une entrée invalide a été acceptée")


def test_trajet_equilibre_respecte_le_temps():
    # 3 minutes de plus maximum : le trajet calme (+5) est écarté.
    i, _, _ = trajet_equilibre([RAPIDE, CALME], minutes_max_en_plus=3)
    assert i == 0
    # 10 minutes de plus acceptées : le trajet calme gagne.
    i, expo, _ = trajet_equilibre([RAPIDE, CALME], minutes_max_en_plus=10)
    assert i == 1 and expo == 474


if __name__ == "__main__":
    test_exposition()
    test_choisit_le_moins_exposant()
    test_entrees_invalides_refusees()
    test_trajet_equilibre_respecte_le_temps()
    print("Tous les tests passent (4/4).")
