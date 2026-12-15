"""Tests zur Speicherung und Initialisierung der Partikeldaten."""

import numpy as np
import pytest

from particle_life_simulation.config import SimulationSettings
from particle_life_simulation.particles import initialize_particles


@pytest.fixture
def settings() -> SimulationSettings:
    """Erstellt eine gültige Konfiguration für die Tests.

    Parameter:
        Keine.

    Rückgabe:
        Simulationseinstellungen für 1000 Partikel.
    """
    return SimulationSettings(
        n_types=4,
        interaction_radius=5.0,
        interaction_matrix=np.zeros((4, 4)),
        seed=42,
        n_particles=1000,
        width=100.0,
        height=50.0,
    )


@pytest.mark.parametrize("n_particles", [1, 100, 1000])
def test_particle_shapes(settings: SimulationSettings, n_particles: int) -> None:
    """Prüft die Dimensionen der Partikelarrays.

    Parameter:
        settings: Simulationseinstellungen.
        n_particles: Anzahl der Partikel.

    Rückgabe:
        None.
    """
    settings.n_particles = n_particles
    particles = initialize_particles(settings)

    assert particles.positions.shape == (n_particles, 2)
    assert particles.velocities.shape == (n_particles, 2)
    assert particles.types.shape == (n_particles,)


def test_position_bounds(settings: SimulationSettings) -> None:
    """Prüft, ob alle Positionen innerhalb der Welt liegen.

    Parameter:
        settings: Simulationseinstellungen.

    Rückgabe:
        None.
    """
    particles = initialize_particles(settings)

    assert np.all(particles.positions[:, 0] >= 0)
    assert np.all(particles.positions[:, 0] < settings.width)
    assert np.all(particles.positions[:, 1] >= 0)
    assert np.all(particles.positions[:, 1] < settings.height)


def test_initial_velocities(settings: SimulationSettings) -> None:
    """Prüft, ob alle Anfangsgeschwindigkeiten null sind.

    Parameter:
        settings: Simulationseinstellungen.

    Rückgabe:
        None.
    """
    particles = initialize_particles(settings)

    assert np.all(particles.velocities == 0)


def test_particle_types(settings: SimulationSettings) -> None:
    """Prüft, ob alle Partikeltypen gültig sind.

    Parameter:
        settings: Simulationseinstellungen.

    Rückgabe:
        None.
    """
    particles = initialize_particles(settings)

    assert np.issubdtype(particles.types.dtype, np.integer)
    assert np.all(particles.types >= 0)
    assert np.all(particles.types < settings.n_types)


def test_same_seed(settings: SimulationSettings) -> None:
    """Prüft identische Partikeldaten bei gleichem Seed.

    Parameter:
        settings: Simulationseinstellungen.

    Rückgabe:
        None.
    """
    particles_a = initialize_particles(settings)
    particles_b = initialize_particles(settings)

    np.testing.assert_array_equal(particles_a.positions, particles_b.positions)
    np.testing.assert_array_equal(particles_a.velocities, particles_b.velocities)
    np.testing.assert_array_equal(particles_a.types, particles_b.types)


def test_different_seeds(settings: SimulationSettings) -> None:
    """Prüft unterschiedliche Positionen bei unterschiedlichen Seeds.

    Parameter:
        settings: Simulationseinstellungen.

    Rückgabe:
        None.
    """
    particles_a = initialize_particles(settings)

    settings.seed = 43
    particles_b = initialize_particles(settings)

    assert not np.array_equal(particles_a.positions, particles_b.positions)
