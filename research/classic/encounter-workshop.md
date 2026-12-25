# Vom einzelnen Gegner zum zusammenhängenden Level

Für DESIGN oder QA mit Glimmer. Wähle eine bereits geplante Stage und erstelle für einen Abschnitt zwei spielbare Varianten. Die folgenden Beispiele sind eigene Entwürfe. Alle Zahlen sind Vorschläge für die Testmap. Eigene Messungen in UE stehen aus.

## Was aus der Classic-Reihe hilft

D01, Kitamura im übersetzten Interview, Abschnitt Level Design and Replayability. Die Laufgeschwindigkeit floss in seine Umfangsplanung ein. Die Abfolge kleiner Gegner konnte den Druck innerhalb einer Gruppe verändern und mit einer leichteren Aktion ausklingen. Sein Bericht betrifft seine Gestaltungspraxis. Er liefert keine allgemeingültige Formel für Zahl oder Abstand von Gegnern.

D05, Oda und Tsuchiya zu Mega Man 11, Fragen zum Stage-Design und zu verworfenen Prototypen. Vom verständlichen Bossmotiv gelangte das Team über dessen Tätigkeit zur Umgebung. Es erprobte unterschiedliche Größen mit einem flexiblen Stellvertreter. Ein früher zusätzlicher Bossauftritt kostete Zeit und verriet Verhalten aus dem Finale. Für unser Projekt folgt daraus eine Produktionsfrage. Was kann der Spieler zuerst an der Umgebung erkennen, später am Gegner anwenden und im Finale unter Druck entscheiden?

D15 zu 9 und 10 motiviert getrennte Schwierigkeitsversuche. D18 und D20 ergänzen die Perspektive um Raumfolge und Wiederanlauf. Die folgenden Zuordnungen sind Designhypothesen. Die Titelberichte cl01 bis cl11 enthalten den jeweiligen historischen Kontext.

| Bezug | Experiment im eigenen Spiel | Was wäre ein Gegenbefund? |
|---|---|---|
| CL01, CL02 | Jeden offenen Einstieg mit Grundwaffe testen. Ende einer Druckpassage einmal mit einfacher Anwendung, einmal mit zusätzlicher Steigerung spielen. | Die leichte Anwendung verlängert nur den Weg. Kürzen und erneut testen. |
| CL03 | Optionales schnelles Bodenmanöver in derselben Strecke an und aus. Sichtvorlauf beim schnellsten legalen Start messen. | Das Manöver überspringt die einzige Lernstelle oder zwingt die Kamera zum Sprung. |
| CL04, CL05 | Falls Aufladen vorhanden, die erste Gegneröffnung mit und ohne vorbereiteten Schuss testen. Optionalen Fund erst im zweiten Durchlauf platzieren. | Dauerladen dominiert jede Antwort oder die Fundanzeige lenkt im entscheidenden Moment ab. |
| CL06 | Ein zweiter Bewegungszustand bekommt einen freiwilligen Abzweig mit sicherem Ausstieg auch bei Erschöpfung. | Zustandsende klemmt die Figur unter einer Decke ein. |
| CL07, CL08 | Einkauf oder Sonderpassage isoliert in einer Kopie der Testmap untersuchen. Nach Rückkehr dieselbe einfache Aktion prüfen. | Der Spieler erwartet geänderte Steuerung oder hält einen Kauf für Pflicht. |
| CL09, CL10 | Reduziertes Basisset gegen eigenes Hilfsprofil prüfen. Einmal nur Warnzeit, einmal nur Weg zum Wiederanlauf ändern. | Weniger Schaden lässt denselben unverständlichen Fehler bestehen. |
| CL11 | Weltfunktion, Gegnerabsicht und Bossentscheidung in einem Satz verbinden. Pixelprofil an und aus, identische Trefferregeln. | Die Ursache bleibt ohne HUD-Erklärung verborgen oder die Warnung geht im Effekt unter. |

## Eigene Werkstattstrecke „Prüfbrücke“

Eine Prüfstation sortiert fehlerhafte Bauteile aus. Eine Schiene zeigt vor dem Auslösen an, welchen Streifen sie beansprucht. Spieler lernen, den letzten sicheren Standplatz zu erkennen und ihren Schuss für einen günstigen Moment aufzuheben. Die Kamera scrollt kontinuierlich. Die Buchstaben bezeichnen Messabschnitte, keine Bildschirmgrenzen.

### Kalibrierung

Ermittle die kleinste nutzbare Sichtbreite W entlang X bei allen unterstützten Bildformaten nach Abzug dauerhafter Verdeckung. V ist die gemessene höchste Annäherungsgeschwindigkeit im untersuchten Zustand. B ist der gemessene Bremsweg ab angenommener Eingabe. J ist die konservativ wiederholt gelandete horizontale Distanz für genau dieses Starttempo und diesen Höhenversatz. Verwechsle Kapselmitte, Aufstandsfläche und sichtbare Meshkante nicht. Definiere die Messpunkte vor dem Bau. Bei mehreren Bewegungsprofilen die Tabelle pro Profil führen.

Für eine ruhende Sperre und die Antwort „vor der Kante stoppen“ gilt als erste Abschätzung

    nötige freie Strecke = V × (Erkennungszeit + Eingabeverzug) + B + Sicherheitsabstand

Nur Zeiten addieren, die B noch nicht enthält. Beispiel mit 480 cm/s, 0,30 s, 0,05 s, 44 cm und 28 cm ergibt 240 cm. Bei 200 cm bis zur Grenze fehlen 40 cm. Warnung vorziehen, Anlauf verändern oder Hindernis versetzen. Mehr Lebenspunkte ändern diese Rechnung nicht. Bei einer entgegenkommenden Sperre auch deren Weg bis zum vollständigen Stopp einrechnen. Bei Sprungbindung stattdessen früheste kontrollierbare Landung im Motion Lab prüfen. Ein rechnerisch langer Kameravorlauf hilft wenig, wenn das Signal erst später sichtbar wird.

| Abschnitt | Bauauftrag | Geprüfte Entscheidung | Rückfall oder Vereinfachung |
|---|---|---|---|
| A, Beobachtung | Breiter ebener Boden. Die erste Schiene bewegt sich hinter einer Scheibe, ohne Schaden. Ein unverwechselbares Zeichen markiert die Wirkrichtung. | Kann jemand die nächste Bewegung vorhersagen? | Hintergrund reduzieren. Die Schiene darf nicht für eine begehbare Plattform gehalten werden. |
| B, Anwendung | Gleiche Anzeige auf dem Boden, hinter der Grenze ein erreichbares freies Feld. Erstmalig ungefährlicher Schub auf breiten Boden. | Stoppen oder rechtzeitig durchlaufen? | Mehr freie Strecke vor dem Auslöser. Rückwärts denselben Versuch wiederholen. |
| C, Gegner | Ein beweglicher Prüfer hält an einer eigenen Markierung an, legt seine Richtung fest und schiebt kurz entlang der Fläche. Im Auslauf öffnet sich seine empfindliche Seite. | Abstand halten oder über die Bahn ausweichen und beim Abbremsen schießen? | Zuerst durchgehend verwundbar testen. Wo kein Schussfenster erreichbar ist, Bewegungsende oder Deckung verändern. |
| D, Variation | Derselbe Prüfer hinter einem kleinen Niveauwechsel. Sichere Landefläche vollständig einsehbar. Frühester Angriff abhängig vom letzten kontrollierbaren Punkt. | Vor dem Sprung warten oder nach sicherer Landung reagieren? | Angriff bis nach Landung verzögern. Nur die Geometrie ändern und mit C vergleichen. |
| E, Kombination | Eine seitliche Messleuchte zeichnet eine spätere Sperrzone. Prüfer und Leuchte dürfen gemeinsam höchstens den nachgewiesenen Raum beanspruchen. | Welche freie Fläche bleibt bis zur Erholung erreichbar? | Leuchte zeitlich versetzen oder streichen, wenn beide Antworten einander ausschließen. |
| F, Entlastung | Bereits bekannte Schiene mit übersichtlichem Vorlauf. Kurzer freiwilliger Aussichtspunkt zeigt die nächste Anlage. Sicherer Checkpoint. | Gelernte Bewegung im Fluss ausführen und selbstständig weitergehen. | Falls der Weg beim Retry zur Pflichtpause wird, Checkpoint verschieben. |
| G, Prüfung | Eigenständiger Inspektionsroboter verändert die Reihenfolge der freigegebenen Bodenbereiche. Seine Form zeigt, welcher Bereich gesichert ist. | Zwischen sicherem Stand und früherem, riskanterem Schuss entscheiden. | Erst eine Entscheidungsart, dann die Kombination. Beim Tod direkt zum sicheren Wiederanlauf. |

Bau zuerst A–C. Messe danach D mit identischem Gegnerprofil. E kommt hinzu, sobald ein freiwilliger Testspieler die Grundregel erklären kann oder ein interner Durchlauf zunächst eine prüfbare Arbeitshypothese liefert. Den Status der menschlichen Prüfung offen lassen. Vor dem Boss darf eine Umgebungssituation seine Regel ankündigen. Der Boss erhält eine eigene räumliche Entscheidung, die vorher noch keine vollständige Begegnung vorweggenommen hat.

### Zwei Varianten von D

D1 zeigt den Prüfer bereits vor dem Absprung. Seine Warnung beginnt bei einer gut sichtbaren Bodenmarke. D2 verschiebt ausschließlich den Warnbeginn auf die bestätigte Landung. Halte HP, Terrain, Kamera, Geschwindigkeit und Startzustand gleich. Halte fest, ob der Spieler vor dem Sprung noch eine freie Wahl hatte. Wenn D1 Fehler im Flug erzeugt, unterscheide zu späte Sicht, zu spätes Verstehen und tatsächliche Bewegungsbindung. Probe ohne Gegner, mit harmloser Anzeige und anschließend mit Wirkung. Bei D2 auf den umgekehrten Fehler achten. Wer absichtlich auf der Plattform stehen bleibt, darf den Gegner nicht durch wiederholte Landungen dauerhaft am Handeln hindern. Aktivierung pro Begegnung und Versuch speichern.

### Gegner durch Platzierung variieren

| Rolle | Auf ebenem Boden | Bei einer Kante | Beim Rücklauf |
|---|---|---|---|
| Prüfer mit kurzem Vorstoß | Stoppen, Abstand oder Übersprung | Anker und Bremsende vor Kante festlegen, kein erzwungener Blindflug | Richtung bis zum Ende der angekündigten Aktion binden |
| Faltblende mit zeitweiser Deckung | Offene Seite und Schusszeit lesen | Dauerhafte sichere Schussposition mit Grundwaffe vorsehen | Kein geschlossenes Hindernis hinter dem Spieler erzeugen |
| Vermesser mit verzögerter Bodenmarke | Ort bei Zusage fixieren, vorher frei anvisieren | Markierung darf die einzige Landung während Bindung nicht vollständig schließen | Alte Markierung läuft sichtbar aus oder wird ausdrücklich aufgehoben |
| Sammeldrohne mit niedriger Querfahrt | Höhe lesen, Lauf oder Sprung wählen | Flugbahn erst neben einer flachen Fläche prüfen | Beim Umdrehen kein neuer Anflug aus dem unsichtbaren Bereich |
| Schaltwart, der ein Tor bedient | Sichtbaren Zweck und Schaltzustand erkennen | Sicherer Warteort vor dem Tor, Öffnung lang genug für Durchlauf | Tod oder Entladen des Warts darf den Rückweg nicht dauerhaft sperren |

Eine Rolle darf in verschiedenen Räumen unterschiedliche Fragen stellen. Behalte das Erkennungszeichen und die Grundreaktion bei. Wechselt die Regel, kündige die Abweichung vor dem ersten Schaden sichtbar an.

### Messblatt für den Editor

Lege in einer eigenen Testmap Startmarker vor A, C, D und F an. Nimm die physischen Boden- und Sperrkanten aus layout-lab. Zeichne einen Debugrahmen für W und einen zweiten für den Abstand bis zur letzten sicheren Entscheidung. Setze Marker für erste Sicht, lesbare Warnung, letzte mögliche Eingabe, tatsächliche Annahme, Landung, Treffer und erneute Kontrolle. Je Versuch Build, Profil, Richtung, Variante, Seed, Status und Beleg aufnehmen. Bei Fehler zuerst den frühesten abweichenden Marker suchen. Vergleiche dieselbe Stelle nach einem Checkpoint-Neustart und nach normalem Anlauf. Bei 30, 60 und 120 FPS möglichst gleiche reale Zustände vergleichen. Die Detailmodule motion-lab, combat-runtime und playtest-lab einzeln nachladen.

| ID | Belastungsprobe | Gesuchter Befund |
|---|---|---|
| EW01 | Vom langsamsten Start bis zur schnellsten legalen Annäherung | Stopp vor Sperre messbar oder alternative sichere Aktion belegt |
| EW02 | Erstkontakt ohne Ton und bei reduzierter Bewegung | Richtung der Wirkung vor Festlegung erkennbar |
| EW03 | Nur Gelände, dann Warnung, dann Gefahr | Ursache des ersten Fehlers eingrenzbar |
| EW04 | D1 und D2 mit gleichem Profil | Zeitpunkt der letzten freien Entscheidung dokumentiert |
| EW05 | Kombinationsraum mit früher und später Landung | Gemeinsame durchgehende Antwort vorhanden |
| EW06 | Rücklauf und sofortige Umkehr am Aktivierungsrand | Kein neuer Angriff ohne erneute sichtbare Warnung |
| EW07 | Boss mit leerer Spezialenergie | Erreichbares Schussfenster, beendbarer Kampf und einmalige Belohnung |
| EW08 | Tod und erneuter Start vor der Prüfung | Keine alte Markierung, keine ungewollte Wiederholungsstrecke |

Übergabe an Glimmer als kompakter Arbeitsauftrag. Liefere einen Auszug der Messpunkte für C und D, eine begründete Wahl D1/D2, einen offenen Gegenbefund und den nächsten konkreten Editorversuch. Ohne Enginezugriff nur Plan und Berechnungen ausweisen.
