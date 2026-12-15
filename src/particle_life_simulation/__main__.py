"""Startet einen Simulationslauf ohne Visualisierung."""

import argparse
import sys

from particle_life_simulation.particlelifesimulation import ParticleLifeSimulation


def main(steps: int) -> int:
    """Einstiegspunkt zum starten der Simulation.

    Args:
        steps: die Anzahl an Simulationsschritten die durchgeführt werden soll

    Returns:
        Exit-Code 0 bei erfolgreicher Beendigung.
    """
    parti_sim = ParticleLifeSimulation()
    parti_sim.run(max_steps=steps)
    return 0


def positive_int(value: int) -> int:
    try:
        if isinstance(value, float):
            raise argparse.ArgumentTypeError("Keine gültige ganze Zahl")
        num = int(value)
        if num <= 0:
            raise argparse.ArgumentTypeError(
                "Anzahl der Simulationsschritte muss höher als 0 sein"
            )
        return num
    except ValueError as err:
        raise argparse.ArgumentTypeError("Keine gültige ganze Zahl") from err


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Startet die Particle Life Simulation."
    )

    parser.add_argument(
        "-s",
        "--steps",
        type=positive_int,
        help="Definere die Anzahl an Simulationsschritten. Falls nicht angegeben wird die Simulation endlos ausgeführt",
    )

    args = parser.parse_args()
    sys.exit(main(steps=args.steps))
