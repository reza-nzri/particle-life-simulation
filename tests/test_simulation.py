# Tests für die Simulation: Platzhalter.
import numpy as np
import pytest

from particle_life_simulation.simulation import apply_damping

from particle_life_simulation.simulation import apply_boundary_conditions


def test_damping_reduces_velocity():
    velocities = np.array([[10.0, 0.0]])

    result = apply_damping(velocities, 0.9)

    np.testing.assert_allclose(result, [[9.0, 0.0]])


def test_damping_one_keeps_velocity():
    velocities = np.array([[10.0, 2.0]])

    result = apply_damping(velocities, 1.0)

    np.testing.assert_allclose(result, [[10.0, 2.0]])


def test_damping_zero_stops_particles():
    velocities = np.array([[10.0, 2.0]])

    result = apply_damping(velocities, 0.0)

    np.testing.assert_allclose(result, [[0.0, 0.0]])


def test_damping_outside_valid_range_raises_error():
    velocities = np.array([[10.0, 0.0]])

    with pytest.raises(ValueError):
        apply_damping(velocities, 1.1)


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
