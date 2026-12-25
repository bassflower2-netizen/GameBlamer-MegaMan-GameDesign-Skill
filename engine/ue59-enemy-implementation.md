# Gegner in UE 5.9 umsetzen und reproduzierbar prüfen

Einzelspieler auf der X/Z-Ebene. Als Beispiel dient der Vermesser aus encounter-workshop. Er zeigt vorübergehend einen Bodenstreifen, bindet sich bei Warnbeginn an diese Position und kann dort einmal treffen. Zum Vergleich nutzt der Prüfer denselben Zeitvertrag mit einer bewegten Trefferfläche. Die Variante mit Flächenwirkung braucht keinen Actor pro Projektil. Quellen P30, P32, P33, P68, P116 und P117. Die UE-Anbindung ist ein Entwurf. Der portable Kern wurde außerhalb der Engine kompiliert.

## Schnittstelle und Zuständigkeit

Lege für den ersten Test eine abgeleitete Testklasse oder Blueprint-Variante des vorhandenen Gegners an. Verfolge vorhandene Angriffs- und Schadenspfade zuerst bis zum HP-Abzug. Verwende genau eine Laufzeitautorität. Falls bereits ein funktionierendes System existiert, dienen Beispiele und Tests zum Vergleich. Keine parallele Schadensberechnung einführen.

| Objekt im Projekt | Autorenwerte | Veränderlicher Zustand |
|---|---|---|
| Gegnerdefinition | Geschwindigkeit, Standbereich relativ zum Anker, Vorwarnung, aktive Dauer, Erholung, Zielbreite, Reichweite | keiner |
| Platzierter Anker | stabile ID, X/Z-Ursprung, Blickrichtung, Gruppe, erlaubte Bodenflächen | Laufzeitbindung an Instanz |
| Begegnungssteuerung | gemeinsame erlaubte Angriffskombinationen, erste sichtbare Zone und Rückkehrschwelle | Reservierung je Feind, aktueller Versuch, Reihenfolge wartender Kandidaten |
| Gegnerkomponente | Verweis auf Definition | eigenes AttackWindow, festgelegte Zielkoordinate, Warnungsdarstellung, letzte aktive Position |
| Trefferverarbeitung | Regeln für Team, Schutz und Rückstoß | aktueller Zustand des Ziels, bereits akzeptierte Wirkung |
| Spielablauf | definierte Startzustände je Checkpoint | neue Versuchsgeneration, Tod, Belohnung, Übergang |

Sicht, Entfernung und Schusslinie getrennt auswerten. Ein Gegner kann sichtbar und hinter einem Hindernis sein. Eine geometrisch freie Schusslinie kann außerhalb der Kamera beginnen. Leite den sichtbaren Bereich aus der tatsächlichen Gameplay-Kamera und dem nutzbaren Viewport ab. Kameraeffekte und Dekor können die Warnung zusätzlich verdecken. Prüfe sie am gerenderten Bild. Vermeide Render-Zeitstempel als alleinigen Ersatz für sichtbare Warnung.

## Einbaupfad für C++

examples/cpp/AttackWindow.h enthält reines C++17 ohne UObject-Abhängigkeit. examples/cpp/TestAttackWindow.cpp ist ein separates Programm mit main und gehört außerhalb der UE-Module. Bei Integration nur den Header in den privaten Quellbereich der gewählten Spielkomponente übernehmen. Um Konflikte mit vorhandenen Klassen zu vermeiden, Namespaces und Include-Reihenfolge lokal prüfen. Die Komponente hält z. B. TUniquePtr<PixelProtocolLab::AttackWindow> als gewöhnliches privates C++-Feld. Konstruktion erst nach Zuteilung einer eindeutigen positiven Gegner-ID und Epoch. Bei Vorwärtsdeklaration Destruktor dort definieren, wo der Typ vollständig ist. Keine Blueprint-Reflexion der Standardtypen voraussetzen.

1. Im Begegnungscontroller Kandidaten sammeln. Sortiere etwa nach längster Wartezeit, bei Gleichstand nach stabiler ID. Prüfe Bodenbindung, Restzeit bis entscheidbarer Landung, freie Schusslinie und gemeinsame Ausweichroute. Erst dann exklusiven Platz gewähren. Eine bloße Obergrenze von zwei Gegnern beweist keine Verträglichkeit.
2. Prüfe den Zielpunkt gegen gültige Bodenfläche und Sichtbereich. Die Warnung verwendet dieselben Positionen und Breiten wie die spätere Wirkfläche. Beim Start genaue Zielposition einfrieren. Für nicht ebene Räume zusätzlich Ziel-Z und die zugehörige Boden-ID beim Besitzer sichern. Keine nachträgliche Zielkorrektur. Das Beispiel nimmt eine stationäre Ebene an.
3. Der Besitzer ruft Begin(Epoch, Now, Timing, ZielX, Visible, Granted) beim Start der sichtbaren Warnung auf. Bei false Reservierung unverzüglich zurückgeben. Bei true Current() als unveränderliches Ticket für diesen Angriff sichern. Eine alte Callback-Funktion darf niemals Current() erneut abfragen und damit die Identität des neuen Angriffs übernehmen.
4. Eine Spielzeit pro Update einlesen. Step(Ticket, Now, Visible) vor Kontaktprüfung aufrufen. Bei false diese Anfrage verwerfen. Bei Phase Active die eigene Wirkfläche prüfen. Claim(Ticket, Now, Eligible) bekommt dieselbe double-Variable. Eligible schließt lebendes Ziel, richtige Ebene, Kontakt, Team und Schutz ein. Bei true im gleichen Aufruf den zuvor autorisierten Treffer verbindlich anwenden. Keine zweite asynchrone Entscheidung über denselben Treffer. Falls das vorhandene System Schaden erst später bestätigt, muss der Resolver selbst die Reservierung übernehmen oder verwerfen.
5. Beim Übergang aus Warning ohne Wirkung Markierung entfernen. Bei Recovery keine aktive Trefferfläche mehr. Bei Ready oder Cancel Reservierung genau einmal anhand des Tickets freigeben. Kill schließt die Instanz bis zum Reset. Falls Warnung in der aktiven Phase verschwinden kann, entscheide eine sichtbare Restdarstellung oder explizit Cancel vor der Abfrage. Der Kern bricht Sichtverlust automatisch nur bis einschließlich erstem aktiven Sample ab.
6. Bei Checkpoint-Restart zuerst alle alten Tick-/Timer-/Eventpfade sperren, neue Generation vergeben, Slots und Wirkflächen räumen, beteiligte Instanzen zurücksetzen und erst dann wieder aktivieren. Reset verlangt eine größere Epoch. Eine ersetzte Instanz braucht eine neue ID oder Epoch. EndPlay löst Bindungen und Slots, auch beim Levelwechsel. Bei Pooling dieselbe Rücknahme beim Deaktivieren ausführen, da EndPlay dafür ausbleiben kann.

### Ablauf in einem Update, als Pseudocode

    Zeit = eine gemeinsame Gameplayzeit
    Ticket = bei Beginn gespeicherter Wert
    falls Step(Ticket, Zeit, WarnungSichtbar) fehlschlägt: Ende
    falls Phase == Active:
        Kandidaten = Abfrage im festgelegten Bereich
        für den Spieler höchstens einmal:
            erlaubt = Kontakt und aktuelle Schadensregeln
            falls Claim(Ticket, Zeit, erlaubt): Treffer verbindlich ausführen
    falls Instanz und Ticket weiterhin gültig: Phasenwechsel darstellen und Slot bereinigen

Der Resolver kann synchron Tod oder Reset auslösen. Nach Rückkehr keine veralteten Zeiger oder Slotzuordnungen verwenden. Bei mehreren Gegnern im selben Update die gültigen Anfragen in festgelegter Reihenfolge verarbeiten und Schutz vor jeder Zusage neu prüfen. Der Kern dedupliziert pro Angreifer. Globalen Trefferschutz entscheidet weiterhin der Projektresolver.

## Gleichwertiger Blueprint-Aufbau

Für Blueprint-only denselben Vertrag mit einem Enum und einer Struktur abbilden. Einen der beiden Implementierungswege auswählen. Keine zusätzliche C++-Abhängigkeit erforderlich.

- Event BeginPlay wartet auf Initialisierung der Anker-ID und des Versuchs. Setze Zustand Ready, bConsumed aus, Zeiten auf definierte Werte. Actor BeginOverlap meldet lediglich einen Kandidaten. Überlappungen von Kapsel und Mesh über eine eindeutige Spielerreferenz zusammenführen.
- Funktion TryStart prüft Ready, gültiges Ziel, Sicht, Freigabe und positive Phasendauern. Serial erhöhen, Ziel sichern, Warnung einschalten und drei absolute Endzeiten aus demselben Zeitwert bilden. Die Richtung der Warnung bleibt auch beim Überspringen des Gegners gleich.
- Funktion Advance wertet die Endzeiten vom spätesten zum frühesten aus. Jetzt ab End ergibt Ready, ab Close Recovery, ab Open Active, sonst Warning. Während Warning zuerst Sichtverlust abfangen. Ein Frame, der das gesamte aktive Fenster überspringt, erzeugt keinen nachträglichen Treffer. Solche Vorfälle zählen und unter Last prüfen.
- Kontaktprüfung ausschließlich im aktiven Zweig. Vor dem synchronen Schadensaufruf bConsumed setzen. BeginOverlap allein übersieht ein Ziel, das schon vor der Aktivierung im Bereich stand. Eine explizite Abfrage beim Eintritt in Active und in den weiteren aktiven Updates berücksichtigt stehende Ziele.
- Funktion Abort erhält das ursprüngliche Ticket. Nur bei Übereinstimmung Effekte, Abfragen und Platz beenden. Werden Timer für kosmetische Ereignisse genutzt, Clear and Invalidate Timer by Handle beim Abbruch aufrufen (P117). Latente Aktionen und delegierte Rückrufe separat behandeln. Eine verspätete Animation darf keine zweite Aktivierung auslösen.
- Optionaler StateTree (P68) liefert etwa Auswahl zwischen Wache, Rückkehr und Kampf. Nur eine Task darf die Angriffszusage besitzen. Beim Verlassen prüfen, ob der betreffende Angriff abbrechen soll. Eltern- und Kindzustände dürfen keine konkurrierenden Zeitgeber starten.

## Physik und Reihenfolge

P32 beschreibt Tickgruppen und Abhängigkeiten. Für den Prototyp zuerst die tatsächliche Abfolge von Bewegung, Zielprobe, Kamera, Angriff und Debugzeichnung mit Frame-ID aufzeichnen. Falls eine Komponente die Bewegung der aktuellen Simulation benötigt, gezielte Tick-Voraussetzung setzen und auf Zyklen prüfen. Ein pauschaler Gruppenwechsel garantiert keine bereits aktualisierte Kamera. Im Zweifel eine stabil bestätigte Warnung abwarten, dabei das Reaktionsfenster ab Sichtbarkeit vollständig gewähren.

Für den ruhenden Vermesser die begrenzte Trefferbox mit der Spielerebene und der richtigen Bodenhöhe schneiden. Für den bewegten Prüfer die letzte und neue Position der wirksamen Form verwenden. P116 beschreibt SphereTraceMulti bis einschließlich erstem blockierendem Kontakt. Bei Überlappungen die Trefferliste auswerten, ein blockierendes Dekoelement kann den restlichen Weg abschneiden. Form und Radius müssen zur sichtbaren Fläche passen. Ein Sweep gegen nur die Endposition eines ebenfalls bewegten Ziels kann Kreuzungen verpassen. Für schnelle Gegenbewegung beide Bewegungen im selben Zeitintervall aufzeichnen und den relativen Weg mit geeigneter Form prüfen. Bei Teleport, Respawn oder erstmaliger Aktivierung keine Strecke vom alten Leben sweepen. Bei einem Tick über die Aktivgrenze den abgetasteten Weg auf die tatsächliche aktive Zeit beschränken. Der Beispielheader liefert Phasen und keine Physik.

## Reproduzieren

Linux, im Skillordner

    g++ -std=c++17 -Wall -Wextra -Werror -pedantic examples/cpp/TestAttackWindow.cpp -o /tmp/attack-window && /tmp/attack-window

Windows, in einer Visual Studio Developer PowerShell mit verfügbarem cl.exe, aus einem temporären Buildordner mit angepasstem Quellpfad

    cl.exe /std:c++17 /EHsc /W4 /Fe:AttackWindowTest.exe <Pfad-zur-TestAttackWindow.cpp>
    if ($LASTEXITCODE -eq 0) { .\AttackWindowTest.exe }

Der portable Test ist ein eigener CI-Schritt neben dem Python-Runner. Kein UE-Build und keine Garantie für MSVC. Die Fälle prüfen u. a. Grenzzeiten, ungültige Signale, alte Tickets, Doppeltreffer, Abbruch, Tod und drei Abtastraten. Für UE zusätzlich die folgenden Proben ausführen.

| ID | Test in UE | Erwartung |
|---|---|---|
| EI01 | Spieler steht schon vor Aktivierung in der Zone | Ein gültiger Treffer ohne neues BeginOverlap |
| EI02 | Zwei überlappende Komponenten desselben Spielers | Eine Wirkung, ein HP-Eintrag |
| EI03 | Richtungswechsel nach Zielbindung | Anzeige und Wirkung bleiben deckungsgleich |
| EI04 | Warnung am Kamerarand verdeckt | Abbruch oder vollständig neu gewährte sichtbare Warnzeit |
| EI05 | Sichtbarer Gegner hinter dünner Wand | Blocker und vorgesehene Abfrage stimmen überein |
| EI06 | Zwei Angreifer im selben Update | Stabiler Gewinner, Schutz vor zweiter Zusage geprüft |
| EI07 | Tod, Neustart und alter Callback | Alte Generation erzeugt weder Treffer noch Slotverlust |
| EI08 | Erzwungener langer Frame | Kein verspäteter unsichtbarer Schaden, verpasste Aktivphase protokolliert |
| EI09 | Gegner und Spieler kreuzen sich schnell | Relative Bewegung und Kollisionsentscheidung nachvollziehbar |
| EI10 | Normale Anreise und Checkpoint-Start im Paket | Gleiche anfängliche Regeln, saubere Rücknahme beim Entladen |
