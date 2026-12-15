"""Startet einen kontinuierlichen Simulationslauf ohne Visualisierung."""

import sys
import time

import numpy as np

from particle_life_simulation.config import (
    SimulationSettings,
    create_interaction_matrix,
)
from particle_life_simulation.simulation import ParticleSimulation


def main() -> int:
    """Führt kontinuierlich Simulationsschritte aus.

    Parameter:
        Keine.

    Rückgabe:
        Exit-Code 0 bei erfolgreicher Beendigung.
    """
    seed = 42

    settings = SimulationSettings(
        n_types=4,
        interaction_radius=10.0,
        interaction_matrix=create_interaction_matrix(4, seed),
        seed=seed,
        n_particles=100,
        width=100.0,
        height=100.0,
        damping=0.9,
        dt=0.1,
    )

    simulation = ParticleSimulation(settings)

    # NEU: Verteilung der Partikeltypen ausgeben
    type_counts = np.bincount(
        simulation.particles.types,
        minlength=settings.n_types,
    )

    print("Verteilung der Partikeltypen:")

    for particle_type, count in enumerate(type_counts):
        print(f"Typ {particle_type}: {count} Partikel")

    # NEU: Interaktionsmatrix ausgeben
    print("\nInteraktionsmatrix:")
    print(settings.interaction_matrix)

    step_count = 0

    try:
        while True:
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

            time.sleep(0.5)

    except KeyboardInterrupt:
        print(f"\nSimulation nach {step_count} Schritten beendet.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
