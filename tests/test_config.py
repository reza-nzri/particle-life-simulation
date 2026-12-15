"""Tests für Simulationskonfiguration, Interaktionsmatrix und Typfarben."""

import numpy as np
import pytest

from particle_life_simulation.config import (
    SimulationSettings,
    create_interaction_matrix,
)


@pytest.mark.parametrize("n_types", [4, 6])
def test_matrix_shape(n_types: int) -> None:
    """Prüft die Matrixgröße für verschiedene Typanzahlen.

    Parameter:
        n_types: Anzahl der Partikeltypen.

    Rückgabe:
        None.
    """
    matrix = create_interaction_matrix(n_types, seed=42)

    assert matrix.shape == (n_types, n_types)


@pytest.mark.parametrize("n_types", [4, 6])
def test_type_colors(n_types: int) -> None:
    """Prüft, ob jede Typ-ID einen eigenen Farbnamen hat.

    Args:
        n_types: Anzahl der Partikeltypen.

    Returns:
        None.
    """
    settings = SimulationSettings(n_types, 5.0, np.zeros((n_types, n_types)))

    colors = settings.type_colors

    assert len(colors) == n_types
    assert len(set(colors)) == n_types


def test_matrix_values() -> None:
    """Prüft den Wertebereich der Zufallsmatrix.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    matrix = create_interaction_matrix(4, seed=42)

    assert np.all(matrix >= -1)
    assert np.all(matrix <= 1)


def test_same_seed() -> None:
    """Prüft identische Matrizen bei gleichem Seed.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    matrix_a = create_interaction_matrix(4, seed=42)
    matrix_b = create_interaction_matrix(4, seed=42)

    np.testing.assert_array_equal(matrix_a, matrix_b)


def test_different_seeds() -> None:
    """Prüft unterschiedliche Matrizen bei unterschiedlichen Seeds.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    matrix_a = create_interaction_matrix(4, seed=42)
    matrix_b = create_interaction_matrix(4, seed=43)

    assert not np.array_equal(matrix_a, matrix_b)


def test_custom_matrix() -> None:
    """Prüft die Speicherung einer eigenen asymmetrischen Matrix.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    matrix = np.array(
        [
            [0.5, -0.3, 0.8, 0.0],
            [-0.7, 0.2, 0.0, 0.4],
            [0.1, 0.6, -0.4, -0.2],
            [0.0, -0.5, 0.7, 0.3],
        ]
    )

    settings = SimulationSettings(
        n_types=4,
        interaction_radius=5.0,
        interaction_matrix=matrix,
    )

    np.testing.assert_array_equal(settings.interaction_matrix, matrix)


def test_invalid_number_of_types() -> None:
    """Prüft die Mindestanzahl der Partikeltypen.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        create_interaction_matrix(3)

    with pytest.raises(ValueError):
        SimulationSettings(3, 5.0, np.zeros((3, 3)))


def test_invalid_matrix_shape() -> None:
    """Prüft die Ablehnung einer falsch dimensionierten Matrix.

    Parameter:
        Keine.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        SimulationSettings(4, 5.0, np.zeros((3, 3)))


@pytest.mark.parametrize("value", [np.nan, np.inf, -np.inf])
def test_invalid_matrix_values(value: float) -> None:
    """Prüft die Ablehnung nicht endlicher Matrixwerte.

    Parameter:
        value: Ungültiger Matrixwert.

    Rückgabe:
        None.
    """
    matrix = np.zeros((4, 4))
    matrix[0, 1] = value

    with pytest.raises(ValueError):
        SimulationSettings(4, 5.0, matrix)


@pytest.mark.parametrize("radius", [0.0, -1.0, np.nan, np.inf])
def test_invalid_radius(radius: float) -> None:
    """Prüft die Ablehnung ungültiger Reichweiten.

    Parameter:
        radius: Ungültige Interaktionsreichweite.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        SimulationSettings(4, radius, np.zeros((4, 4)))


@pytest.mark.parametrize("n_particles", [0, -1])
def test_invalid_particle_count(n_particles: int) -> None:
    """Prüft die Ablehnung einer ungültigen Partikelanzahl.

    Parameter:
        n_particles: Ungültige Partikelanzahl.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        SimulationSettings(4, 5.0, np.zeros((4, 4)), n_particles=n_particles)


@pytest.mark.parametrize("width", [0.0, -1.0, np.nan, np.inf])
def test_invalid_width(width: float) -> None:
    """Prüft die Ablehnung einer ungültigen Weltbreite.

    Parameter:
        width: Ungültige Weltbreite.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        SimulationSettings(4, 5.0, np.zeros((4, 4)), width=width)


@pytest.mark.parametrize("height", [0.0, -1.0, np.nan, np.inf])
def test_invalid_height(height: float) -> None:
    """Prüft die Ablehnung einer ungültigen Welthöhe.

    Parameter:
        height: Ungültige Welthöhe.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        SimulationSettings(4, 5.0, np.zeros((4, 4)), height=height)


# NEU: Tests für den Dämpfungsfaktor
@pytest.mark.parametrize("damping", [-0.1, 1.1, np.nan, np.inf, -np.inf])
def test_invalid_damping(damping: float) -> None:
    """Prüft die Ablehnung ungültiger Dämpfungsfaktoren.

    Parameter:
        damping: Ungültiger Dämpfungsfaktor.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        SimulationSettings(4, 5.0, np.zeros((4, 4)), damping=damping)


@pytest.mark.parametrize("damping", [0.0, 1.0])
def test_valid_damping(damping: float) -> None:
    """Prüft die gültigen Grenzen des Dämpfungsfaktors.

    Parameter:
        damping: Gültiger Dämpfungsfaktor.

    Rückgabe:
        None.
    """
    settings = SimulationSettings(4, 5.0, np.zeros((4, 4)), damping=damping)

    assert settings.damping == damping


# NEU: Tests für den Zeitschritt
@pytest.mark.parametrize("dt", [0.0, -0.1, np.nan, np.inf, -np.inf])
def test_invalid_dt(dt: float) -> None:
    """Prüft die Ablehnung ungültiger Zeitschritte.

    Parameter:
        dt: Ungültiger Zeitschritt.

    Rückgabe:
        None.
    """
    with pytest.raises(ValueError):
        SimulationSettings(4, 5.0, np.zeros((4, 4)), dt=dt)
