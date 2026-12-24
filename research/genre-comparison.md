# Genre-Vergleich: actionorientierte Side-Scroller als Designlabor
Status: dokumentengestützt, kein eigenes Gameplay. Referenzen P21–P23/P27, P51/P52, D08/D13/D17–D22/D25. Nicht alle Werke spielen sich gleich; benutze jedes für genau die untersuchte Frage. Keine Übernahme konkreter Assets, Level oder Angriffsfolgen.

| Referenz | Gesicherter bzw. berichteter Schwerpunkt | Was das für unsere Classic-orientierte Entscheidung heißt | Nicht übertragen ohne eigenen Test |
|---|---|---|---|
| Contra / Operation Galuga (P21/P27) | Herangehensweise stärker Run-and-Gun, Waffenwechsel, Koop und andere Abschnitte | Stressversuch für Bewegung plus Schuss; hohe Lesbarkeit bei mehreren Projektilen | dauernder Angriffsdruck, Multiplayer und Sondersequenzen |
| Metal Slug (P22) | wechselnde Waffen, Fahrzeuge | temporärer Gewinn kann Entscheidungen ändern, ohne permanente Upgradeleiter | Fahrzeuge und dauerndes Spektakel |
| Gunstar Heroes (P23) | kombinierbare Waffen laut Handbuch | Kombinationen als gezieltes Experiment: erzeugt jede Verbindung eine verständliche Entscheidung? | die vorhandene Kombinationsmatrix, übergroße Zahl von Kombinationen |
| Shovel Knight / Specter of Torment (D17–D20) | Autoren dokumentieren Mikroplanung, rhythmische Intensität, Timing-/Art-Pässe und Checkpoint-Iteration | Stage nicht nur durch Objekte, sondern durch Interaktion und iterative Korrektur definieren | konkrete Level, Gegner oder Nahkampf-Bewegung übernehmen |
| 20XX (D21/D22) | X-inspirierter Roguelite, generierter Levelmix; Entwickler beschreiben konsequente visuelle Lesbarkeit | auch im unbekannten Raum müssen Gefahren sofort unterscheidbar sein; Variation via Rollen statt Zufallsrauschen | prozedurales Spiel, Permadeath, Koop als Pflicht |
| Azure Striker Gunvolt (P51/P52) | Zielmarkierung und anschließende abhängige Wirkung, optionale Score-/Speedrun-Varianten | Angriff kann in zwei Entscheidungen zerlegt werden; optionale Leistungswertung kann Wiederspielwert bieten | genaue Markierungs-, Score- oder Verstärkungsregeln |
| Celeste (D08/D13) | Entwickler beschreiben fehlertolerante präzise Plattformbewegung; kein Run-and-Gun | komfortable Eingabe und kontrolliertes Scheitern als separate Untersuchung | Bewegungsidentity, Dash-Regeln und Raumstruktur |
| Inti Creates (D25) | berichtete Produktionsentscheidung: demonstrierbarer Ausschnitt kann Bau-Reihenfolge beeinflussen | erst repräsentativer Level mit finalem technischen Kern, dann Produktion skalieren | Behauptung, eine Produktionsreihenfolge garantiere Qualität |

## Genregrenzen und eigenes Ziel
- Classic-orientiert: Spieler steuert Bewegungsrichtung und Schuss, Habitat ist Lernraum, nicht primär Bullet-Hell, permanente Bossbelohnungen prägen die Wahl. Das Ziel bleibt eine handgebaute Kampagne.
- Run-and-Gun kann hohe Gegner- und Projektildichte haben. Nicht automatisch geeignet, weil anders starke Feueroptionen, Leben, Checkpoint-Einsatz und kooperative Rollen.
- Precision Platformer optimieren Bewegung und Wiederanlauf, brauchen aber keine gleichzeitig angreifenden Gegner. Zusätzliche Bedrohungen verändern den Bedarf an Sicht, Landeflächen und Reaktionszeit.
- Roguelites belohnen Variabilität und Anpassung. Procedural Generation ist ein getrenntes Produktproblem: Komposition, Constraints und Seed-Regression. Nicht im ersten Sprint.
- Metroidvania-artige Werkzeugtore können attraktiv sein, sind aber andere Kampagnenlogik. Pflichtfortschritt muss entweder Rückweg und Werkzeug garantieren oder bewusst linear sein.

## Produktionsmethode: vom Encounter zur Stage
Eigener Workflow, inspiriert durch dokumentierte Iteration, nicht kopierter Plan.
1. Eine Karte mit Funktionen statt Bildern: Eingang/Sicherheit, Demonstration, Variation, Verdichtung, Entlastung, Checkpoint, Boss, Exit. Zwei unterschiedliche Original-Topologien skizzieren; keine Ansicht eines Referenzspiels nachzeichnen.
2. Pro Zelle eine primäre Frage, ein bekannter Gegnertyp und maximal eine neue Regel. Häufigkeit und Abstand bestimmen nicht allein Schwierigkeit; Fluchtwege und Zeitüberlappung sind entscheidend.
3. Separater Bewegungs-/Kollisionspass: Landewege, Kanten, Kopffreiheit, Rücksprung, Solver-Toleranz.
4. Separater Encounter-Pass: Spawn/Activation, Telegraph, sichtbares Fenster, Erholung, Wiederanlauf, Ressourcenstrategie. Tests ungeduldig, vorsichtig, umkehrend, nach Tod.
5. Rhythmuspass: die bisher härteste Zelle ist nicht zwingend der beste Abschluss. Prüfe eine entspannte Beherrschungssituation nach neu gelernten Regeln. Zwischen Zellen kein beliebiger Leerlauf.
6. Art-Pass: Designabsicht lesen können, Hintergrund als Weg-/Gefahrensignal, keine Dekoration mit Player Collision. Animations- und Grafikvarianten prüfen.
7. Abschluss: reproduzierbare Standalone-Runde, Null-Spezialressource, erneuter Start. Echte menschliche Rückmeldung, vor weiteren Levels wenigstens ein systematischer Überarbeitungsschritt.

## Experimente GDX (eigene Hypothesen)
- GDX-A: gleiche eigene Rolle, drei Einbauorte (offener Boden, kontrollierte Höhe, Engstelle); vergleiche Fehlerart und Reaktionsfenster, nicht nur Abschusszeit.
- GDX-B: gelernte Rolle plus zweite Rolle mit verschiedenen zeitlichen Überlappungen; prüfe durch tatsächliches Steuern, dass mindestens eine sichere Reaktion erlaubt ist.
- GDX-C: manuell gebauter Abschnitt vs. sichere Reihenfolge von Zellen; optionaler späterer Seed-Test, kein Procgen im ersten Projektgate.
- GDX-D: visuell drei Detailstufen bei identischem Raum/Hitbox. Probanden identifizieren Gegner, Plattformkante und Projektilrichtung; A/B-Test statt behauptete Schönheit.
- GDX-E: Checkpoint vor/nach Lernschritt; Zeit bis erneuter Entscheidungsstelle und Wiederholungsversuche messen. Wiederholung muss Lernwert haben.
- GDX-F: zwei Angriffseingaben (direkt vs. vorbereitend) mit vier Zielrollen. Vergleiche Nutzen, Fehlertoleranz und Aufwand; keine Option in allen Situationen überlegen.
- GDX-G: Standardprofil und unabhängige Assists (Telegraph länger, Eingabepuffer, geringerer Rückstoß) vergleichen. Keine grundlegende Pflichtregel ändern, ohne beide Varianten zu prüfen.

Für Dennis' Projekt: Originale lila/pinke Hauptfigur, acht persönliche/eigene Bosse und finale Prüfung langfristig. Ein individualisierter vertikaler Ausschnitt, CMC, Kamera, Schuss, Checkpoint, Reward vor Zusatzmodi. Das Forschungspaket beinhaltet keine existierenden Implementierungen oder Assets.
