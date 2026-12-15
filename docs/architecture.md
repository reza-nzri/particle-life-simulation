# Softwarearchitektur

## Überblick

Particle Life ist eine zweidimensionale Partikelsimulation. Die Architektur trennt die Berechnung des Simulationszustands von seiner grafischen Darstellung. Dadurch können Simulation, Tests und Benchmarks ohne grafisches Fenster ausgeführt werden.

## Architekturdiagramm

```mermaid
flowchart TD
    Config["config.py<br/>Simulationsparameter und Seed"]
    Simulation["simulation.py<br/>Zustand und Simulationsschritte"]
    State[("Partikelzustand<br/>Positionen, Geschwindigkeiten, Typen")]
    Visualization["visualization.py<br/>Grafische Darstellung mit VisPy"]
    Tests["tests/<br/>Unit Tests"]
    Benchmark["benchmarks/benchmark_simulation.py<br/>Laufzeitmessung"]
    Display["Grafisches Fenster"]

    Config -->|Parameter| Simulation
    Simulation -->|verwaltet und aktualisiert| State
    State -->|aktueller Zustand| Visualization
    Visualization -->|zeichnet Partikel| Display
    Tests -->|prüfen die Kernlogik| Simulation
    Benchmark -->|führt Schritte aus und misst Laufzeit| Simulation
```

## UML-Komponentendiagramm

Das folgende UML-Diagramm zeigt die Komponenten der Anwendung und ihre Abhängigkeiten.

```mermaid
classDiagram
    direction TB

    class ParticleType {
        +int id
        +str name
        +str color
    }

    class ParticleData {
        +ndarray positions
        +ndarray velocities
        +ndarray types
    }

    class SimulationSettings {
        +int n_particles
        +float damping
        +float interaction_radius
        +ndarray interaction_matrix
    }

    class ParticleSimulation {
        +ParticleData particles
        +step()
        +calculate_forces()
    }

    class ParticleVisualization {
        +render(particles)
    }

    ParticleSimulation *-- ParticleData : verwaltet
    ParticleSimulation --> SimulationSettings : verwendet
    ParticleData --> ParticleType : gehoert zu
    ParticleVisualization ..> ParticleData : liest
    ParticleVisualization ..> ParticleType : verwendet Farben
```

## Verantwortlichkeiten

| Komponente | Aufgabe |
|---|---|
| `config.py` | Enthält `SimulationSettings` und verwaltet zentrale Parameter wie Partikelzahl, Interaktionsmatrix, Reichweite, Dämpfung, Zeitschritt und Seed. `DEFAULT_PARTICLE_TYPES` legt vier Typen für den regulären Start fest. `main()` kann über `n_types` eine andere Anzahl ab eins verwenden. |
| `particles.py` | Enthält `ParticleData` zur Speicherung der Positionen, Geschwindigkeiten und Typ-IDs aller Partikel sowie `ParticleType` für Name und Farbe. Jeder Typ, der dargestellt werden soll, braucht einen Eintrag in `PARTICLE_TYPES`. Neue Einträge erhalten die nächste ID und eine eigene Farbe. `get_type_colors(n_types)` liefert die Farben in der Reihenfolge der Typ-IDs. |
| `simulation.py` | Enthält `ParticleSimulation`. Berechnet die Wechselwirkungen zwischen Partikeln und aktualisiert ihre Positionen und Geschwindigkeiten bei jedem Simulationsschritt. |
| `visualization.py` | Für Milestone 3 ist `ParticleVisualization` geplant. Sie soll die Partikeltypen und ihre Bewegungen grafisch darstellen. |
| `tests/` | Enthält automatisierte Tests für Konfiguration, Partikeldaten und Simulationslogik, die ohne grafisches Fenster ausgeführt werden können. |
| `benchmarks/benchmark_simulation.py` | Misst die Laufzeit von Simulationsschritten für unterschiedliche Partikelzahlen ohne grafisches Fenster. |


## Datenfluss

1. Die Konfiguration legt die Simulationsparameter und gegebenenfalls einen Zufalls-Seed fest.
2. Die Simulation initialisiert die Partikel mit Position, Geschwindigkeit und Typ.
3. Bei jedem Simulationsschritt berechnet die Simulation die Wechselwirkungen und aktualisiert Positionen und Geschwindigkeiten.
4. Die Visualisierung liest den aktuellen Zustand und zeichnet die Partikel. Sie berechnet keine Partikelkräfte.
5. Tests und Benchmarks greifen direkt auf die Simulationslogik zu. Sie benötigen keine Visualisierung.

## Zentrale Designentscheidungen

- **Trennung von Berechnung und Darstellung:** Die Simulation funktioniert unabhängig von der grafischen Oberfläche.
- **Zentrale Konfiguration:** Parameter werden nicht als verstreute feste Zahlen im Code gespeichert.
- **Reproduzierbarkeit:** Ein festgelegter Seed ermöglicht wiederholbare Initialisierungen.
- **Testbarkeit:** Die Kernlogik lässt sich ohne GUI testen.
- **Leistungsmessung:** Benchmarks messen Simulationsschritte unabhängig vom Rendering.
