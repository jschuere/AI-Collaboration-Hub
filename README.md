# AI Collaboration Hub

Gemeinsamer Arbeitsbereich für ChatGPT, Claude und menschliche Projektleitung. GitHub Issues sind die Aufgabenquelle, Pull Requests die Review-Einheit. Keine Modell-API oder automatische Modellaufrufe erforderlich.

## Start
1. Lies AGENTS.md und TASKS.md.
2. Öffne das aktive Issue und prüfe HANDOVER.md sowie dessen jüngste Kommentare.
3. Arbeite auf einem eigenen Branch; erstelle einen Pull Request mit Tests und Übergabe.
4. Die andere KI prüft den PR; bei Fehlern folgt eine weitere Iteration.
5. Menschliche Freigabe vor Merge.

Pilot: deterministische Python-Funktion zur MRT-Relaxation, ohne externe Abhängigkeiten. Tests: `python -m unittest discover -s tests -v`.

Dieses Repository ist öffentlich, sofern nicht vom Eigentümer geändert. Keine vertraulichen Daten, Zugangsschlüssel oder Kundendaten einstellen. Modelle werden manuell gestartet; GitHub ist kein autonomer Modell-Orchestrator.
