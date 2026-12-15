"""Simulationslogik für Partikel, Kräfte und Zeitschritte."""

import numpy as np
from numpy.typing import NDArray


def apply_damping(
    velocities: NDArray[np.float64],
    damping: float,
) -> NDArray[np.float64]:
    """Reduziert die Geschwindigkeiten anhand des Dämpfungsfaktors.

    Parameter:
        velocities: Aktuelle Geschwindigkeiten der Partikel.
        damping: Dämpfungsfaktor zwischen 0 und 1.

    Rückgabe:
        Gedämpfte Geschwindigkeiten der Partikel.
    """
    if not 0.0 <= damping <= 1.0:
        raise ValueError("Die Dämpfung muss zwischen 0 und 1 liegen.")

    return velocities * damping


def apply_boundary_conditions(
    positions: NDArray[np.float64],
    width: float,
    height: float,
) -> NDArray[np.float64]:
    """Wendet periodische Randbedingungen auf die Partikelpositionen an.

    Parameter:
        positions: Aktuelle Positionen der Partikel.
        width: Breite der Simulationswelt.
        height: Höhe der Simulationswelt.

    Rückgabe:
        Korrigierte Positionen innerhalb der Simulationswelt.
    """
    return positions % np.array([width, height])
