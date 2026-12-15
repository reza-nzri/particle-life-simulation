# Contributing Guidelines

Dieses Dokument beschreibt die Coding Conventions und Entwicklungsregeln für das Projekt **Particle Life Simulation**.

<details>
<summary><h2>Sprache und Dokumentation</h2></summary>

- **Code:** Englische Namen für Variablen, Funktionen, Klassen und Module.
- **Kommentare:** Einfaches, verständliches Deutsch.
- **Docstrings:** Einfaches Deutsch.
- **Dokumentation:** Deutsch, einschließlich README und Markdown-Dateien.
- **Commit-Messages:** Englisch.

Kommentare sollen erklären, *warum* etwas gemacht wird, nicht jede offensichtliche Codezeile wiederholen.

<details>
<summary><h3>Google-Style Docstrings</h3></summary>

Für alle Python-Funktionen und Methoden verwenden wir Google-Style Docstrings in einfachem Deutsch.

Jede Funktion erhält einen kurzen Docstring, der ihren Zweck sowie **Input (Parameter)** und **Output (Rückgabewert)** beschreibt. Bei Funktionen ohne Rückgabewert wird dies entsprechend angegeben.

Docstrings enthalten eine kurze Beschreibung sowie bei Bedarf folgende Abschnitte:

- `Args`: Parameter und deren Bedeutung.
- `Returns`: Rückgabewert und dessen Bedeutung.
- `Raises`: Mögliche Exceptions.

<details>
<summary>Illustratives Beispiel:</summary>

```python
def add_numbers(a: int, b: int) -> int:
    """Addiert zwei Zahlen.

    Args:
        a (int): Erste Zahl.
        b (int): Zweite Zahl.

    Returns:
        int: Summe der beiden Zahlen.
    """
    return a + b
```
</details>

**Quelle:** [Google Python Style Guide – Docstrings](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)
</details>

<details>
<summary><h3>Module-Docstrings</h3></summary>

Jede Python-Datei im Projekt (einschließlich Skripten, Modulen und Testdateien) beginnt mit einem kurzen Module-Docstring.

**Position:** Ganz am Anfang der Python-Datei, vor allen Imports, Konstanten, Klassen und Funktionen.

Der Module-Docstring beschreibt den Zweck der Datei, ihre Aufgaben und Rolle innerhalb des Projekts.

Bei relevanten Änderungen muss der Module-Docstring aktualisiert werden.

<details>
<summary>Illustratives Beispiel:</summary>

```python
"""Berechnet die Wechselwirkungen zwischen Partikeln.

Dieses Modul berechnet Anziehungs- und Abstoßungskräfte
zwischen Partikeln innerhalb der Simulation.

Typical usage example:

    from particle_life_simulation.simulation import calculate_force
    force = calculate_force(particle_a, particle_b)
"""

import numpy as np
```

</details>

**Quellen:**

- [Google Python Style Guide – Modules](https://google.github.io/styleguide/pyguide.html#382-modules)
- [PEP 257 – Docstring Conventions](https://peps.python.org/pep-0257/)

</details>

</details>

<details>
<summary><h2>Naming Conventions</h2></summary>

| Element | Konvention | Beispiel |
| --- | --- | --- |
| Variablen | `snake_case` | `first_name`, `total_count` |
| Funktionen | `snake_case` | `calculate_average()` |
| Konstanten | `UPPER_SNAKE_CASE` | `MAX_SPEED = 100` |
| Klassen | `PascalCase` | `ParticleSimulation` |
| Module/Dateien | `snake_case` | `particle_system.py` |
| Private Variablen | `_snake_case` | `_internal_value` |

Die Benennung orientiert sich an [PEP 8](https://peps.python.org/pep-0008/). Namen sollen eindeutig und verständlich sein.

</details>

<details>
<summary><h2>Python Coding Conventions</h2></summary>

- **PEP 8:** Einheitlicher Python-Code-Stil.
- **Type Hints:** Für alle Funktionen und Methoden Parameter- und Rückgabetypen angeben (PEP 484). Variablen bei Bedarf typisieren.
- **PEP 257:** Docstrings für Funktionen, Klassen und Module verwenden.
- **DRY:** Unnötige Code-Duplikate vermeiden.
- **KISS:** Einfache und verständliche Lösungen bevorzugen.
- **Single Responsibility:** Funktionen und Klassen sollen klar abgegrenzte Aufgaben erfüllen.
- **Imports:** Standardbibliothek, externe Pakete und lokale Module getrennt importieren.
- **Fehlerbehandlung:** Konkrete Exceptions verwenden und Fehler nicht stillschweigend ignorieren.
- **Dependencies:** Nur benötigte Pakete hinzufügen und mit `uv` verwalten.

</details>

<details>
<summary><h2>Projektarchitektur</h2></summary>

- Simulationslogik und Visualisierung bleiben getrennt.
- Die Simulationslogik muss ohne grafische Oberfläche ausführbar und testbar sein.
- Konfigurationsparameter werden zentral verwaltet.
- Neue Module sollen eine eindeutige Aufgabe erfüllen.
- Architekturänderungen werden in [docs/architecture.md](docs/architecture.md) dokumentiert.

</details>

<details>
<summary><h2>Tests und Codequalität</h2></summary>

Für neue Funktionen und Fehlerbehebungen sollen passende Tests geschrieben werden.

**Tests ausführen:**

```powershell
uv run pytest
```

**Code prüfen:**

```powershell
uv run ruff check .
```

**Formatierung überprüfen:**

```powershell
uv run ruff format --check .
```

**Code formatieren:**

```powershell
uv run ruff format .
```

**Testabdeckung messen:**

```powershell
uv run pytest --cov=particle_life_simulation --cov-report=term-missing
```

Für die Kernlogik der Simulation wird eine Testabdeckung von mindestens **70 %** angestrebt.

</details>

<details>
<summary><h2>Git Workflow</h2></summary>

- Änderungen auf eigenen Feature Branches entwickeln.
- Kleine, thematisch zusammengehörige Commits erstellen.
- Vor einem Pull Request Tests und Codeprüfungen ausführen.
- Pull Requests vor dem Merge überprüfen.
- Keine unnötigen oder automatisch generierten Dateien committen.

</details>

<details>
<summary><h2>Conventional Commits</h2></summary>

**Format:** `type(scope): kurze Beschreibung`

| Type | Bedeutung | Beispiel |
| --- | --- | --- |
| `feat` | Neue Funktion | `feat: add particle movement` |
| `fix` | Fehlerbehebung | `fix: correct particle velocity` |
| `docs` | Dokumentation | `docs: update README` |
| `refactor` | Code verbessern, ohne Verhalten zu ändern | `refactor: simplify force calculation` |
| `test` | Tests hinzufügen oder ändern | `test: add simulation tests` |
| `chore` | Projektverwaltung und Wartung | `chore: initialize project` |
| `ci` | CI/CD-Konfiguration | `ci: add GitHub Actions workflow` |
| `build` | Build-System und Dependencies | `build: add numpy dependency` |
| `perf` | Performance verbessern | `perf: optimize particle interactions` |
| `style` | Formatierung ohne Logikänderung | `style: format Python files` |

<details>
<summary>Beispiel mit Scope:</summary>

`feat(simulation): implement particle attraction`

- `feat` = Art der Änderung
- `simulation` = betroffener Projektbereich (optional)
- `implement particle attraction` = kurze Beschreibung

</details>

**Empfehlung:** Commit-Messages auf Englisch und im Imperativ schreiben. So bleibt die Git-History einheitlich.

<details>
<summary><h3>Branch Naming Conventions</h3></summary>

Branch-Namen müssen eindeutig, verständlich und dem zugehörigen GitHub Issue zuordenbar sein.

**Format:** `<type>/<issue-number>-<short-description>`

| Type | Bedeutung | Beispiel |
| --- | --- | --- |
| `feat` | Neue Funktion | `feat/35-particle-movement` |
| `fix` | Fehlerbehebung | `fix/36-boundary-handling` |
| `docs` | Dokumentation | `docs/34-branch-naming-convention` |
| `refactor` | Codeverbesserung | `refactor/37-force-calculation` |
| `test` | Tests | `test/38-particle-interactions` |
| `chore` | Projektverwaltung und Wartung | `chore/39-update-dependencies` |
| `ci` | CI/CD-Konfiguration | `ci/40-python-matrix` |
| `build` | Build-System und Dependencies | `build/41-add-numpy` |
| `perf` | Performanceoptimierung | `perf/42-optimize-simulation` |
| `style` | Formatierung | `style/43-format-python-files` |

**Regeln:**

- Branch-Namen werden auf Englisch geschrieben.
- Nur Kleinbuchstaben, Zahlen und Bindestriche verwenden. `/` trennt den Type vom restlichen Namen.
- Die Nummer des zugehörigen GitHub Issues muss enthalten sein.
- Die Beschreibung soll kurz, eindeutig und aussagekräftig sein.
- Die Branch-Typen orientieren sich an unseren Conventional Commits.
- Mehrere Branches pro Issue sind zulässig, sofern sie unterschiedliche Teilaufgaben bearbeiten.
- Geschützte Branches wie `main` sind von dieser Namenskonvention ausgenommen.

**Referenzen:**

- [Git – Reference Naming Rules](https://git-scm.com/docs/git-check-ref-format)
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)

</details>
</details>

<details>
<summary><h2>Pull Requests</h2></summary>

Ein Pull Request sollte:

- Eine klare Beschreibung der Änderung enthalten.
- Auf ein zugehöriges Issue verweisen, falls vorhanden.
- Nur zusammengehörige Änderungen enthalten.
- Erfolgreiche Tests und Codeprüfungen vorweisen.
- Bei Bedarf die Dokumentation aktualisieren.

</details>

<details>
<summary><h3>Referenzen</h3></summary>

- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 257 – Docstring Conventions](https://peps.python.org/pep-0257/)
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
</details>
