# Bewegliche Plattformen als lesbare Entscheidung

Eigene Erweiterung der Prüfbrücke aus encounter-workshop. Das Förderdeck fährt horizontal zwischen zwei Hallenbereichen. Ein großer weißer Strich an der Schiene kennzeichnet den Aufenthalt am Anleger. Die Kamera zeigt das Ziel vor dem Absprung. Die erste verpasste Landung endet auf einem begehbaren Wartungssteg. Erst danach kommt ein Gegner hinzu. Orientierung an D01 zur Platzierung und D18 zum Lernrhythmus. P32 betrifft die Aktualisierungsreihenfolge. Für P121 und P122 lagen ältere API-Fassungen vor. Prüfe die installierten 5.9-Header und das Verhalten im Projekt.

## Von der festen zur bewegten Fläche

1. Beide Anleger statisch testen. Stelle das Deck an seinen beiden Endpunkten fest. Prüfe Kopffreiheit, Seitenkontakt, Bodenkennung, Kapselradius und max. Stufenhöhe. Der statische Layoutprüfer deckt die Fahrt dazwischen nicht ab.
2. In einem eigenen Test-Actor eine bewegliche Box als kollidierende Wurzel und dekoratives Mesh als Kind einrichten. Eine Timeline mit linearer Phase oder eine gemeinsame Spielzeit treibt die Sollposition relativ zum unveränderten Starttransform an. Speichere Phase und Richtung eindeutig. Ein Inkrement pro Frame erzeugt Framerateabhängigkeit. Bei einer Kurve mit Beschleunigung den tatsächlich gemessenen Verlauf auswerten.
3. Bewege die Plattform kollisionsbewusst. P122 beschreibt bei SetActorLocation mit Sweep die Wurzel als geprüfte Komponente. Dekor mit separater blockierender Kollision im Fahrweg vermeiden. Miss Soll- und Istposition nach jedem Hindernis. Bei Blockade Fahrt anhalten, Zeitbasis neu setzen und den Übergang sichtbar signalisieren. Kein Nachholen auf die inzwischen weit entfernte Sollposition. Entwurf für den Prototyp mit durchgehend freiem Fahrweg beginnen.
4. Bei CharacterMovement zuerst die automatisch festgestellte Bodenbasis mitloggen. Auf der Fahrt den Aufstandspunkt in lokale Plattformkoordinaten transformieren. Ohne Eingabe sollte dessen horizontale Abweichung klein bleiben. Ein zweites manuelles Mitverschieben oder Attach kann Bewegung verdoppeln. Für Abheben und Landung die tatsächlich verwendete Basis, Geschwindigkeit vor und nach dem Abheben sowie deren X/Z-Anteile erfassen. Bei CMC GetImpartedMovementBaseVelocity und Einstellungen zur Geschwindigkeitsübernahme lokal prüfen. Eigene Zusatzimpulse erst nach diesem Vergleich.
5. Reihenfolge von Plattform, Pawn und Kamera im Trace beobachten. Bei nachgewiesenem Ein-Frame-Versatz eine gerichtete Tick-Abhängigkeit ohne Zyklus prüfen. Kein pauschales Runden der physischen Position. Kameranachführung bei ruhendem Mitfahrer separat von Animationswackeln prüfen.
6. Bei vertikalen Varianten Kopffreiheit über die gesamte Strecke und eine definierte Reaktion bei drohender Quetschung einplanen. Anfangs stoppen und kontrolliert zurückfahren, nur wenn der Rückweg frei ist. Ein einseitig begehbares Deck erfordert zusätzlich relative Vertikalbewegung. Prüfe den Abstand Fuß minus Deckoberseite vor und nach dem Schritt, bei Vorzeichenwechsel über die Oberseite die horizontale Überdeckung zur Kreuzungszeit. Aufwärtssprung von unten, fallendes Deck und aktiver Durchlass benötigen getrennte Tests. Keine globale Abschaltung der Spielerkollision.

## Wie viel Zeit hat man wirklich?

    python scripts/check_ferry.py --ferry examples/neutral-ferry.json

Das Python-Werkzeug untersucht den Absprung von einem festen Start auf ein ebenes, horizontal pendelndes Deck. Es prüft nur den horizontalen Stand beim angenommenen Kontakt. Jeder Wert im Beispiel ist erfunden. Verwende für die echte Strecke je einen Datensatz für Anlauf, Stand und gegebenenfalls weitere zulässige Einstiege. foot_x_cm ist der Bereich der horizontalen Kapselmitte bei der Landung in Weltkoordinaten. flight_ms enthält früheste und späteste Kontaktzeit ab Absprung. arrival_error_ms erweitert diesen Zeitbereich nach beiden Seiten. Die Unschärfe darf nicht schon in der Flugzeit enthalten sein. Ein negativer unterer Zeitversatz ist als Phasenunsicherheit der Plattform zu verstehen.

Beispielrechnung mit 80 cm halber Deckbreite, 20 cm Kapselradius und 10 cm Randreserve. Es bleiben 50 cm Abstand von der Deckmitte. Damit alle Landungen von 340 bis 360 cm getragen werden, muss die Mitte zwischen 310 und 390 cm liegen. Die Beispielbahn erreicht beim Rückweg 390 cm bei 1750 ms und überschreitet diesen Wert nach der Pause im nächsten Zyklus bei 2750 ms. Der unsichere Kontakt erfolgt 400 bis 560 ms nach Absprung. Damit beginnt das durchgehend passende Absprungfenster bei 1350 ms und endet bei 2190 ms. Bei einem Raster von 20 ms akzeptiert das Skript nur vollständige Zellen von 1360 bis 2180 ms. Das ergibt 820 ms. Die gültige Wiederholung folgt jeweils nach 2400 ms.

Die Prüfung berücksichtigt beide Zeitgrenzen und sämtliche dazwischenliegenden Knickpunkte der stückweise linearen Bahn. Eine kurze Bewegung zwischen zwei Rasterpunkten kann deshalb eine ganze Zelle ausschließen. Über den Periodenwechsel zusammenhängende Intervalle enden gegebenenfalls oberhalb von period_ms. Kürzere Zeitfenster als min_window_ms erscheinen nur in der ersten Ergebnisliste. Exit 0 bedeutet mindestens ein ausreichend langes Kandidatenfenster, 1 keines und 2 ungültige Daten. Diskretisierung und unabhängige Extremwerte können echte Lösungen ausblenden. Bei nichtlinearer Bahn die Abweichung der gemessenen Kurve gegen die linearen Segmente durch zusätzliche Stützpunkte und Reserve berücksichtigen.

## Kombination mit einem Gegner

Das erste Experiment verwendet den Vermesser. Einmal nach stabil bestätigter Landung warnen. Im zweiten Versuch darf die Warnung während des Anflugs sichtbar werden, falls vor dem Absprung eine verständliche Alternative existiert. Eine Bodenmarkierung gehört entweder fest zum Deck oder fest zur Welt. Bei lokaler Bindung speichere den Markierungspunkt in Deckkoordinaten und transformiere Anzeige und Schaden an jedem Update mit demselben aktuellen Transform. Bei Weltbindung darf der Warnring nicht optisch mit dem Deck mitfahren. Für encounter-routes die tatsächlich bewegte Gefahrenmitte und den mitfahrenden Spieler in dasselbe Weltsystem umrechnen.

Ein Test mit getrennten Zeitfenstern veranschaulicht die Gefahr. Wenn das Deck von 1360 bis 2180 ms erreichbar ist und ein Gegner im Abschnitt von 1400 bis 2160 ms jeden Anflug verhindert, bleiben zwei kurze Randstücke. Selbst ein großer Gesamtzeitraum erzeugt dadurch keine komfortable Sprunggelegenheit. Zuerst eine echte Ausweichbahn oder einen größeren zusammenhängenden Abschnitt schaffen. Ein sichtbarer Stillstand am Anleger kann gleichzeitig Zeitreserve und verlässliches Erkennungssignal liefern.

Bei Tod auf dem Deck erhält der Spieler einen festen Startplatz am Anleger. Stelle die Plattformphase definiert wieder her oder erlaube ein sicheres Abwarten des gesamten Zyklus. Alte Warnungen und Reservierungen entfernen. Die erste Fahrt darf nach einem Retry keine kürzere unvermeidbare Reaktion erzwingen.

| ID | Versuch | Nachweis |
|---|---|---|
| FM01 | Fahrt ohne Eingabe, zwei volle Zyklen | Lokale Drift und Bodenbasis aufgezeichnet |
| FM02 | Absprung an beiden Umkehrpunkten und bei Maximaltempo | Geschwindigkeitsübernahme und Landeposition pro Richtung |
| FM03 | Früheste und späteste Kandidatenzelle | Wirkliche Kapsel landet und bleibt steuerbar |
| FM04 | Blockade im Fahrweg | Keine nachträgliche Positionssprungbewegung |
| FM05 | Deck unter niedriger Decke | Sichere Reaktion vor Einklemmung |
| FM06 | Markierung und Richtungswechsel | Anzeige und aktive Fläche deckungsgleich |
| FM07 | Tod, Retry und Rückweg | Warten jederzeit sicher möglich |
| FM08 | Packaged Build bei 30, 60 und 120 FPS | Unterschiede in Stand, Warnbeginn und Landung dokumentiert |
