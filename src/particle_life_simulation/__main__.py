"""Startet einen Simulationslauf ohne Visualisierung."""

import argparse
import sys
import time

import numpy as np

from particle_life_simulation.config import (
    DEFAULT_PARTICLE_TYPES,
    SimulationSettings,
    create_interaction_matrix,
)
from particle_life_simulation.simulation import ParticleSimulation


# GEÄNDERT: Kontinuierlicher Modus ist optional.
def main(continuous: bool = False, n_types: int = DEFAULT_PARTICLE_TYPES) -> int:
    """Führt Simulationsschritte ohne Visualisierung aus.

    Args:
        continuous: Bei True läuft die Simulation bis zum Abbruch.
            Standardmäßig endet sie nach zehn Schritten.
        n_types: Anzahl der Partikeltypen.

    Returns:
        Exit-Code 0 bei erfolgreicher Beendigung.

    Raises:
        ValueError: Die Anzahl der Partikeltypen ist kleiner als eins.
    """
    seed = 42

    settings = SimulationSettings(
        n_types=n_types,
        interaction_radius=10.0,
        interaction_matrix=create_interaction_matrix(n_types, seed),
        seed=seed,
        n_particles=100,
        width=100.0,
        height=100.0,
        damping=0.9,
        dt=0.1,
    )

    simulation = ParticleSimulation(settings)

    type_counts = np.bincount(
        simulation.particles.types,
        minlength=settings.n_types,
    )

    print("Verteilung der Partikeltypen:")

    for particle_type, count in enumerate(type_counts):
        print(f"Typ {particle_type}: {count} Partikel")

    print("\nInteraktionsmatrix:")
    print(settings.interaction_matrix)

    step_count = 0

    try:
        # GEÄNDERT: Standardmäßig nur zehn Schritte ausführen.
        while continuous or step_count < 10:
            simulation.step()
            step_count += 1

            print(f"\n--- Simulationsschritt {step_count} ---")

            print("Positionen der ersten fünf Partikel:")
            print(simulation.particles.positions[:5])

            print("Geschwindigkeiten der ersten fünf Partikel:")
            print(simulation.particles.velocities[:5])

            print(
                "Alle Werte endlich:",
                np.all(np.isfinite(simulation.particles.positions))
                and np.all(np.isfinite(simulation.particles.velocities)),
            )

            # GEÄNDERT: Wartezeit nur im kontinuierlichen Modus.
            if continuous:
                time.sleep(0.5)

    except KeyboardInterrupt:
        pass

    print(f"\nSimulation nach {step_count} Schritten beendet.")

    return 0


if __name__ == "__main__":
    # NEU: Auswahl des Ausführungsmodus über das Terminal.
    parser = argparse.ArgumentParser(
        description="Startet die Particle Life Simulation."
    )

    parser.add_argument(
        "--continuous",
        action="store_true",
        help="Führt die Simulation kontinuierlich aus.",
    )

    args = parser.parse_args()
    sys.exit(main(continuous=args.continuous))
