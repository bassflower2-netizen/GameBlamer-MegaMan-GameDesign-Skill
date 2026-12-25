# Zwei faire Gegner, eine unlösbare Kombination?

Arbeite mit einer festen Startposition und einem kurzen Abschnitt aus encounter-workshop. Ziel ist eine durchgängige, rechtzeitig steuerbare Antwort. Eine freie Fläche zu jedem Zeitpunkt kann auf der falschen Seite des Gegners liegen. Das folgende Screening verfolgt deshalb ganze Bewegungsbahnen. Grundlage sind die Rollen aus D09, die Raumplanung aus D18 und die technische Unterscheidung zwischen Kollision und Abfrage aus P30 und P116. Rechenverfahren und Zahlen sind eigene Beispiele.

## Eine konkrete Diagnose

    python scripts/check_encounter_routes.py --scene examples/neutral-encounter.json

Die synthetische Szene dauert 1200 ms. Der Spieler erkennt das gemeinsame Signal bei 100 ms. Die beispielhafte Reaktionsreserve beträgt 250 ms. Die Bahn bis 350 ms ist für alle Varianten identisch. Die Figur hat halbe Ausdehnungen von 15 und 30 cm, der Zusatzabstand beträgt 3 cm. Alle Werte beziehen sich auf die Mittelpunkte der Formen. Ohne Reserve beginnt eine andere Prüfbedingung. Die Werte stammen aus keiner Messung der Classic-Reihe.

| Eingabe | Untere Gefahr | Obere Gefahr | Ergebnis für beide |
|---|---|---|---|
| Halten | Kontakt nach rund 603,33 ms | frei | gesperrt |
| Springen | frei | Kontakt bei 550 ms | gesperrt |
| Zurückweichen | frei | frei | Kandidat |

Die untere Gefahr bewegt sich während 200 ms von +60 cm auf −60 cm. Selbst wenn nur Anfang und Ende der Bewegung aufgezeichnet werden, erkennt die relative Segmentprüfung den Kontakt in der Mitte. Ist hinter der Figur eine Wand, darf der Rückweg in diesem Test nicht als gültige Bahn erscheinen. Entferne in einer separaten Kopie der Fixture den Eintrag back. Die Ausgabe pair_conflicts nennt low und high. Jetzt zeigt sich, dass jede Einzelgefahr isoliert eine Lösung hat und zusammen alle hier geprüften Handlungen scheitern.

### Drei unterschiedliche Reparaturen testen

1. **Zeit**. Schiebe in der Kopie ohne Rückweg den oberen aktiven Abschnitt von 550–750 auf 950–1150 ms. Die Sprungbahn ist dann wieder unten. Beide Wirkungen bleiben erhalten. Prüfe, ob die neue Warnung noch zur späteren Aktivierung passt.
2. **Raum**. Stelle einen tatsächlich gangbaren Rückzug her. Miss in UE die Bahn mit Bremsweg, Wand, Restgeschwindigkeit und Kamerarücklauf. Eine erfundene Rückzugsbahn würde das Problem nur verdecken.
3. **Regel**. Die Begegnungssteuerung reserviert den oberen Bereich erst nach bestätigter Erholung des unteren Angriffs. Eine wartende Anfrage darf erst mit einer neuen sichtbaren Warnung aktiv werden. Teste, ob durch häufige Wiederholung immer derselbe Gegner den Platz bekommt.

Pro Variante nur eine Änderung. Notiere verlorene und neu gewonnene Optionen. Ein Spieler, der nur mit einem vorher unbekannten Sprung vor der Warnung überlebt, hat keine brauchbare Erstreaktion. Bleibt genau eine Antwort übrig, zusätzlich deren Eingabespielraum und Auffindbarkeit testen. Die Anzahl überlebender Bahnen ist abhängig vom gewählten Satz an Eingaben.

## UE-Export vorbereiten

- Eine Datei pro Build, Profil, Einstieg, Variante und deterministischem Gegnerablauf. source ist synthetic_fixture oder declared_local_capture. Letzteres erfordert build_id, map_id, entry_id, profile_id und run_id. Die Bezeichnung ist eine Eigendeklaration. Die Datei enthält keine persönlichen Daten.
- Zeitbasis in Millisekunden ab gemeinsamem Start, Koordinaten X/Z in cm relativ zu demselben unveränderten Ursprung. player_half_cm und half_cm bezeichnen halbe Breite und Höhe. Punkte sind [Zeit, X, Z]. Jede Spielbahn umfasst 0 bis duration_ms. Je Gefahr ist ausschließlich das Intervall vom ersten bis zum letzten Punkt aktiv. Für zwei Aktivfenster zwei eigene IDs benutzen. Markierungen in der Vorwarnphase nicht als aktive Schäden exportieren.
- In einer eigenen Testmap Startgeschwindigkeit, Bodenbindung, Cooldowns, Eingabepuffer, Weltzeit und Seed reproduzieren. Vor jedem Durchlauf Trigger und Gegner neu initialisieren. Die Bewegungsbahn des Spielers mit tatsächlicher UE-Bewegung aufzeichnen, etwa nach Anwendung der Bewegungsupdates. Für kontrafaktische Bahnen kann der Resolver im Testmodus den ersten Kontakt nur protokollieren. Kollision mit der Umgebung bleibt an. Ab dem ersten normalerweise verhaltensändernden Treffer ist der weitere Verlauf hypothetisch.
- Alle Routen müssen bis cue_ms + response_ms dieselbe Bahn haben. Auch unterschiedlich abgetastete Punkte werden per Interpolation verglichen. decision_ms gibt die erste von der Gefahr abhängige Eingabe an. Das Modell verwirft zu frühe Entscheidungen. Eine Haltung ohne notwendige Eingabe erhält als Vergleichszeit den frühesten freien Entscheidungszeitpunkt. Für reale Abweichungen zwischen Versuchen die Ursachen zuerst prüfen. Die Gleichheitstoleranz von 0,000001 cm eignet sich für reproduzierbare Testzustände. Stark abweichende Starts separat auswerten.
- cue_ms entspricht dem Zeitpunkt, an dem die für die Entscheidung erforderliche Information sichtbar ist. Bei zwei zeitversetzten Ankündigungen die frühere Aktion nur anhand der dann bereits sichtbaren Information wählen. Unterscheiden sich zwei spätere Varianten, denselben Eingabepräfix für beide testen, dann an der zweiten Warnung mit neuen Teilproblemen fortsetzen. Der Prüfer optimiert keine Strategie über unbekannte Zukünfte.
- Der Test nimmt bei allen Routen dieselbe Gefahrenbewegung an. Nachführende Gegner erst nach Zielbindung gemeinsam vergleichen. Bei unterschiedlichem Gegnerverhalten pro Spielerroute die zugehörigen Mitschnitte getrennt auswerten. Kein Zusammenwürfeln verschiedener Seeds. Durch eine andere Aktion ausgelöste Gegner separat simulieren.

## Was die Mathematik prüft

Zwischen zwei aufeinanderfolgenden Zeitpunkten werden die Mittelpunkte linear interpoliert. Auf jedem gemeinsamen Zeitstück ist die Differenz der Positionen ebenfalls linear. Für jede Achse wird das Zeitintervall bestimmt, in dem der Betrag der Differenz höchstens der Summe beider Halbausdehnungen und der Reserve entspricht. Erst wenn X- und Z-Zeitintervalle sich schneiden, entsteht ein Kontakt. Bei konstanter Differenz gilt die Achse durchgehend als frei oder überlappend. Bloße Berührung zählt konservativ, einschließlich des letzten aktiven Punkts. Der geschlossene Modellrand kann gegenüber einem halboffenen Runtime-Fenster einen zusätzlichen Grenzfall melden.

Grenzen des Modells. Statische achsenparallele Ausdehnungen, gemeinsame Y-Ebene, keine Rotation, keine Geometrieprüfung, keine exakte Kapsel, keine Sprungphysik. Bei einer gekrümmten Bahn Zwischenpunkte und reale Extremstellen mitschreiben. Bei konstanter Beschleunigung a beträgt die maximale Abweichung von der geraden Sehne im Zeitstück der Dauer dt höchstens |a| × dt² / 8. Für beide Körper die Fehlergrenzen addieren und Einheiten beachten. Bei Impulsen, Kollision oder Zustandswechseln gesonderte Stützstellen benutzen. Teleports nie durch ein durchgehendes Segment verbinden. Die Reserve ist eine projektbezogene Annahme.

Exit 0 bedeutet mindestens eine deklarierte überlebende Bahn. Exit 1 bedeutet keine der gelisteten Bahnen überlebt rechtzeitig. Exit 2 bedeutet ungültige Eingabe. pair_conflicts meldet nur Paare, die zusammen alle rechtzeitigen Bahnen ausschließen und einzeln noch eine zulassen. Auch drei oder mehr Gefahren können erst zusammen alle Optionen schließen. Leere Paarliste bedeutet daher keine allgemeine Freigabe. Die Ausgabe ersetzt weder die LY-Kollisionsprüfung noch die reale Steuerungsprobe.

## Übergabe an Leveldesign und QA

| ID | Fall | Befund |
|---|---|---|
| ER01 | Einzelgefahren isolieren | Mindestens eine echte Grundantwort je Rolle |
| ER02 | Rückweg offen und geschlossen | Gültige Bahnen passen zur tatsächlichen Wand und zum Bremsweg |
| ER03 | Vorwarnung spät, Spieler im Flug | Nur rechtzeitig entscheidbare Handlungen berücksichtigt |
| ER04 | Gegenläufige Bewegung in einem Frame | Erster Kontakt zwischen Abtastpunkten nachvollziehbar |
| ER05 | Drei Gefahren, keine Paarblockade | Gemeinsames Ergebnis unabhängig von Paarliste geprüft |
| ER06 | Richtungswechsel, neuer Checkpoint-Einstieg | Getrennte Daten für verschiedene Startzustände |
| ER07 | Gegner reagiert auf die Spielereingabe | Zugehörige Bewegungen zusammen behalten |
| ER08 | Reparatur im tatsächlichen Spiel | Erfolgreiche Eingabe und Kontrollversuch mit ungünstigem Timing dokumentiert |
