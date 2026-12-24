# Leveldesign, Progression und Schwierigkeit
L01: Eine neue Gefahr zuerst in einem risikoarmen Raum zeigen, dann kontrolliert variieren, schließlich mit bekannten Elementen kombinieren. Erstelle originelle Raumgeometrie.
L02: Kein zwingender Sprung ohne vorher erkennbare Zielfläche. Prüfe Spawnbereich, Sichtweite, Fallrisiko und sichere Wiederkehr.
L03: Wenn mehrere Missionen wählbar sind, braucht jede einen sinnvollen Startpfad. Optionale Abkürzungen und Belohnungen dürfen nicht zu unerkannten Pflicht-Upgrades werden.
L04: Baue Checkpoints so, dass Wiederholungen den relevanten Lernschritt erneut prüfen statt lange Routine erzwingen. Miss Zeit bis zur nächsten sinnvollen Entscheidung.
L05: Unterscheide Schwierigkeit nach Reaktion, Planung, Präzision und Ressourcenmanagement; erhöhe nicht alle Dimensionen gleichzeitig.
L06: Speichere Fortschritt versioniert, atomar und wiederherstellbar; erneutes Laden darf weder Belohnungen duplizieren noch regulären Fortschritt blockieren.
L07: Zugänglichkeit: Rebinding, Farb-/Formcodes, Untertitel, optionale Effektreduktion, transparente Hilfen; Kernkampf auf mindestens zwei Schwierigkeitsprofilen testen.

L08: Verpflichtende Ressourcenwege als abstraktes Zustandsmodell beschreiben und alle erreichbaren Nicht-Zielzustände auf Rückkehr/Sieg prüfen; E01–E03 aus rules/classic-early.md und scripts/check_progression.py nutzen.
L09: Wiederholung mit neuer Entscheidung rechtfertigen, nach hoher Belastung einen Kompetenzmoment anbieten (E09/E15); Prüfergebnis nicht aus angenommener Spielqualität ableiten.

Für kontinuierliches Scrolling prüfen: Landeflächen/Abzweige sichtbar vor Commit, bidirektionale Rückkehr soweit erlaubt, Gegneraktivierung unabhängig vom Rendern und persistente Belohnungen. Siehe sidescrolling.md.

SP01–SP07/SP17–SP18 und research/sidescroller-encounters.md: Stage-Zellen als Lern-/Spawn-Einheiten, nicht als Bildwechsel. JSON-Screening ergänzt echte sichere Pfade, ersetzt sie nicht.
