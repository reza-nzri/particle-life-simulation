# Tests für die Simulation: Platzhalter.
import numpy as np
import pytest

from particle_life_simulation.simulation import apply_damping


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
