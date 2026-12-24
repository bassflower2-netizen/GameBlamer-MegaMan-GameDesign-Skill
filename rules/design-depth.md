# Verbindliche Tiefenregeln für classic-orientierte 2.5D-Action (DD01–DD20)
Ergänzt E/F/S/SP und ersetzt keine Sicherheits-, Rechte- oder QA-Regeln. Motive sind eigene Designs; keine Rekonstruktion fremder Spiele.

| ID | Prüffähige Regel | Negativbeispiel / Nachweis |
|---|---|---|
| DD01 | Kernschleife kurz definieren: Aktion → lesbare Konsequenz → Lernen → neue Wahl. Pro Ebene messbare Beobachtung. | Vollständigen Loop bei Start aus leerem Save zeigen. |
| DD02 | Neue Mechanik hat ein konkretes Problem, mindestens zwei echte freiwillige Einsatzgelegenheiten und Gegenbeispiel. | Nur zusätzliche Taste/Animation, Pflichtupgrade oder überall überlegen. |
| DD03 | Vor Stage-Produktion sichere Bewegungs- und Sichtgrenzen messen; Laufdistanz mit Dauer statt willkürlicher Länge planen. | Unbekannte Sprunghülle, sieben geklonte Platzhalterlevel. |
| DD04 | Jede Lernzelle hat genau eine primäre Frage und dokumentierte beabsichtigte Antwort; alternative Antwort erlaubt. | Nur erhöhte HP oder mehr Gegner. |
| DD05 | Isolation → Variation → Kombination → Entlastung; Intensität über Terrain, Timing und Reichweite statt ausschließlich Menge. | Keine sichere Demonstration, monotone Steigerung bis Exit. |
| DD06 | Gegnerkombinationen anhand erreichbarer Spieleraktionen prüfen; Bedrohungsanzahl allein ist kein Sicherheitsbeweis. | Zwei gleichzeitig unvereinbare Konter. |
| DD07 | Spielwelt, Gegnerrolle, Hauptmechanik und Boss bilden eine verständliche eigene Funktionsfamilie. | Dieselbe Geometrie, nur andere Farbe und Namen. |
| DD08 | Telegraphiertes Risiko vor irreversibler Entscheidung erkennbar, auch bei maximal zulässiger Lauf-/Kamerageschwindigkeit. | Offscreen-Schaden oder unbekannter Landepunkt. |
| DD09 | Waffen nach Rollen, Zeit, Fläche, Ressourcen, Reichweite und Bedienaufwand bewerten. | DPS als alleinige Rangliste. |
| DD10 | Basiswaffe jederzeit auswählbar, Boss und Pflichtweg bei null Spezialenergie lösbar. | Nullschaden durch Tabellenversatz, verlorener Grundangriff. |
| DD11 | Boss-Effekt, visuelle Form, Warnung und verletzbare Phase ausdrücklich gekoppelt. | Ein roter Block mit verstecktem Timer oder Treffer während UI. |
| DD12 | HP relativ zu gemessener Effektivdosis und angestrebten Zyklen einstellen. | Trefferzeiten extrem kurz oder hundert Wiederholungen ohne neue Entscheidung. |
| DD13 | Phasewechsel nach expliziter Priorität; bereits gestartete Attacke, Kill und Reset sicher abwickeln. | Doppelangriff im selben Tick, tote Gegner schießen. |
| DD14 | Jeder Reward einmalig, gültige ID, sofortige Verfügbarkeit oder zuverlässige sichere Abholung, persistente Freischaltung. | Waffe fällt in Abgrund, doppelt ausgezahlt, Save-Fehler als Erfolg. |
| DD15 | Checkpoint testet relevanten Lernschritt, nicht lange Anlaufpflicht; Akzeptanz am sichtbaren sicheren Ort. | Spawn über Abgrund, Checkpoint durch hohe Plattform ausgelöst. |
| DD16 | Schwierigkeit entlang unabhängiger Dimensionen (Timing, Präzision, Druck, Ressourcen, Wiederholung, Hilfe) gestalten. | Nur HP verdreifachen oder Steuereingaben unklar ändern. |
| DD17 | Art-Durchgänge prüfen Silhouette, Kontrast, Plattformkante, Animation und UI bei echtem Bild; Physik invariant. | Templatebild, unlesbares Projektil hinter Effekt, kubische Proxies als final behauptet. |
| DD18 | Kein weiterer Content im großen Maßstab, solange erster eigener Loop und eine hochwertige visuelle Szene nicht nachgewiesen sind. | Parallel neun identische Bühnen, keine spielbare Demo. |
| DD19 | Vor Erweiterung Entscheidung dokumentieren: Erkenntnis → Hypothese → Variante → Gegenprobe → tatsächlich beobachtetes Ergebnis. | Entwicklerabsicht als universelle Qualitätsformel behandeln. |
| DD20 | Belege und Zustände strikt trennen (synthetische Tests, Engine-Tests, gerenderter Lauf und menschliche Tests). | Exitcode 0 oder PNG allein als Aussage über Spielspaß. |
