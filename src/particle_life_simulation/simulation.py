# Simulationslogik (Partikel, Kräfte, Zeitschritte): Platzhalter.

import numpy as np

def apply_damping(
    velocities: np.ndarray,
    damping: float,
) -> np.ndarray:
    """Reduce particle velocities according to the damping factor."""
    if not 0.0 <= damping <= 1.0:
        raise ValueError("damping must be between 0.0 and 1.0")

    return velocities * damping

# Randbehandlung: Wrap-around-Prinzip. Das bedeutet: Wenn ein Partikel die Welt auf einer Seite verlässt,
# erscheint es auf der gegenüberliegenden Seite wieder.
def apply_boundary_conditions(
    positions: np.ndarray,
    width: float,
    height: float,
) -> np.ndarray:
    """Apply periodic boundary conditions to particle positions."""
    return positions % np.array([width, height])
