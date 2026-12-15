"""Verwaltung der Simulationsparameter und Interaktionsmatrix."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


def create_interaction_matrix(
    n_types: int, seed: int | None = None
) -> NDArray[np.float64]:
    """Erstellt eine zufällige Interaktionsmatrix.

    Parameter:
        n_types: Anzahl der Partikeltypen.
        seed: Optionaler Seed für die reproduzierbare Erstellung.

    Rückgabe:
        Quadratische Interaktionsmatrix mit Werten zwischen -1 und 1.
    """
    if n_types < 4:
        raise ValueError("Mindestens vier Partikeltypen erforderlich.")

    rng = np.random.default_rng(seed)
    return rng.uniform(-1.0, 1.0, size=(n_types, n_types))


@dataclass
class SimulationSettings:
    """Speichert die zentralen Einstellungen der Simulation."""

    n_types: int
    interaction_radius: float
    interaction_matrix: NDArray[np.float64]
    seed: int | None = None
    n_particles: int = 1000
    width: float = 100.0
    height: float = 100.0

    # NEU: Dämpfungsfaktor und Zeitschritt
    damping: float = 0.9
    dt: float = 0.1

    def __post_init__(self) -> None:
        """Überprüft die Simulationsparameter und die Interaktionsmatrix.

        Parameter:
            Keine zusätzlichen Parameter.

        Rückgabe:
            None. Bei ungültigen Werten wird ValueError ausgelöst.
        """
        if self.n_types < 4:
            raise ValueError("Mindestens vier Partikeltypen erforderlich.")

        if not np.isfinite(self.interaction_radius) or self.interaction_radius <= 0:
            raise ValueError("Die Reichweite muss positiv und endlich sein.")

        self.interaction_matrix = np.array(
            self.interaction_matrix, dtype=np.float64, copy=True
        )

        if self.interaction_matrix.shape != (self.n_types, self.n_types):
            raise ValueError("Die Interaktionsmatrix hat die falsche Größe.")

        if not np.all(np.isfinite(self.interaction_matrix)):
            raise ValueError("Die Interaktionsmatrix enthält ungültige Werte.")

        if self.n_particles <= 0:
            raise ValueError("Die Partikelanzahl muss positiv sein.")

        if not np.isfinite(self.width) or self.width <= 0:
            raise ValueError("Die Weltbreite muss positiv und endlich sein.")

        if not np.isfinite(self.height) or self.height <= 0:
            raise ValueError("Die Welthöhe muss positiv und endlich sein.")

        # NEU: Dämpfungsfaktor validieren
        if not 0.0 <= self.damping <= 1.0:
            raise ValueError("Die Dämpfung muss zwischen 0 und 1 liegen.")

        # NEU: Zeitschritt validieren
        if not np.isfinite(self.dt) or self.dt <= 0:
            raise ValueError("Der Zeitschritt muss positiv und endlich sein.")
