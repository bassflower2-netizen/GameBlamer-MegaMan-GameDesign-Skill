# Gegner am Kamerarand und sichtbare Vorwarnzeit

Ziel ist eine korrekte erste Entscheidung im kontinuierlich scrollenden Level. Die horizontale Kamera aus check_camera_contract.py liefert einen geplanten Sichtbereich. Dieses Modul untersucht ergänzend die tatsächliche projizierte Warnfläche pro aufgezeichnetem Bild. Technische Bezüge P20, P32 und P123. D07 zur Kameraführung und D09 zur Angriffsankündigung liefern die Designfragen. Alle Schwellen sind frei gewählte Testwerte.

## Drei getrennte Ereignisse

Ein Gegner kann bereits geladen sein, während der Spieler ihn noch nicht sieht. So kann er rechtzeitig animieren und seine Standposition erreichen. Eine räumliche Aktivierungszone darf den Gegner wecken. Ob er einen Angriff ankündigen darf, hängt zusätzlich von seiner sichtbaren Absicht, dem Raum und einer freien Reaktion ab. Erst der Übergang in die aktive Phase erlaubt Schaden.

Für die erste Teststrecke empfiehlt sich folgende Reihenfolge.

1. Aktiviere im Vorlauf ohne Schaden. Verlange auch für Kontaktgegner einen sicheren Eintritt oder einen klaren sichtbar freien Ausweichweg. Keine feindliche Kollision direkt auf einer Wiedereinstiegsposition.
2. Zeichne einen unverwechselbaren Hinweis an der Stelle der tatsächlichen Gefahr. Beim Bodenangriff ist das der bedrohte Bodenstreifen, beim Fernschuss etwa die sichtbare Mündung samt Richtungszeichen. Ein sichtbarer Fuß des Gegners zählt nicht als sichtbare Mündung. Wo das ganze Flächenrechteck zu groß ist, entwirf ein bewusst kompaktes Zeichen und prüfe zusätzlich, ob der betroffene Bereich verständlich bleibt.
3. Reserviere den Angriff nur, wenn der Spieler handeln kann oder eine freie Landung nachgewiesen ist. Eine Ankündigung auf einer praktisch unsichtbaren Ebene, hinter einer Vordergrundsäule oder unter der Bossleiste startet das Zeitfenster nicht.
4. Bei Verlust der Warnung vor Angriffsbeginn im ersten Prototyp den Angriff abbrechen, Raum freigeben und mit neuem Ticket vollständig ankündigen. Bei einer Kamera, die am Rand oszilliert, zuerst Kameraführung und Standpunkt verbessern. Behalte bei einer bloßen Umkehr des Spielers die Gegnerinstanz und deren HP. Eine separate größere Ausstiegszone verhindert das ständige Neuerzeugen.
5. Sichtverlust nach erfolgter Zusage ist eine eigene Designfrage. Für bereits abgefeuerte, langsam sichtbare Projektile Reichweite und Lebensdauer festlegen. Schüsse aus der Ferne bei der Rückkehr zur Kamera nicht unbemerkt direkt neben der Figur wieder aktivieren. Wenn ein Strahl am Bildschirmrand außerhalb des sichtbaren Bereichs weiterläuft, seinen sicheren Eintritt oder seine ausdrückliche Aufhebung testen.

## Blueprint-Messung

Für eine Testinstanz einen benannten Warnanker mit klar definiertem Rechteck anlegen. Berechne dessen Weltecken aus dem Komponententransform. Bei räumlicher Box alle acht Ecken prüfen. Über den lokalen PlayerController Convert World Location To Screen Location aufrufen (P123). Entscheide einheitlich, ob Player Viewport Relative aktiv ist. Projektionsfehler als ungültige Probe behandeln. Projizierte Minima und Maxima ergeben das konservative Bildschirmrechteck. Punkte hinter der Kamera gesondert ablehnen. Bei einer Blickrichtung entlang Y ändert sich die sichtbare Höhe mit Z. X/Z-Weltwerte sind keine Bildschirmkoordinaten.

Wähle einheitlich Pixel im tatsächlich benutzten Spielerbereich. Schneide Letterbox-Balken und Sicherheitsränder aus. UMG-Positionen aus dem Layout müssen zum selben Ursprung und zur selben Skalierung passen. Overlay bei zwei Auflösungen und einem abweichenden Seitenverhältnis mit Screenshots kontrollieren. Für Animation, HUD-Einblendung und dynamischen Zoom die Rechtecke jeweils neu bestimmen. Bei Wechsel des Koordinatensystems separates Protokoll starten. Bei latenter Anzeige durch Widgets, Animation oder Material die sichtbare Ausgabe gegen den protokollierten Start vergleichen.

Die Projektion erfasst weder Deckung noch Kontrast. Für eine konservative Vorprüfung Sichtabfragen zu markanten Punkten unter dem tatsächlichen Kameramodell verwenden. Bei orthografischer Sicht verlaufen die Sehstrahlen parallel. Eine einzige Linie vom Kameramittelpunkt trifft bei außen liegenden Warnungen möglicherweise die falsche Geometrie. Transparente Effekte, deaktivierte Abfragekollision und UI brauchen zusätzliche Sichtprüfung. Ein Debugrechteck im Vordergrund kann die eigentliche Unlesbarkeit kaschieren. Einen zweiten Clip ohne Debugzeichnung sichern.

In der Testkomponente pro Änderung der Warnung Attempt, Enemy, Serial und Render-/Gameframe erfassen. Bewegung und Kameraupdate nach P32 beobachten. Gemischte Daten aus dem vorigen und aktuellen Frame können ein zusätzliches sichtbares Bild vortäuschen. Die Zeitbasis für dieses Analyseformat sind monotone Millisekunden der beobachteten aktiven Anzeige. Pausen nicht als Warnzeit gutschreiben. Zeitlupe, Eingabesperre und verlängertes Hitstop getrennt behandeln. Reale Eingabemöglichkeit anschließend am Spiel prüfen.

## Auswertung

    python scripts/check_cue.py --cue examples/neutral-cue.json

Eine Datei umfasst eine Warnung bis einschließlich des ersten aktiven Samples. token identifiziert den Angriff. Für source declared_capture zusätzlich build_id, viewport_id, map_id, attempt_id und profile_id setzen. Ein Capture mit abgebrochenem Angriff gehört in das Combat-Ledger. Die vorliegende Prüfung ist für tatsächlich aktivierte Angriffe gedacht. Keine Daten verschiedener Gegner oder Epochen zusammenlegen.

Die Zeilen in frames enthalten jeweils [Zeit, Warnrechteck oder null, Liste der HUD-Rechtecke, in der Szene unverdeckt, Angriff aktiv]. Jedes Rechteck hat die Form [links, oben, rechts, unten]. safe_rect ist der nutzbare Bereich. Jede echte Flächenüberschneidung mit einer deklarierten HUD-Maske unterbricht das Fenster. Berührung am Rand allein wird zugelassen. min_side_px bezeichnet die kürzere Seite der Warnung. Auch eine Überschreitung von max_gap_ms startet die gemessene Sichtzeit neu. Wähle die Grenze abhängig von der Aufnahmefrequenz vor dem Versuch. Fehlende Samples dürfen keine lange Sichtdauer vortäuschen.

Im Beispiel beginnt der Gegner bei 0 ms abgeschnitten. Bei 40 ms liegt die Anzeige unter dem HUD. Erst ab 80 ms ist das Signal verwendbar. Bei 280 ms beginnt die Wirkung. Das ergibt 200 ms sichtbaren Vorlauf und genau 0 ms Reserve gegenüber der Beispielvorgabe. Verschwindet die Warnung bei 160 ms für einen einzigen gemessenen Frame, bleibt ab 200 ms nur ein Vorlauf von 80 ms. Die Aufnahme verfehlt das Beispielziel um 120 ms. Exit 0 bestätigt die eingestellte Stichprobenregel, 1 bedeutet Unterschreitung, 2 ungültige Eingabe. Zwischen den Beobachtungen kann ein verdeckter Frame fehlen. Eine erfüllte Sichtregel belegt weder Wahrnehmung noch Fairness.

## Gegenproben am selben Gegner

| ID | Veränderung | Beobachtung |
|---|---|---|
| CV01 | Langsam von links, schnell von rechts | Sichtbare Zeit ab erster vollständiger Warnung in beiden Richtungen |
| CV02 | An Aktivierungsgrenze mehrmals umdrehen | Keine HP-Erneuerung oder mehrfachen Reservierungen |
| CV03 | Bossleiste während Warnung einblenden | Überdeckung führt zur erneuten Warnung oder zu neuem UI-Layout |
| CV04 | Vordergrund und maximale Effektdichte | Freie Projektion und Bildlesbarkeit separat beurteilt |
| CV05 | Schmalstes und breitestes unterstütztes Format | HUD, Viewport und Warnfläche im gleichen Koordinatensystem |
| CV06 | Hoher Sprung, vertikale Landenachführung | Nächste Standfläche vor dem letzten möglichen Absprung erkennbar |
| CV07 | Langer Frame oder Pause in der Warnung | Kein ungesehener Übergang in unmittelbar schädliche Wirkung |
| CV08 | Schuss fliegt beim Rücklauf wieder ins Bild | Vorhersehbarer Eintritt oder dokumentierte Aufhebung, keine Doppelwirkung |
