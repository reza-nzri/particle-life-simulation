
# Simulationslogik (Partikel, Kräfte, Zeitschritte): Platzhalter.

import numpy as np


# Randbehandlung: Wrap-around-Prinzip.
# Verlässt ein Partikel die Welt auf einer Seite,
# erscheint es auf der gegenüberliegenden Seite wieder.
def apply_boundary_conditions(
    positions: np.ndarray,
    width: float,
    height: float,
) -> np.ndarray:
    """Apply periodic boundary conditions to particle positions."""
    return positions % np.array([width, height])


def is_within_interaction_radius(
    distance: float,
    interaction_radius: float,
) -> bool:
    """Check whether a particle is within the interaction radius."""
    return distance <= interaction_radius


# Simulation settings fehlen noch
# Sie prüft die Interaktionsreichweite und gibt für jedes Partikel
# einen Kraftvektor zurück.
class ParticleSimulation:
    # Euer __init__ und weitere Methoden stehen hier.

    def calculate_forces(self) -> np.ndarray:
        """Calculate forces between particles within the interaction radius."""
        positions = self.particles.positions
        types = self.particles.types
        interaction_matrix = self.settings.interaction_matrix
        interaction_radius = self.settings.interaction_radius

        world_size = np.array(
            [
                self.settings.width,
                self.settings.height,
            ]
        )

        forces = np.zeros_like(positions, dtype=float)

        for i in range(len(positions)):
            for j in range(len(positions)):
                if i == j:
                    continue

                # Kürzesten Abstand unter Berücksichtigung von Wrap-around berechnen
                direction = positions[j] - positions[i]
                direction -= world_size * np.round(direction / world_size)
                distance = np.linalg.norm(direction)

                # Bei Abstand auf oder außerhalb des Radius gibt es keine Kraft
                if distance == 0 or distance >= interaction_radius:
                    continue

                strength = interaction_matrix[types[i], types[j]]

                # Beispiel-Kraftfunktion: Die Kraft nimmt zum Rand hin ab.
                force_magnitude = strength * (1 - distance / interaction_radius)
                forces[i] += force_magnitude * direction / distance

        return forces
