"""Tests für den Start der Simulation ohne Visualisierung."""

import argparse

import pytest

from particle_life_simulation.__main__ import main, positive_int


@pytest.mark.parametrize("steps", [1, 2, 6])
def test_main_simulation_steps_completed(steps: int) -> None:
    assert main(steps=steps) == 0


def test_positive_int_accepts_valid_positive_integers():
    test_values = [1, 5, 100]

    for value in test_values:
        assert positive_int(value) == value
        assert positive_int(str(value)) == value


def test_positive_int_rejects_zero():
    expected_error_msg = "Anzahl der Simulationsschritte muss höher als 0 sein"

    with pytest.raises(argparse.ArgumentTypeError) as exc_info:
        positive_int(0)
    assert expected_error_msg in str(exc_info.value)


def test_positive_int_rejects_negative_numbers():
    expected_error_msg = "Anzahl der Simulationsschritte muss höher als 0 sein"

    with pytest.raises(argparse.ArgumentTypeError) as exc_info:
        positive_int(-1)
    assert expected_error_msg in str(exc_info.value)


def test_positive_int_rejects_non_integer_strings():
    expected_error_msg = "Keine gültige ganze Zahl"

    with pytest.raises(argparse.ArgumentTypeError) as exc_info:
        positive_int("abc")
    assert expected_error_msg in str(exc_info.value)


def test_positive_int_rejects_floats():
    expected_error_msg = "Keine gültige ganze Zahl"

    with pytest.raises(argparse.ArgumentTypeError) as exc_info:
        positive_int(3.14)
    assert expected_error_msg in str(exc_info.value)
