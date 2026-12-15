"""Definiert Partikeltypen und ihre Farben und initialisiert die Partikeldaten."""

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


# Die Typ-ID dient als Index für die Farbzuordnung. Die Reihenfolge muss dazu passen.
PARTICLE_TYPES = (
    ParticleType(0, "A", "red"),
    ParticleType(1, "B", "green"),
    ParticleType(2, "C", "blue"),
    ParticleType(3, "D", "gold"),
    ParticleType(4, "E", "purple"),
    ParticleType(5, "F", "cyan"),
)


def get_type_colors(n_types: int) -> tuple[str, ...]:
    """Liest die Farben der verwendeten Partikeltypen aus der Palette.

    Args:
        n_types: Anzahl der Partikeltypen.

    Returns:
        Farbnamen in der Reihenfolge der Typ-IDs.

    Raises:
        ValueError: Die Typanzahl ist kleiner als eins oder die Palette ist zu kurz.
    """
    if n_types < 1:
        raise ValueError("Mindestens ein Partikeltyp ist erforderlich.")
    # Nur die Darstellung braucht für jeden Typ eine Farbe.
    if n_types > len(PARTICLE_TYPES):
        raise ValueError("Für jeden Partikeltyp muss eine Farbe hinterlegt sein.")

    colors = []
    # [:n_types] wählt die ersten n_types Einträge in der Reihenfolge der Typ-IDs.
    for particle_type in PARTICLE_TYPES[:n_types]:
        colors.append(particle_type.color)
    return tuple(colors)  # Im Tupel kann die fertige Farbfolge nicht verändert werden.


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
