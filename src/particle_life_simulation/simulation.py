"""Simulationslogik für Partikel, Kräfte und Zeitschritte."""

import numpy as np
from numpy.typing import NDArray

# NEU: Verknüpfung mit Konfiguration und Partikelinitialisierung
from particle_life_simulation.config import SimulationSettings
from particle_life_simulation.particles import initialize_particles

# NEU: Mindestabstand für numerische Stabilität
MIN_DISTANCE = 1e-9


def apply_damping(
    velocities: NDArray[np.float64],
    damping: float,
) -> NDArray[np.float64]:
    """Reduziert die Geschwindigkeiten anhand des Dämpfungsfaktors.

    Parameter:
        velocities: Aktuelle Geschwindigkeiten der Partikel.
        damping: Dämpfungsfaktor zwischen 0 und 1.

    Rückgabe:
        Gedämpfte Geschwindigkeiten der Partikel.
    """
    if not 0.0 <= damping <= 1.0:
        raise ValueError("Die Dämpfung muss zwischen 0 und 1 liegen.")

    return velocities * damping


# Randbehandlung: Wrap-around-Prinzip.
# Verlässt ein Partikel die Welt auf einer Seite,
# erscheint es auf der gegenüberliegenden Seite wieder.
def apply_boundary_conditions(
    positions: NDArray[np.float64],
    width: float,
    height: float,
) -> NDArray[np.float64]:
    """Wendet periodische Randbedingungen auf die Partikelpositionen an.

    Parameter:
        positions: Aktuelle Positionen der Partikel.
        width: Breite der Simulationswelt.
        height: Höhe der Simulationswelt.

    Rückgabe:
        Korrigierte Positionen innerhalb der Simulationswelt.
    """
    return positions % np.array([width, height])


def is_within_interaction_radius(
    distance: float,
    interaction_radius: float,
) -> bool:
    """Prüft, ob ein Partikel innerhalb der Interaktionsreichweite liegt.

    Parameter:
        distance: Abstand zwischen zwei Partikeln.
        interaction_radius: Maximale Interaktionsreichweite.

    Rückgabe:
        True, wenn der Abstand innerhalb der Reichweite liegt.
    """
    return distance <= interaction_radius


class ParticleSimulation:
    """Verwaltet die Partikel und führt Simulationsschritte aus."""

    # NEU: Initialisierung der Simulation
    def __init__(self, settings: SimulationSettings) -> None:
        """Initialisiert die Simulation.

        Parameter:
            settings: Zentrale Einstellungen der Simulation.

        Rückgabe:
            None.
        """
        self.settings = settings
        self.particles = initialize_particles(settings)

    # GEÄNDERT: Type Hint und Docstring
    def calculate_forces(self) -> NDArray[np.float64]:
        """Berechnet die resultierenden Kräfte auf alle Partikel.

        Parameter:
            Keine zusätzlichen Parameter.

        Rückgabe:
            Kraftvektoren aller Partikel in x- und y-Richtung.
        """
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

        forces = np.zeros_like(positions, dtype=np.float64)

        for i in range(len(positions)):
            for j in range(len(positions)):
                if i == j:
                    continue

                # Kürzesten Abstand unter Berücksichtigung von Wrap-around berechnen
                direction = positions[j] - positions[i]
                direction -= world_size * np.round(direction / world_size)
                distance = float(np.linalg.norm(direction))

                if distance <= MIN_DISTANCE or not is_within_interaction_radius(
                    distance, interaction_radius
                ):
                    continue

                strength = interaction_matrix[types[i], types[j]]

                # Die Kraft nimmt mit zunehmendem Abstand ab.
                force_magnitude = strength * (1 - distance / interaction_radius)
                forces[i] += force_magnitude * (direction / distance)

        return forces

    # NEU: Vollständiger Simulationsschritt
    def step(self) -> None:
        """Führt einen vollständigen Simulationsschritt aus.

        Parameter:
            Keine zusätzlichen Parameter.

        Rückgabe:
            None. Positionen und Geschwindigkeiten werden aktualisiert.
        """
        forces = self.calculate_forces()

        # Geschwindigkeiten anhand der Kräfte aktualisieren.
        self.particles.velocities += forces * self.settings.dt

        # Vorhandene Dämpfungsfunktion anwenden.
        self.particles.velocities = apply_damping(
            self.particles.velocities,
            self.settings.damping,
        )

        # Positionen anhand der neuen Geschwindigkeiten aktualisieren.
        self.particles.positions += self.particles.velocities * self.settings.dt

        # Vorhandene Randbehandlung anwenden.
        self.particles.positions = apply_boundary_conditions(
            self.particles.positions,
            self.settings.width,
            self.settings.height,
        )
