# Prüfbrücke als gemeinsamer Versuch

## Interaktive Ansicht
Öffne examples/Pruefbruecke.html lokal. Beim Absprung bei 600 ms zeigt die Seite den ersten Kontakt. Vergleiche den Absprung bei 800 ms und den späten Versuch bei 1200 ms. Der Zeitregler erlaubt Zwischenpositionen. Die Werte nach dem ersten Kontakt zeigen die ungestörte hypothetische Bahn. Der Sicherheitsrand gehört zur Scannerprüfung. Die Deckreserve wird im Python-Modell separat berücksichtigt. Die Ausgabe verwendet die Größen und Abstände der Beispieldatei, keine Kamera- oder Bildmessung.

## Fragestellung

Ist eine sichtbare, ausführbare Entscheidung möglich, wenn Deck und Gegner gleichzeitig arbeiten? Die Synthese verbindet die Platzierung aus D01, die angekündigte Reaktion aus D09 und die Kamerafrage aus D07. P32 und P123 sind die technischen Anker für die zeitliche Zuordnung von Bewegung und Projektion. Die Zahlen sind eigene Testdaten. Die Analyse läuft vollständig lokal ohne Unreal.

    python scripts/check_crossing.py --crossing examples/neutral-crossing.json

Eine Testfigur wartet vor einem horizontalen Förderdeck. Ein stationärer Scanner sperrt kurz einen Teil des Luftraums. Der Spieler kann vorher oder nachher über diese Stelle springen. Die Anzeige an der Schiene kündigt den Scan an. Die erste Version benötigt weder einen Gegner mit Zufallsverhalten noch eine Spezialwaffe. Die Umgebung kann das Signal zuerst allein demonstrieren. Später übernimmt ein eigener Gegner die Rolle des Scanners.

## Vier Größen mit gemeinsamer Zeitbasis

1. **Warnung.** check_cue ermittelt die letzte lückenlos beobachtete Sichtphase bis zur Aktivierung. Im Beispiel ist die Anzeige zunächst angeschnitten und unter dem HUD. Sie ist ab 160 ms sichtbar und die Gefahr beginnt bei 720 ms. Die Warnzeit beträgt 560 ms. Der Spielversuch muss denselben Hinweis vor der Entscheidung sehen lassen.
2. **Eingabe.** Nach 250 ms gewählter Reaktionsreserve ist die erste zulässige Eingabe bei 410 ms möglich. Für 40 ms von der Eingabe bis zum Abheben ergibt sich der früheste reaktive Absprung bei 450 ms. Ein früher vorbereiteter Sprung kann für erfahrene Spieler interessant sein. Er zählt hier nicht als spontane Antwort beim Erstkontakt.
3. **Auflage.** check_ferry liefert 1360 bis 2180 ms im Zyklus des Decks. Bei Startphase 1000 ms entspricht dies im ersten untersuchten Durchlauf 360 bis 1180 ms Versuchsuhr. Die Deckprüfung berücksichtigt das gesamte deklarierte Streuband. Alle Zeitwerte in launches_ms sind physische Absprungzeiten auf der Versuchsuhr.
4. **Gegner.** check_encounter_routes.first_hit prüft die Wartezeit und die anschließend zeitversetzte X/Z-Sprungbahn gegen die aktive Box. Der Scan dauert von 720 bis 780 ms. Mittlere Sprünge erreichen den Scanner im falschen Moment. Der letzte geprüfte Absprung bei 1200 ms verfehlt das konservative Deckfenster.

Von 13 vorgegebenen Versuchen bleiben bei den Beispielwerten 480, 720, 760, 800 und 840 ms übrig. Das sind einzelne Kandidaten. Aus der Lücke zwischen 480 und 720 ms darf kein durchgehendes Zeitfenster abgeleitet werden. Auch ungetestete Zeiten zwischen 840 und 1180 ms sind keine nachgewiesenen Fehlschläge. Die Anzahl ist keine Erfolgswahrscheinlichkeit.

## Welche Annahmen Glimmer beibehalten muss

Die Wurzel und der eingebettete Sichtdatensatz tragen source synthetic. Ein direkter Import fremder Versuche würde nicht belegen, dass die Bildschirmaufnahme zur veränderten Bewegung passt. Ein Grund für die Beschränkung ist die Kamera. Wenn ein Sprung den Bildausschnitt verschiebt, kann auch die Sichtbarkeit der Warnung wechseln. Nutze in der ersten Testzone eine lokal stabile Kamera und eine fest getaktete Gefahr. Bei Verfolgung, dynamischer Sicht oder zielabhängigem Feuer jede Variante getrennt in UE aufzeichnen.

jump_from_launch enthält [Zeit seit Abheben, X, Z] für die Spielermitte in cm. Die absolvierte Bewegung bis zum Absprung ist hier ein Stillstand. Der Ausgangspunkt bleibt fest. Bei Anlauf oder Rückstoß ist ein separater Versuch mit anderer Bewegung nötig. Das Modell nimmt für die Gegnerprüfung die nominelle Polygonbahn an. Für frühe und späte Flugzeiten die jeweils gemessenen Bahnen zusätzlich prüfen. Der Kontaktzeitpunkt mit dem Deck muss im angegebenen Flugzeitband liegen. Die letzte Spielerposition muss in X zum erwarteten Fußbereich und in Z zur Deckoberkante plus halber Höhe passen. Ein früherer Kontakt mit der Deckseite oder der Unterseite wird nicht simuliert.

Ein token gehört zur gleichnamigen Gefahr. Die erste aktive Probe und der erste Gefahrenpunkt müssen dieselbe Zeit haben. Die aktive Wirkung muss spätestens zur frühesten betrachteten Landung beendet sein, da keine Weiterfahrt modelliert wird. Für Schaden nach der Landung die tatsächlich mitfahrende Figur separat mit encounter-routes untersuchen. Exit 0 meldet Kandidaten, 1 keine Kandidaten, 2 einen ungültigen Vertrag.

## Bau und Fehlersuche im eigenen UE-Projekt

Arbeite in einer Kopie der zu prüfenden Zone. Ermittle zuerst aus dem existierenden Projekt Kapsel, Sprungprofil, Kollisionsregeln, Bodenbasis und die tatsächliche Referenzzeit. Die neutrale JSON ist keine Aufforderung zum Überschreiben des Movement-Tunings.

- **Durchgang A**. Fester Anleger und ruhendes Deck, Gefahr aus. Landungen an beiden Endpositionen und freier Laufweg unter dem Sprung prüfen. Falls dies scheitert, zuerst Höhe, Absprunggeschwindigkeit und Auflage untersuchen.
- **Durchgang B**. Nur das Deck bewegt sich. Phasenanfang eindeutig markieren. Kontakt in Weltkoordinaten, Deckmitte, Bodenbasis, Abstand zur Kante und seitliche Drift nach der Landung messen. Nicht allein den Zeitpunkt eines Animations-Notify verwenden.
- **Durchgang C**. Sichtbare Warnung ohne Schaden. Projektion, HUD und tatsächliche erste Eingabemöglichkeit bei gleichem Startzustand mitloggen. Ein zu früh gestarteter interner Timer darf den sichtbaren Vorlauf nicht kürzen.
- **Durchgang D**. Aktive Wirkung einschalten. Zuerst eine vermutete frühe Lösung, einen gesperrten mittleren Versuch und eine späte Lösung testen. Wiederhole die Fälle mit mindestens einem gegensätzlichen Einstieg wie Checkpoint statt normalem Anlauf. Halte tatsächliche Eingabe und Abheben getrennt fest.
- **Durchgang E**. Nur einen Parameter variieren. Wenn alle mittleren Sprünge im Scanner enden, dessen Startphase ändern. Wenn Spieler den Hinweis zu spät sehen, die Sichtbarkeit korrigieren. Wenn erst die Landung misslingt, Deckphase und Kontaktpunkt prüfen. Die übrigen Messungen bleiben zur Kontrolle erhalten.

Für jeden Durchgang notieren, welcher früheste Messpunkt vom Modell abweicht. Protokolliere Projektcommit, Maprevision, Profil, Versuch, Phase, erste Sicht, Eingabe, Abheben, ersten Kontakt, Landung, Bodenbasis und Bildbeleg. Bei Zeitlupe oder Pause erst beide Zeitachsen sauber zuordnen. Entscheide über die tatsächliche Spielbarkeit nach der Steuerungsprobe im Zielbuild.

| ID | Variante | Prüffrage |
|---|---|---|
| CX01 | Ohne Scanner | Ist der Grundsprung geometrisch möglich? |
| CX02 | Anfahrt und Umkehr des Decks | Stimmen Versuchsuhr und Plattformphase? |
| CX03 | Abgeschnittene erste Warnung | Startet die Reaktionsreserve beim erkennbaren Signal? |
| CX04 | Vorbereiteter Sprung | Wird die Eingabe vor dem Abheben gesondert behandelt? |
| CX05 | Warten am Anleger | Bleibt die Figur auch vor dem Absprung sicher? |
| CX06 | Mittlerer Absprung | Entsteht der erwartete Kontakt entlang des Flugwegs? |
| CX07 | Später Absprung | Trägt die Kapsel mit Reserve bis zur Kontrolle? |
| CX08 | Wiederanlauf | Bleiben Einstieg, erstes Signal und Steuerbarkeit nachvollziehbar? |
