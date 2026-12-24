# Bewegungsdesign
M01: Definiere die mechanische Identität in einem Satz. Entwirf zunächst nur Laufen, Sprung und eine originelle Zusatzaktion. Jede Erweiterung muss ein wiederkehrendes Problem besser lösen.
M02: Parametrisiere Beschleunigung, Bremsung, Höchstgeschwindigkeit, Schwerkraft, Luftsteuerung und Sprunghöhe separat. Keine aus einem konkreten Original extrahierten Parameter.
M03: Lege abstrakte Messszenarien an: kurze/lange Lücke, Richtungswechsel, niedrige Decke, Plattformkante, bewegtes Hindernis. Miss Fehlversuche, Reaktionslatenz und Kontrolle; erst danach Werte festlegen.
M04: Coyote-Time und Eingabepuffer als optionale, eigenständige Komfortparameter prüfen; nie unbeabsichtigt doppelte Sprünge oder Ausweichen aus falschem Zustand ermöglichen.
M05: Kamera: begrenzter Bewegungsvorlauf, stabile vertikale Orientierung, sichtbarer Landepunkt; Effekte dürfen die Spielinformation nicht verschleiern.
M06: Controller und Tastatur gleichwertig unterstützen; Deadzones, Rebinding, digitale/analoge Variation testen.
M07: State Machine: Idle/Move/Air plus explizite Sonderzustände; definierte Übergangsprioritäten, Unterbrechungen und Abbruchbedingungen; Zustände in Tests reproduzieren.

M08: Für neue Bewegungszustände E05/E13 aus rules/classic-early.md anwenden. Übergänge bei Kante, blockiertem Raum, gleichzeitigem Angriff und Trefferwirkung separat testen; keine Originalparameter übernehmen.

Für das aktuelle 2.5D-Projekt gilt zusätzlich der Kameravertrag in sidescrolling.md (S01–S18). Bewegungsphysik nicht vom Kameraoffset, Pixel-Look oder Viewport abhängig machen.

SP01/SP08/SP09: Für Pflichtsprünge reale kombinierte Hülle aus Anlauf, Höhe und Landefläche bestimmen. One-way und bewegte Plattformen separat prüfen.
