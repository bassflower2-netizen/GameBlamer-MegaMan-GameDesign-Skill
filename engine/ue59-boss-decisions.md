# Vom Lernraum zum Boss mit verständlichen Entscheidungen

Für die eigene Prüfbrücke aus encounter-workshop. Das Motiv ist ein Inspektionsroboter am Übergang zweier Förderlinien. Er liest Markierungen, sperrt eine Fläche und öffnet beim Druckabbau kurz seine Wartungsklappe. D05 motiviert die Verbindung von Tätigkeit und Umgebung. D26 beschreibt den Boss als Prüfung von Fähigkeiten. D09 liefert die Frage nach der erkennbaren Vorankündigung. Der konkrete Entwurf, seine Zustände und das Prüfverfahren sind eigene Vorschläge. Bestehende Figuren und Projektentscheidungen bleiben erhalten.

## Welche Erfahrung der Level vorbereitet

| Vorher erprobt | Neue Entscheidung in der Arena | Was unverändert bleibt |
|---|---|---|
| Bodenstreifen auf der Prüfbrücke | Eine markierte Spur verlassen und den Rückweg zur Mitte offenhalten | Markierung bindet die Fläche, späteres Nachziehen ausgeschlossen |
| Kurzer Vorstoß des Prüfers | Über eine niedrige Querstrebe springen, danach die eigene Landeposition lesen | Die niedrige Kontur bezeichnet weiter die überspringbare Gefahr |
| Sichtbare Pause am Anleger | Nach Ausweichen entscheiden, ob Zeit für einen Basisschuss bleibt | Mechanische Entlastung kennzeichnet Ruhe und Verwundbarkeit |
| Ankündigung auf dem Förderdeck | In der zweiten Phase zwei gekennzeichnete Bereiche nacheinander lesen | Jeder Bereich besitzt eine klare Freigabe und ausreichend Zeit |

Der erste Arenaentwurf verwendet einen festen Boden. Das Förderdeck bleibt zunächst als Kulisse hinter der Spielachse. Erst wenn die statische Begegnung funktioniert, eine Variante mit Bewegung ausprobieren. Auf diese Weise lässt sich ein Fehlsprung einer konkreten Ursache zuordnen. In der ersten Variante kein gleichzeitiger zusätzlicher Ferngegner. Beim Eintritt das Sichtfeld vor der ersten Angriffswahl stabilisieren. Der Eintrittsbereich darf kein Spawn-Treffer sein.

## Eingaben und Gegenantworten festlegen

Der Spieler soll an einer sichtbaren Entscheidung erkennen, welche Aktion als Nächstes gebraucht wird. Die vollständige interne Attack-ID kennt nur der Entwickler. Zwei intern verschiedene Varianten dürfen dieselbe Ankündigung haben, wenn es im betreffenden sichtbaren Zustand eine gemeinsame verlässliche Reaktion gibt.

Beispiel. Zwei Varianten markieren eine Sperrfläche mit derselben Form. Die Aktion leave-stripe bedeutet, die sichtbare Markierung über einen aktuell erkennbaren freien Rand zu verlassen. Das ist nur dann dieselbe Strategie, wenn der Spieler diesen Rand vor der Bindung sehen kann. Erzwingt eine Variante links und die andere rechts, obwohl beide Bilder gleich aussehen, definiere richtungsgenaue Eingaben. Ein bloßer Sammelname wie ausweichen würde die fehlende Information verschleiern. Eine spätere Zusatzinformation zählt erst dann, wenn nach ihrem Erscheinen noch eine tatsächliche Wahl möglich ist.

### Rechenprobe

    python scripts/check_boss.py --boss examples/neutral-boss.json

start enthält alle regulär angebotenen Einstiege, hier normaler Eintritt und Randlage. states gruppiert Situationen anhand von Informationen, die der Spieler tatsächlich besitzt. Pro Situation existieren mögliche Attacken. cue ist die wahrnehmbare Information beim letzten relevanten Eingabezeitpunkt. replies ordnet jeder im Basisset ausführbaren Antwort alle möglichen Folgezustände zu. Eine fehlende Antwort gilt als unbrauchbar. Eine leere Antworttabelle bedeutet keine sichere Reaktion. WIN schließt den Ausschnitt ab. Für ein Modell des ganzen Bosses darf WIN erst nach tatsächlichem Sieg erreicht werden.

Der Prüfer beginnt bei WIN. Für jedes sichtbare Signal sucht er eine Antwort, die für alle dahinter verbleibenden Varianten erlaubt ist und deren sämtliche Ausgänge bereits zum Abschluss führen. Sind alle Signale einer Situation abgedeckt, erhält diese Situation einen Rang über ihren ungünstigsten Folgeentscheidungen. Die Berechnung endet, wenn kein weiterer Zustand hinzukommt. Eine Strategie mit fallenden Rängen terminiert innerhalb der ausgegebenen Anzahl an Entscheidungen. Wiederholungen ohne garantierten Fortschritt reichen dafür nicht. one_policy zeigt eine mögliche Wahl, keine automatische Steuerung.

Im neutralen Beispiel reichen für entry unter diesen Modellannahmen höchstens fünf Entscheidungen. Bei der niedrigen Strebe kann der Sprung in der Randlage enden. Dort stellt step-in zuerst den Zugang zur Öffnung her. Bei der offenen Klappe kann der Spieler mit der Basiswaffe in die nächste Phase gelangen. Die Zahlen sind keine Spieldauer oder gemessene Zahl an Schüssen. Das Muster abstrahiert eine erfolgreiche Schussgelegenheit als Fortschritt.

### Gegenproben, die echte Entwurfsfehler sichtbar machen

1. Gib scan-right in einer Testkopie ausschließlich die Antwort duck mit Ziel open. scan-left behält seine eigenen Antworten. Beide Varianten einzeln sind lösbar. In entry erscheint unter stripe ein leeres Objekt, weil die Ankündigungen keine gemeinsame Wahl zulassen. Lösungsmöglichkeiten sind früher sichtbar verschiedene Vorzeichen oder eine gemeinsame erreichbare Bewegung. Eine andere interne ID allein hat keine Wirkung.
2. Erlaube im Zustand edge nur wait zurück nach edge. Die Figur kann womöglich unbegrenzt überleben, ohne zu gewinnen. Prüfe, ob die reale Auswahl einen Fortschritt spätestens nach einer festen Zahl von Durchgängen erzwingt. Wenn ja, modelliere den sichtbaren Fortschritt als weitere Zustände. Zufallsgewicht allein gibt keine feste obere Schranke.
3. Der erfolgreiche Schuss führt wahlweise nach phase-two oder zurück nach open. Das Modell kann keine endliche Obergrenze garantieren. Bei tatsächlich sinkenden HP die Zustände nach garantierter verbleibender Trefferzahl aufteilen. Bei zufallsabhängiger Trefferchance separat die statistische Dauer untersuchen. Ein offener Modellbefund ist kein Beweis, dass ein Mensch den Boss niemals besiegen kann.

Exit 0 gilt für alle aufgeführten Starts, Exit 1 meldet mindestens einen ungeklärten Start, Exit 2 ungültige Daten. Auch bei Exit 0 die restlichen unresolved prüfen. Wenn eine regulär erreichbare Randlage fehlt, den Startsatz korrigieren. Modellannahmen setzen beobachtbare Zustände, vollständige Varianten und ehrliche Aktionsdefinitionen voraus. Wenn die richtige Entscheidung von verborgenem Gedächtnis abhängt, Varianten unter derselben Beobachtung zusammenführen. Der Prüfer berechnet keine allgemeinen Strategien mit unvollständiger Information.

## Integration in UE 5.9

1. Gemeinsame Definition für die Attacken aus enemy-implementation verwenden. In einer Data Table oder einem vorhandenen Data Asset Felder für stabile ID, Signal, erlaubte Bodenbereiche, Warnform, Zeitwerte, aktive Form, Erholung, Wiederholungsgrenze und nächste Phase verwalten. Keine laufenden Timer im geteilten Asset speichern. Für jeden Zielbereich eigene Markierungspunkte in der Testmap verwenden.
2. Im Bosscontroller nach einem abgeschlossenen Angriff Kandidaten anhand der wirklichen Arena, des belegten Raums und der Phase filtern. Für Tests eine gezielte Auswahl je Attacke anbieten. Bei gleichem Seed die gewählten IDs und den Verbrauch von Zufall getrennt protokollieren (P107). Eine isolierte Testauswahl darf in der regulären Version nicht aktiv bleiben.
3. Beim Start die gewählte Variante, Zielregion und das Ticket einfrieren. cue-visibility prüft die beobachtete Warnung. encounter-routes liefert Hinweise zu tatsächlich durchgehenden Ausweichbahnen. Erst dann die konkrete Eingabe mit CMC und dem richtigen Controllerprofil in UE verifizieren. Bei der Doppelsperre getrennte Angriffsfenster mit eigener Trefferregel benutzen. Das einfache AttackWindow deckt jeweils nur einen angenommenen Treffer ab.
4. Eine geplante Öffnung ist nur wertvoll, wenn ein Spieler von seinem tatsächlichen sicheren Standort aus handeln kann. Rechne exemplarisch bei 900 ms Öffnung mit 180 ms bis zur Kontrolle, 120 ms Schussstart und 450 cm bei 1500 cm/s Fluggeschwindigkeit. Dann bleiben 300 ms vor dem Schließen. Mit 100 ms Reserve bleiben 200 ms. Bei beweglichem Ziel, blockierender Abdeckung oder schräger Flugbahn am tatsächlichen Kontakt messen. Bei Halbintervall-Regel zählt ein Treffer exakt zur Schließzeit nicht.
5. Leite den Phasenwechsel aus bestätigtem Schaden ab. Ein ausstehender Wechsel besitzt eine klare Priorität hinter Tod und Abschluss einer zugesagten Gefahr. Alte Timer, aktive Flächen und Projektilbesitz beim Wechsel bewusst beenden oder kontrolliert auslaufen lassen. Stehen während der Umschaltung noch alte Gefahren im Raum, muss die erste neue sichere Antwort sie einbeziehen. Die Belohnung gehört zum Spielablauf und wird pro dauerhafter Freischaltung genau einmal verbucht.
6. Erst nach isolierten Proben die Varianten mischen. Capture je Fall mit sichtbarem Signal, letzter möglicher Eingabe, tatsächlicher Eingabe, Angriffsticket, Treffer, Folgezustand und Bildbeleg anlegen. Die Felder in replies aus diesen Proben aktualisieren. Eine lokale Modellprüfung erhält keine erfundenen Testpersonen oder Bewertungen.

## Spieltest für die zweite Phase

Variante A verändert die Reihenfolge bekannter Signale. Variante B verändert nur die nutzbare Standfläche. Für den ersten Vergleich jeweils eine einzige Variante gegen die unveränderte erste Phase testen. Erfrage nach dem Versuch, woran die nächste Bewegung erkennbar war. Wenn Spieler den richtigen Hinweis erkannt haben und trotzdem regelmäßig zu spät landen, zuerst Bewegungsbindung, Flugzeit und Sichtfenster untersuchen. Wenn sie keinen Hinweis nennen können, gezielt Form, Kontrast oder Platzierung prüfen. Für geübte Spieler kann eine frühere, riskantere Schussposition zusätzliche Tiefe bieten, ohne den regulären sicheren Abschluss zu verhindern.

| ID | Belastungsfall | Erwarteter Beleg |
|---|---|---|
| BD01 | Normaler Eintritt und beide Ränder | Alle tatsächlichen Einstiege mit Grundausstattung vertreten |
| BD02 | Ähnliches Signal bei zwei Varianten | Gemeinsame rettende Eingabe oder sichtbar unterschiedliche Information |
| BD03 | Vollständig leere Spezialenergie | Erreichbares wirksames Basisschussfenster |
| BD04 | Rückzug in die äußerste Ecke | Weg zur nächsten Öffnung ohne unbegrenzte Warteschleife |
| BD05 | Zweiteilige Flächenwirkung | Erster Ausweichort erlaubt rechtzeitige zweite Entscheidung |
| BD06 | Letzter Schuss exakt am Fensterrand | Eine konsistente zeitliche Entscheidung im Resolver und im Bild |
| BD07 | Mehrere Schwellen und Tod im gleichen Update | Keine nachträgliche neue Angriffszusage oder doppelte Belohnung |
| BD08 | Wiederholte Gegnerwahl bei ungünstigem Seed | Erzwungener Fortschritt oder dokumentierter unbeschränkter Verlauf |
| BD09 | Checkpoint-Retry mit alter Projektilgeneration | Alte Treffer abgewiesen, Kamera stabil, neuer Eingang steuerbar |
| BD10 | Erste Begegnung mit freiwilligen Spielern | Erklärung der Warnung getrennt von Ausführungsfehlern erfasst |
