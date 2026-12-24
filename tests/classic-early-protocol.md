# Testprotokoll für Classic 1–3
Dieses Protokoll dient künftiger empirischer Forschung und unserem eigenen Prototyp, nicht der Rekonstruktion der NES-Spiele. Alle Spieltests derzeit **NOT RUN**.
 
## A. Originalbeobachtung (nur autorisierter Zugang)
- NES-Original oder eindeutig bezeichnete lizenzierte Fassung, Region, Modus, Controller, Display/Emulator und etwaige Hilfen protokollieren.
- Pro Titel alle frei wählbaren Anfangsmissionen mindestens einmal ohne verborgene Zusatzinformation beginnen; für Basispfad getrennt Spielversuche dokumentieren. Bei Sonderfällen nicht vorschnell aus einem Fehlschlag auf Unmöglichkeit schließen.
- Qualitative Kategorien: Erkennen, Entscheidung, Eingabe, Feedback, Konsequenz, Wiederanlauf. Fehlerursache kodieren (Bedienung / Warnung / Regeln / Schwierigkeit / Technik / Ressource / Unbekannt).
- Für Latenz/Sprungverhalten nur tatsächlich aufgezeichnete Eingangssignale und Bildreaktionen messen, mehrere Wiederholungen und Spannweite angeben. Keine Originalphysikwerte als Implementierungsvorgabe verwenden.
- Sondersituationen: CL01 fehlendes Pflichtwerkzeug und Wiedereinstieg; CL02 niedrige Spezialressource bei Pflichtaufgabe sowie Treffer-/Ressourcenökonomie; CL03 Mobilitätszustände, neue Räume, Zusatzphase und Fortschrittsstand nach Wiedereinstieg.
 
## B. Autonomer Prototyp
| ID | Regel | Erfolgskriterium |
|---|---|---|
| QA-E01 | E01/E02 | Start- und Pflichtzustände modelliert; kein offen angebotenes, unerreichbares Hauptziel. |
| QA-E03 | E03/E12 | Jeder erreichbare Nicht-Siegzustand kann noch zum Sieg oder zu einem expliziten sicheren Reset führen. |
| QA-E04 | E04/E06 | Gefahr mindestens ab projektspezifischer Reaktionsgrenze erkennbar. Schlimmste zulässige Kombination tatsächlich testbar. |
| QA-E05 | E05/E13 | Alle gültigen Transitionen reproduzierbar; blockierte Rückkehr vergrößert Collider nicht unzulässig; keine unendliche Pflichtbewegung. |
| QA-E07 | E07–E09 | Lernziel vor Kombination eingeführt und Test von Druck-/Entlastungskurve dokumentiert. |
| QA-E10 | E10/E11 | Werkzeugrollen lassen unterschiedliche Entscheidungen zu; Dominanzverdacht mit realen Daten geklärt. |
| QA-E14 | E14/E15 | Jede Pflichtkombination hat vorherige Einführung; jede Wiederkehr neuen Entscheidungsgehalt. |
| QA-E16 | E16 | Save/Load stellt exakt vorgesehenen Fortschritt, gültige Ressourcen und Resetbedingungen her. |

## C. Dokumentierte synthetische Prüfung
`python scripts/check_progression.py --self-test` prüft einen generischen endlichen Zustandsgraphen auf Erreichbarkeit. Die Beispiele sind künstlich und enthalten keine Originalspielkarten oder Bossregeln. Das Tool beweist nur die Eigenschaft des eingegebenen Modells, nicht die tatsächliche Spielbarkeit. Modelliere Ressourcen, Inventar, Checkpoints, Zielzustände und erlaubte Rückkehr als Zustände/Kanten; Vollständigkeit des Modells separat prüfen.
