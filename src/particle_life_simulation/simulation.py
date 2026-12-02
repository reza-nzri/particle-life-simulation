# Simulationslogik (Partikel, Kräfte, Zeitschritte): Platzhalter.

import numpy as np

#Randbehandlung: Wrap-around-Prinzip. Das bedeutet: Wenn ein Partikel die Welt auf einer Seite verlässt, 
# erscheint es auf der gegenüberliegenden Seite wieder. 
def apply_boundary_conditions(
    positions: np.ndarray,
    width: float,
    height: float,
) -> np.ndarray:
    """Apply periodic boundary conditions to particle positions."""
    return positions % np.array([width, height])
