# Tests für die Simulation: Platzhalter.

import numpy as np

from particle_life_simulation.simulation import apply_boundary_conditions


# Tests für die Randbehandlung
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
