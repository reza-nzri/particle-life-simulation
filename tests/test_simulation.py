"""Tests für die Simulationslogik."""

import numpy as np
import pytest

from particle_life_simulation.config import SimulationSettings
from particle_life_simulation.simulation import (
    ParticleSimulation,
    apply_boundary_conditions,
    apply_damping,
    is_within_interaction_radius,
)


# Bestehende Tests für die Interaktionsreichweite
def test_inside_interaction_radius():
    assert is_within_interaction_radius(5, 20)


def test_outside_interaction_radius():
    assert not is_within_interaction_radius(25, 20)


def test_exact_interaction_radius():
    assert is_within_interaction_radius(20, 20)


def test_zero_distance():
    assert is_within_interaction_radius(0, 20)


# Bestehende Tests für die Randbehandlung
def test_right_boundary():
    positions = np.array([[105.0, 50.0]])
    result = apply_boundary_conditions(positions, 100, 100)

    np.testing.assert_array_equal(result, [[5.0, 50.0]])


def test_left_boundary():
    positions = np.array([[-5.0, 50.0]])
    result = apply_boundary_conditions(positions, 100, 100)

    np.testing.assert_array_equal(result, [[95.0, 50.0]])


def test_upper_boundary():
    positions = np.array([[50.0, 105.0]])
    result = apply_boundary_conditions(positions, 100, 100)

    np.testing.assert_array_equal(result, [[50.0, 5.0]])


def test_lower_boundary():
    positions = np.array([[50.0, -5.0]])
    result = apply_boundary_conditions(positions, 100, 100)

    np.testing.assert_array_equal(result, [[50.0, 95.0]])


def test_position_inside_world():
    positions = np.array([[30.0, 40.0]])
    result = apply_boundary_conditions(positions, 100, 100)

    np.testing.assert_array_equal(result, [[30.0, 40.0]])


def test_corner_boundary():
    positions = np.array([[105.0, -5.0]])
    result = apply_boundary_conditions(positions, 100, 100)

    np.testing.assert_array_equal(result, [[5.0, 95.0]])


def test_multiple_particles():
    positions = np.array(
        [
            [105.0, 50.0],
            [-5.0, 50.0],
            [30.0, 40.0],
        ]
    )

    expected = np.array(
        [
            [5.0, 50.0],
            [95.0, 50.0],
            [30.0, 40.0],
        ]
    )

    result = apply_boundary_conditions(positions, 100, 100)

    np.testing.assert_array_equal(result, expected)


def test_rectangular_world():
    positions = np.array([[105.0, 65.0]])
    result = apply_boundary_conditions(positions, 100, 60)

    np.testing.assert_array_equal(result, [[5.0, 5.0]])


# NEU: Tests für die Dämpfung
@pytest.mark.parametrize("damping", [0.0, 0.9, 1.0])
def test_damping(damping: float) -> None:
    """Prüft die Reduzierung der Geschwindigkeiten.

    Parameter:
        damping: Dämpfungsfaktor.

    Rückgabe:
        None.
    """
    velocities = np.array([[10.0, 2.0]])

    result = apply_damping(velocities, damping)

    np.testing.assert_allclose(result, [[10.0 * damping, 2.0 * damping]])


@pytest.mark.parametrize("damping", [-0.1, 1.1])
def test_damping_invalid(damping: float) -> None:
    """Prüft die Ablehnung ungültiger Dämpfungsfaktoren.

    Parameter:
        damping: Ungültiger Dämpfungsfaktor.

    Rückgabe:
        None.
    """
    velocities = np.array([[10.0, 0.0]])

    with pytest.raises(ValueError):
        apply_damping(velocities, damping)


# NEU: Gemeinsame Testsimulation mit zwei Partikeln
@pytest.fixture
def simulation() -> ParticleSimulation:
    """Erstellt eine kontrollierte Simulation mit zwei Partikeln.

    Parameter:
        Keine.

    Rückgabe:
        Initialisierte Testsimulation.
    """
    matrix = np.zeros((4, 4))
    matrix[0, 1] = 1.0
    matrix[1, 0] = 1.0

    settings = SimulationSettings(
        n_types=4,
        interaction_radius=10.0,
        interaction_matrix=matrix,
        seed=42,
        n_particles=2,
        damping=0.5,
        dt=0.2,
    )

    simulation = ParticleSimulation(settings)

    simulation.particles.positions[:] = [
        [10.0, 10.0],
        [14.0, 10.0],
    ]

    simulation.particles.types[:] = [0, 1]

    return simulation


# NEU: Initialisierung der Simulation
def test_simulation_initialization() -> None:
    """Prüft die Initialisierung des Simulationszustands.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    settings = SimulationSettings(
        n_types=4,
        interaction_radius=10.0,
        interaction_matrix=np.zeros((4, 4)),
        seed=42,
        n_particles=100,
    )

    simulation = ParticleSimulation(settings)

    assert simulation.settings is settings
    assert simulation.particles.positions.shape == (100, 2)
    assert simulation.particles.velocities.shape == (100, 2)
    assert simulation.particles.types.shape == (100,)
    assert np.all(simulation.particles.velocities == 0)


# NEU: Anziehung, Abstoßung und neutrale Wechselwirkung
@pytest.mark.parametrize(
    "strength, expected",
    [(1.0, 0.6), (-1.0, -0.6), (0.0, 0.0)],
)
def test_force(
    simulation: ParticleSimulation,
    strength: float,
    expected: float,
) -> None:
    """Prüft Anziehung, Abstoßung und neutrale Wechselwirkung.

    Parameter:
        simulation: Vorbereitete Testsimulation.
        strength: Interaktionsstärke.
        expected: Erwartete Kraft in x-Richtung.

    Rückgabe:
        None.
    """
    simulation.settings.interaction_matrix[0, 1] = strength
    simulation.settings.interaction_matrix[1, 0] = strength

    forces = simulation.calculate_forces()

    np.testing.assert_allclose(
        forces,
        [[expected, 0.0], [-expected, 0.0]],
    )


# NEU: Asymmetrische Wechselwirkungen
def test_asymmetric_force(simulation: ParticleSimulation) -> None:
    """Prüft unterschiedliche Kräfte zwischen zwei Partikeltypen.

    Parameter:
        simulation: Vorbereitete Testsimulation.

    Rückgabe:
        None.
    """
    simulation.settings.interaction_matrix[1, 0] = -0.5

    forces = simulation.calculate_forces()

    np.testing.assert_allclose(
        forces,
        [[0.6, 0.0], [0.3, 0.0]],
    )


# NEU: Grenzfälle der Kraftberechnung
@pytest.mark.parametrize("distance", [0.0, 1e-10, 10.0, 11.0])
def test_no_force(
    simulation: ParticleSimulation,
    distance: float,
) -> None:
    """Prüft die Kraft bei sehr kleinen und großen Abständen.

    Parameter:
        simulation: Vorbereitete Testsimulation.
        distance: Abstand zwischen den Partikeln.

    Rückgabe:
        None.
    """
    simulation.particles.positions[1] = [
        10.0 + distance,
        10.0,
    ]

    forces = simulation.calculate_forces()

    np.testing.assert_allclose(forces, np.zeros((2, 2)))


# NEU: Wechselwirkungen über Weltgrenzen
def test_wrap_force(simulation: ParticleSimulation) -> None:
    """Prüft die Kraftberechnung über periodische Weltgrenzen.

    Parameter:
        simulation: Vorbereitete Testsimulation.

    Rückgabe:
        None.
    """
    simulation.particles.positions[:] = [
        [1.0, 10.0],
        [99.0, 10.0],
    ]

    forces = simulation.calculate_forces()

    np.testing.assert_allclose(
        forces,
        [[-0.8, 0.0], [0.8, 0.0]],
    )


# NEU: Vollständiger Simulationsschritt
def test_step(simulation: ParticleSimulation) -> None:
    """Prüft die Aktualisierung des Simulationszustands.

    Parameter:
        simulation: Vorbereitete Testsimulation.

    Rückgabe:
        None.
    """
    simulation.step()

    np.testing.assert_allclose(
        simulation.particles.velocities,
        [[0.06, 0.0], [-0.06, 0.0]],
    )

    np.testing.assert_allclose(
        simulation.particles.positions,
        [[10.012, 10.0], [13.988, 10.0]],
    )

    np.testing.assert_array_equal(
        simulation.particles.types,
        [0, 1],
    )


# NEU: Randbehandlung während des Simulationsschritts
def test_step_wrap(simulation: ParticleSimulation) -> None:
    """Prüft Wrap-around während eines Simulationsschritts.

    Parameter:
        simulation: Vorbereitete Testsimulation.

    Rückgabe:
        None.
    """
    simulation.settings.interaction_matrix[:] = 0.0

    simulation.particles.positions[0] = [99.9, 10.0]
    simulation.particles.velocities[0] = [2.0, 0.0]

    simulation.step()

    np.testing.assert_allclose(
        simulation.particles.positions[0],
        [0.1, 10.0],
    )

    np.testing.assert_allclose(
        simulation.particles.velocities[0],
        [1.0, 0.0],
    )


# NEU: Mehrere reproduzierbare Simulationsschritte
def test_multiple_steps() -> None:
    """Prüft mehrere Simulationsschritte ohne Visualisierung.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    settings = SimulationSettings(
        n_types=4,
        interaction_radius=10.0,
        interaction_matrix=np.ones((4, 4)),
        seed=42,
        n_particles=20,
    )

    simulation_a = ParticleSimulation(settings)
    simulation_b = ParticleSimulation(settings)

    for _ in range(10):
        simulation_a.step()
        simulation_b.step()

    np.testing.assert_array_equal(
        simulation_a.particles.positions,
        simulation_b.particles.positions,
    )

    np.testing.assert_array_equal(
        simulation_a.particles.velocities,
        simulation_b.particles.velocities,
    )

    np.testing.assert_array_equal(
        simulation_a.particles.types,
        simulation_b.particles.types,
    )

    assert np.all(np.isfinite(simulation_a.particles.positions))
    assert np.all(np.isfinite(simulation_a.particles.velocities))

    assert np.all(simulation_a.particles.positions >= 0)

    assert np.all(
        simulation_a.particles.positions < np.array([settings.width, settings.height])
    )
