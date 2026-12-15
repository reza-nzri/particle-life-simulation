"""Tests für den Start der Simulation ohne Visualisierung."""

import pytest

from particle_life_simulation.__main__ import main


def test_main_default_types(capsys: pytest.CaptureFixture[str]) -> None:
    """Prüft den erfolgreichen Standardstart mit vier Partikeltypen.

    Args:
        capsys: Erfasst die Konsolenausgabe.

    Returns:
        None.
    """
    assert main() == 0
    lines = capsys.readouterr().out.splitlines()
    assert sum(line.startswith("Typ ") for line in lines) == 4


@pytest.mark.parametrize("n_types", [1, 2, 6])
def test_main_configurable_types(
    capsys: pytest.CaptureFixture[str], n_types: int
) -> None:
    """Prüft, ob der Simulationsstart die übergebene Typanzahl verwendet.

    Args:
        capsys: Erfasst die Konsolenausgabe.
        n_types: Anzahl der Partikeltypen.

    Returns:
        None.
    """
    assert main(n_types=n_types) == 0
    lines = capsys.readouterr().out.splitlines()
    assert sum(line.startswith("Typ ") for line in lines) == n_types
