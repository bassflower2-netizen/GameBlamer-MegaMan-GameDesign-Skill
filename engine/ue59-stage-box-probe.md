# Stimmt die gebaute Strecke mit dem Levelplan überein?

Zwei Dinge können bei identischem Bild unterschiedlich sein. Die Kapsel steht wegen eines geänderten Meshes auf einer anderen Kante. Oder die sichtbare Brücke ist korrekt, aber die Einstellung des Spielerkanals lässt die Figur hindurchfallen. Dieses Modul prüft eine kleine, explizit ausgewählte Gruppe statischer Boxen und die tatsächliche Spielerkapsel gegen die geplante Graybox. Bezüge P30, P108 und P118–P120. Der UE-Beispielcode wurde hier weder mit UnrealHeaderTool noch mit UnrealBuildTool kompiliert. Den Python-Vergleich haben wir mit synthetischen Daten ausgeführt.

## Kleinster praktikabler Einbau

1. Im vorhandenen Projekt eine separate Testmap oder Arbeitskopie wählen. Bestehende QA-Helfer vor einer neuen Klasse prüfen. Wenn eine C++-Testkomponente sinnvoll ist, examples/ue59/StageBoxProbe.h und StageBoxProbe.cpp im selben privaten Modulordner ablegen. Das Modul braucht Core, CoreUObject, Engine und Json in den passenden Build.cs-Abhängigkeiten. Json wird für die Implementierung benötigt. Die generierte Headerdatei entsteht durch den UE-Build. Den portablen Test mit eigener main-Funktion außerhalb der UE-Module lassen.
2. Prüfe lokal die UE-5.9-Header und das konfigurierte Modul. Baue das tatsächliche Editor-Target. Bei Fehlern zuerst UHT-Meldungen und Abhängigkeiten prüfen. Nach erfolgreichem Build erscheint die Blueprint-Funktion Capture Stage Boxes. Falls eine bestehende Klasse denselben Namen hat, projektspezifisch umbenennen. Bei Blueprint-only kann ein vorhandenes Exportwerkzeug das gleiche Schema aus den unten aufgeführten Werten erzeugen. Das Beispiel selbst erfordert C++.
3. Setze an jeder zu vergleichenden **Box-Komponente** genau einen Component Tag wie StageID=bridge. Der Teil hinter dem Gleichheitszeichen entspricht der Layout-ID. Verwende einheitliche Schreibweise ohne Leerzeichen und keine nur durch Groß-/Kleinschreibung verschiedenen IDs. Keine Actor Labels als Identität. Die C++-Funktion verändert keine Assets und schreibt keine Datei. Tags in der Testmap gehören zum bewussten Authoring.
4. Eine Test-Blueprint-Instanz hält explizite Referenzen auf Boden- und Blockerboxen. Über Make Array an Boxes anschließen. Als PlayerBody die tatsächlich bewegte aufrechte Spielerkapsel verwenden. Nach Registrierung der Komponenten und abgeschlossener Initialisierung am Spielstart in einem stabilen Stand auslösen. BuildId und ProfileId aus dem lokalen Testauftrag setzen. Ein einmaliger Capture pro definiertem Zustand genügt. Die Funktion ist in Shipping deaktiviert.
5. Rückgabewert zuerst prüfen. Bei false Array, Registrierung, gemeinsame World, Tags, Doppelbelegung und Build-/Profilfelder kontrollieren. Bei true OutJson vollständig als UTF-8-Text durch eine vorhandene lokale QA-Ausgabe sichern. Bei kleinen Maps kann man den vollständigen String im Debugger kopieren. Keine Logpräfixe, abgeschnittenen Zeilen oder doppelt serialisierten JSON-Strings übernehmen. Die Ausgabe enthält interne Komponentenpfade. Belege lokal halten.
6. Im Plan dieselbe Karte, Profil- und Buildkennung eindeutig zuordnen. GetMapName kann in PIE einen Präfix enthalten. Die tatsächliche Map-Identität vor dem Vergleich klären. Bei gleichnamigen Maps zusätzlich den Paketpfad im Testbericht prüfen. Versionsabweichungen anhand des gebauten Projekts auflösen. Das Überschreiben des unabhängigen Sollplans mit allen gemessenen Werten würde die Gegenprobe entwerten.
7. Probespiel mit sichtbarer Kollision und derselben Kapsel. Danach denselben Versuch im Development-Paket wiederholen. Die Testklasse muss dafür im Development-Target verfügbar sein. Keine reinen Editor-Module im Paket voraussetzen.

## Datenaustausch

    python scripts/check_stage_boxes.py --layout examples/neutral-layout.json --snapshot examples/neutral-boxes.json

Dieses Beispiel vergleicht vier feste Körper. Für Projektbelege --require-runtime ergänzen und beide Dateipfade durch die tatsächlichen Exporte ersetzen. Der Plan folgt check_layout.py und verwendet source project_export. Der Snapshot verwendet declared_runtime. Beides sind Deklarationen. Der Plan muss zunächst die bestehenden Layoutprüfungen bestehen. Der Abgleich weist die erste Abweichung aus. Nach einer Korrektur neu aufnehmen und erneut prüfen.

| Wert | Quelle und Bedeutung |
|---|---|
| player_query, upright | Spielerkollision am Actor und geeigneter Query-Modus an der Kapsel, aufrechte lokale Hochachse |
| radius, height, plane_y | skalierter Kapselradius, volle Höhe aus doppelter halber Höhe, aktuelle Weltposition Y im definierten Startzustand |
| boxes[].id, component | Stabile Design-ID und Diagnosepfad. IDs verbinden beide Dateien. Pfade dürfen zwischen PIE und Paket variieren. |
| center, half | Weltmittelpunkt und skalierte Halbausdehnungen in cm, jeweils X,Y,Z. Skalierung genau einmal anwenden. |
| unrotated, stationary | Identitätsrotation und Static Mobility. Bewusst enger Anwendungsbereich. |
| query, blocks_player, player_blocks | Actor-Kollision und QueryOnly oder QueryAndPhysics, danach beide Blockantworten auf den jeweiligen Objektkanal |

Die aus dem Weltmittelpunkt und den Halbausdehnungen errechneten X/Z-Grenzen müssen bis auf 0,01 cm mit dem Plan übereinstimmen. Das ist eine gewählte technische Toleranz für kleine Testmaps. Y muss mindestens die ganze Kapseltiefe an der gewählten Ebene abdecken. Eine schmale Box kann in UE trotzdem kollidieren, zählt aber nicht als voll abgedeckte, stabile Testfläche. Collision-Profile, benutzerdefinierte Filter, MoveIgnoreActors, dynamische Deaktivierung und die tatsächliche CMC-Bodenprüfung zusätzlich testen. Eine große sichtbare Plattform kann neben der gewählten Box weitere unsichtbare Kollision besitzen.

## Vom Geometriefehler zum Gegnerproblem

Für Abschnitt D der Prüfbrücke die zulässige Position nach Landung festlegen. Bei zu frühen Treffern zuerst die tatsächlich gebaute Auflage prüfen, dann den Zeitpunkt der Kontrolle und schließlich den Warnbeginn. Wenn ein Rückweg in encounter-routes als einziger Kandidat überlebt, die rückwärtige Wand und den realen Bremsweg gezielt nachmessen. Ein Verschieben dieser Wand kann den Rückweg schließen, auch wenn der vorwärts gerichtete Layoutpfad weiterhin gültig ist. Erneut aufzeichnen, wenn sich die Kapsel durch eine Fähigkeit verändert.

Der Vergleich umfasst die in platforms und blockers angegebenen Körper. Gefahren, bewegte Basen, einseitige Plattformen, gedrehte Flächen, komplexe Mesh-Kollision und nicht übergebene Komponenten bleiben außerhalb der Messung. Insbesondere findet die Funktion keine unbekannten Hindernisse, die niemand in das Array gelegt hat. Darum jeweils eine Kontrollfahrt mit sichtbaren Kollisionsformen und tatsächlichen Sweeps vorsehen.

| ID | Kontrollversuch | Erwartung |
|---|---|---|
| BX01 | Eine Brückenkante in einer Testkopie verschieben | Betroffene ID und falsche Kante gemeldet |
| BX02 | Mit unverändertem Mesh die Blockantwort einer Seite ändern | Ablehnung trotz identischem Bild |
| BX03 | Kapselprofil wechseln | Falsche Größe oder Profilkennung gemeldet |
| BX04 | Box aus dem Array entfernen | Fehlende Soll-ID gemeldet |
| BX05 | Box drehen oder beweglich machen | Eigener Engine-Fall erforderlich |
| BX06 | Y-Abdeckung verkleinern | Unzureichende Tiefe gemeldet |
| BX07 | Zusätzlich verborgene ungeprüfte Wand einbauen | Grenze des Inventars demonstrieren, Wand mit Kontrollfahrt erkennen |
| BX08 | PIE und packaged Development vergleichen | Unterschiede der echten Karte und des Startzustands dokumentiert |
