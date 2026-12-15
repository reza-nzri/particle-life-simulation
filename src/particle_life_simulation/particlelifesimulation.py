import time

import numpy as np

from particle_life_simulation.config import (
    DEFAULT_PARTICLE_TYPES,
    FPS_LIMIT,
    SimulationSettings,
    create_interaction_matrix,
)
from particle_life_simulation.simulation import ParticleSimulation

ONE_SECOND: float = 1.0


class ParticleLifeSimulation:
    def __init__(self) -> None:
        self.steps: int = 0
        self.running = True
        self.last_frame_time = 0
        self.real_fps = 0
        self.fps = 0
        self.target_frame_time = ONE_SECOND / FPS_LIMIT

    def run(
        self,
        max_steps: int | None,
        continuous: bool = False,
        n_types: int = DEFAULT_PARTICLE_TYPES,
    ) -> None:
        """Bereitet die Simulation vor um führt sie aus.

        Args:
            max_steps: Die Anzahl der Simulationsschritte, welche durchlaufen werden sollen. Falls kein Argument angegeben wurde ist None.
            continuous: Zeigt an ob die Simulationsschritte
            n_types: Anzahl der Partikeltypen.

        Returns:
            None
        """

        if max_steps is None:
            continuous = True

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

        try:
            while self.running and (max_steps is None or self.steps < max_steps):
                frame_start = time.perf_counter()
                settings.dt = frame_start - self.last_frame_time

                simulation.step()
                self.steps += 1

                self.render_terminal(simulation)

                work_time = time.perf_counter() - frame_start
                sleep_time = max(0.0, self.target_frame_time - work_time)
                time.sleep(sleep_time)

                frame_time = time.perf_counter() - frame_start
                self.real_fps = ONE_SECOND / frame_time if frame_time > 0 else 0.0
                self.fps = ONE_SECOND / work_time

                print(f"FPS: {self.fps}")
                print(f"real_FPS: {self.real_fps}")

        except KeyboardInterrupt:
            pass

        print(f"\nSimulation nach {self.steps} Schritten beendet.")

    def render_terminal(self, simulation: ParticleSimulation) -> None:
        """
        Args:
            simulation: die Instance der ParticleSimulation
            n_types: Anzahl der Partikeltypen.

            Returns:
                None

        """
        print(f"\n--- Simulationsschritt {self.steps} ---")

        print("Positionen der ersten fünf Partikel:")
        print(simulation.particles.positions[:5])

        print("Geschwindigkeiten der ersten fünf Partikel:")
        print(simulation.particles.velocities[:5])

        print(
            "Alle Werte endlich:",
            np.all(np.isfinite(simulation.particles.positions))
            and np.all(np.isfinite(simulation.particles.velocities)),
        )
