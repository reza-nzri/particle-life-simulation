"""Definiert Partikeltypen und initialisiert die Partikeldaten."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from particle_life_simulation.config import SimulationSettings


@dataclass
class ParticleType:
    """Beschreibt einen Partikeltyp mit ID, Name und Farbe."""

    id: int
    name: str
    color: str


PARTICLE_TYPES = (  # Die Position in der Palette muss der Typ-ID entsprechen.
    ParticleType(0, "A", "red"),
    ParticleType(1, "B", "green"),
    ParticleType(2, "C", "blue"),
    ParticleType(3, "D", "gold"),
    ParticleType(4, "E", "purple"),
    ParticleType(5, "F", "cyan"),
)


@dataclass
class ParticleData:
    """Speichert Positionen, Geschwindigkeiten und Typen aller Partikel."""

    positions: NDArray[np.float64]
    velocities: NDArray[np.float64]
    types: NDArray[np.int64]


def initialize_particles(settings: SimulationSettings) -> ParticleData:
    """Initialisiert alle Partikel anhand der Simulationseinstellungen.

    Args:
        settings: Konfiguration der Simulation.

    Returns:
        Initialisierte Partikeldaten mit Positionen,
        Geschwindigkeiten und Typen.
    """
    rng = np.random.default_rng(settings.seed)

    positions = rng.uniform(
        low=0.0,
        high=[settings.width, settings.height],
        size=(settings.n_particles, 2),
    )

    velocities = np.zeros((settings.n_particles, 2), dtype=np.float64)

    types = rng.integers(0, settings.n_types, size=settings.n_particles, dtype=np.int64)

    return ParticleData(positions, velocities, types)
