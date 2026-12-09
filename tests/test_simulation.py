# Tests für die Simulation: Platzhalter.

from particle_life_simulation.simulation import (
    is_within_interaction_radius,
)


def test_inside_interaction_radius():
    assert is_within_interaction_radius(5, 20)


def test_outside_interaction_radius():
    assert not is_within_interaction_radius(25, 20)


def test_exact_interaction_radius():
    assert is_within_interaction_radius(20, 20)


def test_zero_distance():
    assert is_within_interaction_radius(0, 20)
