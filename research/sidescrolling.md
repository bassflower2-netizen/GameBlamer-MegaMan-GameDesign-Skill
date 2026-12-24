# Side-Scrolling Action-Platformer: Mechanismen und Genrevergleich

## Begriffsklärung
2D oder 2.5D beschreiben die spielbare Bewegungsfläche, nicht die Kameralogik. Ein Action-Plattformer verbindet Spielerkontrolle über Horizontalbewegung, Sprung/Absturz, Kampf und Kollisionsentscheidung. In der klassischen NES-Reihe gab es laut Entwicklerbeobachtung R36 längere gleitend scrollende Verbindungen und Übergänge zwischen begrenzten Räumen. Diese frühe Technik ist somit kein reines Bild-für-Bild-Spiel. Die Aussage ist eine allgemeine Beobachtung, keine vermessene Liste aller Kamerasegmente aus allen Titeln. P13 bezeichnet CL07–10 selbst als Action in Seitenansicht; CL08 enthält abschnittsweise Sonderformen. C2 beschreibt CL11 als 2D-Action mit 3D-Figuren. Für unser Projekt legen wir bewusst durchgehend gleitende Spielerfolge über reguläre Stage-Abschnitte fest.

| Kameratyp | Kontrolle | Nutzen | Hauptrisiko |
|---|---|---|---|
| Raum-/Bildwechsel | Kamera fixiert Raum, wechselt an definiertem Übergang | konzentriertes Rätsel/Arena | Kontrollunterbrechung, wenig Vorschau |
| Freies Follow-Scrolling | Spieler führt Kamera in beide Richtungen | flüssiger Kampf und Traversal | Nachlauf, unerwartete Gegneraktivierung |
| Richtungsbetontes Scrolling | Spieler führt, Blickraum priorisiert Bewegungsrichtung | längere Voraussicht | hektisches Umzentrieren |
| Auto-Scroll / Forced-Scroll | Kameratempo bestimmt Fortgang | klarer Zeit-/Fluchttest | Zwangstempo, instabile Reaktion |
| Arena Lock | begrenzter sichtbarer Raum, Spieler bewegt sich darin | lesbarer Bosskampf | unfaire Sperre, Fehler beim Übergang |
| Klassischer Shmup | häufig automatischer Progress, Schüsse und Ausweichen im Vordergrund | dichte Projektilmuster, Raumkontrolle | wenig Plattformbezug |

Side-Scrolling-Shooter ist ein Oberbegriff. Wir entwickeln primär einen spielergesteuerten Action-Plattformer / Run-and-Gun, nicht einen durchgehend automatisch scrollenden Shmup. Forced-Scroll nur optional und begründet.

## Genre-Referenzen über Classic hinaus (Orientierung, keine neue Hauptreihenanalyse)
- Contra (P21): Konami beschreibt Run-and-Gun, seitliche Shooter-Action und Koop. Transfer: Gegner- und Zielrichtungen sind zusammen mit Bewegung zu prüfen; Schussrichtungen als bewusste Entscheidung, nicht automatisch komplexe Kombinationen. Koop ist ein anderer Testaufwand, nicht Projektvorgabe.
- Metal Slug (P22): Waffen und Fahrzeuge erzeugen situative Vorteile. Transfer: temporärer Wechsel des Werkzeugkastens hat klaren Einstieg, Ausstieg, Kollision, Lebenszyklus und Verzicht auf andere Funktionen. H: Abwechslung kann beleben; Gegenprobe, wenn der Spieler seine normalen Fähigkeiten lieber behält.
- Gunstar Heroes (P23): dokumentierte Kombination von zwei Waffen. Transfer: kombinatorische Systeme benötigen ein Interaktionsbudget und systematische Paarprüfungen. Nicht die konkreten Kombinationen reproduzieren. Erst zwei unabhängige eigene Fähigkeiten, dann optional erlaubte Synergiepaare.
- Classic CL04/09: aufgeladener vs. reduzierter Grundangriff. CL06: Bewegungsspezialisierung. CL08: Sonder-Scrollpassage. CL11: temporäre Vorteile und 3D-Figuren in 2D-Bewegung. Kern bleibt: lesbare Plattform- und Schussentscheidung.

## Kamera als Gameplay-System
Keren (D06/D07) beschreibt die Anpassung von Kameratechniken an die Spielmechanik, Kamera-Fenster und die Vermeidung unnötiger Bewegungen. Die folgenden Architekturregeln sind unsere eigene Ableitung. Die Kamera folgt einem stabilen Zielpunkt statt der Animation des Kopfes oder des Waffenarms. Eine Deadzone erlaubt geringe Bewegungen ohne Nachführung. Richtungs-Look-ahead verschiebt den Zielpunkt nach einer stabilen Richtungseingabe, nicht bei jedem Wendeframe. Vertikal eher an Stand-/Landebene orientieren und nur bei tatsächlichem Sichtbedarf in der Luft nachführen. Glätten zeitbasiert; nie pauschaler Prozentwert pro Frame. Ein harter Sicherheitsbereich gewinnt gegenüber Komfortglättung, um den Spieler sichtbar zu halten. Zimmergrenzen bzw. globale Bounds dürfen keine falschen Plattformen oder unbemerkten Todeszonen zeigen. Bei Spielertod, Teleport und Checkpoint explizit neu initialisieren, nicht aus alter Position langsam nachfahren.

## Sichtweite und Gegnerlebenszyklus
Planung in Weltkoordinaten, nicht festen Bildschirm-Pixeln. Definiere notwendige Voraussicht aus Spielergeschwindigkeit, Gegner-/Projektilgeschwindigkeit, Reaktionsbudget, Brems-/Ausweichdistanz und Kameranachlauf. Warnung im sichtbaren Bereich erzeugen. Kamera-Sichtbarkeit darf nicht allein die Kampfzeit steuern: Sonst verschwindet ein Gegner oder Geschoss beim Wenden und erscheint frisch. Trenne geladen, dormant, aktiv, abgewickelt/deaktiviert, persistent besiegt. Eine Vorladezone verhindert Pop-in, eine größere Deaktivierungszone verhindert Flattern an Grenzen. Offscreen-Projektile nicht wahllos löschen, aber keine unvermeidbaren Treffer vom unsichtbaren Raum erlauben. Warnung bzw. sichere Geometrie muss die Gefahr erklärbar machen. Gegnerzustände bei Rückweg respektieren; Wiedererscheinen nur gemäß bewusst definierter Regel. Checkpoint-Reset setzt wohldefinierte lokale Zustände, nicht sämtliche bereits verdienten Belohnungen, zurück.

## Kampf- und Levelrhythmus
Schussrichtung, Feuerfrequenz, Projektilgeschwindigkeit, Trefferfläche, Recovery, Telegraph, Kontakt- und Projektilschaden als getrennte Parameter. Kleine Wiederanlaufzeiten und kontrollierte Eingabepuffer helfen dem Spieler; Coyote Time/Buffer sind eigene tunbare moderne Optionen, keine behaupteten Originalfunktionen. Jede Plattform fordert eine räumliche oder zeitliche Wahl: sicherer Lernbereich → eine Gefahr → Variation → Kombination → Entlastung → Bossprüfung. Der Combat Director darf keine zufällige unerreichbare Überlagerung erzeugen. Statt Gegnerdichte um jeden Preis: Rollen wie Vorwärtsdruck, Gebietskontrolle, Luftziel, Abschirmung oder langsamer Telegraph. Angriffswinkel, Hindernisabstände und Reaktionsforderung müssen in Kamera-Sichtfeld passen, ohne Originalanordnungen zu reproduzieren.

## Messplan
Erhebe Kamera-Offset, Sichtzeit vor Gefahrenkontakt, Input-to-action, Landing Error, Anzahl unerwarteter Offscreen-Treffer, Wechsel der aktiven Gegner, gefühlte Kameraruhe (freiwilliges Feedback), Zeit bis Restart und Ergebnis bei mehreren Seitenverhältnissen. Gegenprobe: gleiche Graybox mit Raumwechsel- versus Scrollkamera; fließende Variante nur freigeben, wenn mindestens dieselbe Lesbarkeit und stabile Eingabe erreicht werden. Kein numerischer Schwellenwert aus einem Originalspiel behaupten. Siehe rules/sidescrolling.md und tests/sidescrolling-protocol.md für unsere Verträge und Prüfgates.

## Vertiefung v0.4.0
Die konkrete Planung von Encounter-Zellen, Waffen, Warn-/Aktivintervallen, Sprunghülle, Lernfolge und Bossen steht in sidescroller-encounters.md. UE5.9-spezifische Umsetzung siehe engine/ue59-gameplay.md und engine/ue59-production.md.
