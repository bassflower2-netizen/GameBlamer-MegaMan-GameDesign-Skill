# Verbindlicher Projektvertrag: kontinuierlicher 2.5D-Sidescroller (S01–S18)
Gilt standardmäßig für Dennis' ursprünglichen UE5-Action-Plattform-Prototyp. Parameter müssen gemessen und justiert werden; keine Originalwerte. X horizontal, Z vertikal, Y Tiefe ohne reguläre Gameplay-Bewegung.

| ID | Regel | Testanforderung |
|---|---|---|
| S01 | Spieler kontrolliert regulären Level-Fortschritt und kann zurücklaufen, sofern ausdrücklich keine erzählte/arena-bezogene Sperre gilt. | Hin-/Rücklauf ohne Kamera- oder Eingabeunterbrechung. |
| S02 | 3D-Darstellung unabhängig von 2D-Kollision; planare Position, Geschwindigkeit, Treffer, Knockback und Respawn. | Tiefe innerhalb definierter Toleranz; Projektil-/Trefferprüfungen. |
| S03 | Deadzone in Weltkoordinaten, vertikales Landefokus-Prinzip; keine Animationsjitter. | Stillstand, kleine Schritte, Sprung, Fall, Leiter/vertikaler Abschnitt. |
| S04 | Richtungs-Look-ahead mit zeitlicher Hysterese; kürzere Wende bedeutet nicht sofortiger Seitenwechsel der Kamera. | Rapid-reversal, Stopp, langer Rückweg. |
| S05 | Kamera zeitbasiert glätten; harte Sichtgrenzen haben Vorrang. | Zeitverlauf bei 30/60/120 FPS, großer Delta-Time, kein Ausschwingen. |
| S06 | Sichtbarer Reaktionsraum vor irreversibler Gefahr als Levelvertrag. | Sichtzeit >= projektspezifisches Budget, keine unvermeidbaren Blindtreffer. |
| S07 | Kamera-Volumes und Boss Lock begrenzen Sicht, nicht physische Charakterbewegung. | Ein- und Austritt ohne Pop, Arena und Respawn korrekt; Sackgassen explizit. |
| S08 | Bei Spawn, Teleport, Tod, Checkpoint Ziel, Offset und Glättung bewusst resetten. | Kamera sofort in legalem Bereich, keine alte Fahrt. |
| S09 | Gegner vorladen und mit Aktivierungs-/Deaktivierungs-Hysterese steuern. | Randpendeln ohne ständiges Spawn/Despawn. |
| S10 | Persistenz getrennt von Sichtbarkeit und Streaming. | Besiegte Gegner und Sammelitems gemäß deklarierter Reset-Regel. |
| S11 | Gegner dürfen nicht bloß wegen Render-Sichtbarkeit feuern oder verschwinden. | Keine Attacke vor Warnung; sichere Rückkehr, deterministische Simulation. |
| S12 | Projektil-Lebenszeit, Reichweite, Kollision und Eigentümer explizit; nie einfache Bildschirmkantenlogik. | Schutz vor Blindtreffern, Sweeps bei hoher Geschwindigkeit, kein Mehrfachhit. |
| S13 | Input, Physik und Kamera voneinander entkoppeln; Deadzone des Sticks von Kamera-Deadzone unterscheiden. | Keyboard/Gamepad/Rebind, Pause, Inputbuffer, variable Bildrate. |
| S14 | Sichere Lerneinheit vor Kombination, Landeflächen vorher sichtbar. | Neue Gefahr solo, variiert, kombiniert; erster Versuch dokumentiert. |
| S15 | Autoscroll kein Standard; Sonderpassage nur angekündigt, mit eigener Reaktions-/Resetlogik. | Gegenprobe mit normalem Scrollen; Abbruch und Wiederanlauf. |
| S16 | Pixeloptik nur Rendering; Collision und Bewegung nicht auf Pixelframes runden. | Vergleich klare und pixelisierte Ansicht, kein Shimmer der Gefahrgrenze. |
| S17 | Keine Gameplay-Information allein durch Farbe, Kamerashake oder Tiefenparallaxe. | Kontrast, alternative Anzeige, Shake-Off, 16:9/21:9/4:3 bzw. deklarierte Formate. |
| S18 | Fairnessregeln auch nach Checkpoint, Zoom, Boss Lock und Fähigkeitenwechsel gültig. | Vollständiger End-to-End-Test in neutraler eigener Stage. |

## Eigene Parameter, nicht Serienwerte
Viewport-Breite/-Höhe W,H in Welt-Einheiten, Deadzone X/Z, Blickvorlauf B, Stabilitätszeit T, Glättungszeit tau, sichere Screen-Marge M, Level/Camera Bounds, Reaktionsbudget R, Lade-/Aktivierungs-/Deaktivierungsdistanzen. Konfigurationsprüfung: 0 < M < W/2; sichtbare Spielfläche reicht mindestens bis zur notwendigen Landung/Vorwarnung; Aktivierungsdistanz < Deaktivierungsdistanz; W und H positiv, T/tau nicht negativ. Wenn eine Arena kleiner als Viewport, explizit zentrieren bzw. maskieren; unerfüllbare Kombination melden statt silently clamp.
Sichtbudget: aus relativer Annäherungsgeschwindigkeit und R plus erforderlicher Brems-/Ausweichdistanz und gemessenem Kamera-Nachlauf ableiten. Kein fester Bildschirmanteil wird universell als sicher behauptet. Priorität: Level-Bounds und Sichtbarkeit gemeinsam erfüllen; bei Konflikt korrigiere Geometrie/Zoom/Spawn-Vertrag.
