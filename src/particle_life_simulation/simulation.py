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



# Hallo Madleen für deine step funktion 
# Zuerst wird die Geschwindigkeit durch die berechneten Kräfte aktualisiert.
self.particles.velocities += forces * self.settings.time_step

# Die Dämpfung verringert die Geschwindigkeit entsprechend dem zentralen damping-Wert.
self.particles.velocities = apply_damping(
    self.particles.velocities,
    self.settings.damping,
)

# Anschließend werden die Positionen mit den gedämpften Geschwindigkeiten aktualisiert.
self.particles.positions += (
    self.particles.velocities * self.settings.time_step
)