"""Tests für die Simulationslogik."""

import numpy as np
import pytest

from particle_life_simulation.simulation import (
    apply_boundary_conditions,
    apply_damping,
)
