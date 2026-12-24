# Layout-Labor – vom echten Map-Bestand zum prüfbaren Raumgraph
Ziel: Probleme früh und reproduzierbar finden, bevor eine Stage mit Art-Deko, Gegnern und Boss ausgestattet wird. Keine Karte eines existierenden Spiels übernehmen. Dies ergänzt stage-authoring, motion-lab, sidescrolling und check_shooter_contract.py. Offizielle Bezüge P59 (Shape Traces), P89 (Data Validation), P108 (Simple/Complex Collision), P109/P110 (Editor-Scripting und geladener Editor-Weltbestand).

## 1. Export aus dem tatsächlichen Projekt
Beginne mit kleinen **eigenen** rechteckigen Graybox-Komponenten in X/Z und einer festen Gameplay-Y-Ebene. Editor-Export (read-only): StageID, tatsächlich geöffnetes Map-Paket, Build/Git, Pawn-Capsuleprofil, Kollisionsprofil, WorldTransform, stabile Komponenten-/Actor-ID, aktivierte Collision und Response zu Pawn, Surface-/Hazard-Typ, einfache rechteckige Spielgrenzen, beweglich oder statisch; zusätzlich Camera-/Encounter-/Checkpoint-ID. Für autorisierte Exporthilfe Editor Scripting verwenden (P109). Der alte EditorLevelLibrary API-Aufruf für Komponenten ist laut P110 deprecated und umfasst nur geladene Editorwelt; prüfe lokal tatsächliches Editor-Actor-Subsystem und API, keine erfundene 5.9-Python-Signatur. Exportieren, nicht ungefragt Assets ändern/speichern. Runtime-Trace nach echter World Initialisierung als zweite unabhängige Quelle.
- Mesh/Actor-Renderbounds sind **kein Collision-Shape-Bestand**. P108 unterscheidet simple primitive und komplexe Trimesh-Kollision. Ein sichtbarer Würfel mit deaktivierter Pawn-Collision ist keine Plattform. Für einfache Graybox-BoxCollision ihre tatsächlichen World-Space-Komponentengrenzen und Response ableiten, inklusive Transform/Scale/Rotation.
- Nur tatsächlich statische, achsenparallele rechteckige X/Z-Spielkörper, welche die ganze relevante Capsule-Tiefe an Y abdecken bzw. blockieren; Art-only/Y-Backdrop aussortieren und dokumentieren. Jede rotierte, gekrümmte, polygonale oder bewegliche Oberfläche, Leiter, One-way oder Volumenlogik geht als gesonderter Engine-Fall ins Audit. Keine Bewegungsplattform als dauerhaft am günstigsten Punkt stehend exportieren.
- Exportinventar mit UE.Map und tatsächlich geladenem/cooked World-Teil vergleichen. Grenzfälle durch Capsule/Box-Sweeps (P59) mit demselben Kollisionsprofil und Simple/Complex-Einstellung wie Pawn prüfen; nicht render-only. Bei Streaming/Spawn echte Runtime-Positionen aufnehmen. Unvollständige Map nicht als "clean" melden.
- Definierte Pfade können aus Designer-Ankerpunkten oder tatsächlichen reproduzierbaren Bewegungs-Captures abgeleitet werden. Wenn nur Designer-Zielpolylinie vorhanden: diese ist keine gemessene Sprungbahn. Echte gemessene Hülle aus motion-lab und zusätzlichen Höhen-/Startfamilienversuchen übertragen. Veränderte CMC-Profile, Gravity oder Capsule erfordern neue Hülle.

## 2. Levelbausteine und Sprungfamilien
Statisches rechteckiges Basisset: sichere Startplattform, eindeutig sichtbare Zielfläche, kleine Folge von Laufen/Springen, eine Kreuzungsentscheidung, Erholung, Checkpoint vor Kombination, Bosszone. Geometrie und Lernziele unabhängig festhalten.
| Kategorie | Vorbereitung | Engine-Gegenprobe |
|---|---|---|
| Anlauf | definiertes Anker-/Takeoff-Paar, Richtung und sichere Mindestdistanz | reale Ausgangsgeschwindigkeit und mögliche Richtungsumkehr |
| Absprung | sichere Kantenbreite, genügend Freiraum im X/Z, definierter Input-Hold | Coyote-/Buffer-Policy mit mehreren Startzuständen |
| Flug | gemeinsame X/Z-Hülle, Headroom, sichtbare gepufferte Landefläche | tatsächlicher Capsule-Sweep der Bewegungsbahn, Endposition, Decke |
| Landung | sichere Capsule-Auflage plus seitliche Margin, Stoppdistanz beachten | kurze/lange Sprünge, Overshoot, bewegte Gefahr, Retry |
| Run / Übergang | kontinuierliche tragende Oberfläche, keine unerkannte Kante | StepHeight, Bodenmaterial und Kollision; separate Slope-Fälle |
| Checkpoint | Spawnboden, X/Z-/Y-Kapsel-Freiheit, keine Hazard in Respawn-Puffer | echte Spawn-Sweep/Floor/Camera/Enemy-Abstände |
| Nebenpfad | erreichbare Rückkehr oder bewusst dokumentiertes Ende | Base-Reachability mit leerer optionaler Ressource |

Der numerische Layout-Checker misst **Takeoff-zu-Landing-Ankerdistanz**, nicht nur freie Kantenlücke; benötigt hierfür konservativ kalibrierte Projekt-Bands für denselben Startzustand und gleiche Runup-/Stop-Policy. Bei mehreren passenden Rise/Drop-Bands wird die engere Grenze genommen. Getrennte Höchstwerte für X und Z nicht kombinieren. Die Hülle beweist keine garantierte Landung und beinhaltet keine Gegner. Bei laufendem Gegner oder Moving Base die kombinierte Hülle separat erfassen. Für reale Pflichtpfade solide Sicherheitsmarge und Spieltestergebnisse ergänzen.

## 3. Begrenztes geometrisches Screening
scripts/check_layout.py prüft einen Basis-Raumgraphen aus platzierten statischen Rechtecken und **expliziten** gerichteten Kandidaten-Polylinien (keine automatische Routensuche und keine Physik-Integration). Für Capsule wird konservativ ein achsenparalleles X/Z-Rechteck vom Fuß bis Höhe mit Radius+horizontaler Margin verwendet. Minkowski-Erweiterung blockender Rechtecke plus kontinuierlicher Segment/Innenraum-Test erkennt z. B. eine schmale Blockade zwischen weit auseinanderliegenden Samples. Exakte Tangentialberührung der erweiterten festen Grenzen ist zulässig; Hazard erhält zusätzliche positive Margin. Überapproximation kann falsche Blockierung melden, tatsächliche Capsule/Sweep ist Autorität. Kein Test der Collision-Responses selbst.
- Eine Plattform definiert einen sicheren Anker auf ihrer Oberseite. Link startet und endet genau auf zugehörigen Ankern, mit definierter Takeoff-Probe. Einseitige Pfade gelten nur in deklarierter Richtung; Rücksprung ist eigenständiger Link. Alle deklarierten Plattformen sind in diesem vereinfachten Base-Raumgraphen erreichbar und alle von Start vor Ziel erreichbaren Pfade führen (evtl. über Rückkehr) zum Ziel. Ein bewusst nur per optionalem Tool erreichbarer Raum gehört in einen separaten erweiterten Graphen, nicht als fälschlich grün markierter Basisraum.
- Nur gleich hohe, lückenlos verbundene Walk-Oberflächen und statische Jump-Kandidaten. MaxStep ist im Checker ausdrücklich 0. Für vertikale, bewegliche oder alternative Movement-Mechanik gesonderte Aufnahme und Engine-Prüfung. Kein automatischer Fall- oder Walljump-Simulator. 
- Blockers/Hazards und Plattformkörper sind echte Rechtecke laut Export (nicht bloße Renderbounds). Die Checkpoint-Kapsel muss innerhalb horizontal begrenzter sicherer Auflage liegen und frei von geometrischem Blocker sein. Gegner-/Projektile-/Checkpoint-Viewport sind nicht modelliert, zusätzlicher UnsafeSpawn-Test bleibt nötig.
- Der Checker testet Kandidatenweg geometrisch, Runup, gemeinsame kalibrierte Distanz/Delta-Z-Bands und Graph. Er testet **nicht**, ob eine konkrete physikalische Trajektorie der Linie folgt, ob Headroom für echte Kurven passt oder ob eine Stage menschlich fair, visuell erreichbar oder fertig ist.

### Export-Datenvertrag
examples/neutral-layout.json ist ausschließlich eine erfundene Mini-Fixture. Wurzel schema=1, source=synthetic/project_export, build_id, map, profile, unit=cm, plane_y, bounds, policy, platforms, blockers, hazards, checkpoints, start, goal, links.
- Rechtecke [xmin,xmax,zmin,zmax] in World cm; id, actor (stabile Component-Referenz). Bei Plattform anchor (x auf oberem z), required.
- Policy: Radius, Körperhöhe, horizontal_margin, hazard_margin, max_step=0, min_runup, bands {min_dz,max_dz,max_dx}. Die Werte aus vorab festgelegtem, real vermessenem Movement-Profil ableiten, nicht Fixture kopieren.
- Checkpoint {id,platform,x}; Link {id,from,to,kind,path,takeoff_index} bei Jump, Walk ohne Takeoff. Path aus [x,z] Fußpositionen. Grounded-Start/Ende explizit messen. Keine implizite Skalierung von UE-Einheiten oder Kamera-Pixeln.
- Der Provenienzschalter --require-export prüft nur das deklarierte Label. Der Report enthält physics_verified=false und provenance_verified=false. Echte Map-Identität, Vollständigkeit des Exports, reale Movement-/Kollisions- und Sichtprüfung separat.

    python scripts/check_layout.py --self-test
    python scripts/check_layout.py --layout examples/neutral-layout.json

## 4. Prüfablauf vor Art- und Gegnersetzung
(1) korrekte Map und Collision-Typen inventarisieren, (2) Motion-Hülle pro Profil messen, (3) Start-, Landungs-, Takeoff- und Checkpoint-Anker festlegen, (4) lokale räumliche Screening-Fixture aus Export erzeugen, (5) Fehler beheben oder gesonderten Mechanik-Test dokumentieren, (6) echte Stage via Controller/Keyboard und automatischem Functional Test durchspielen, (7) Camera-Reaktionsvorschau und Gegnerwarnungen hinzufügen, (8) nach Art-/Collision-Änderung Re-Export und erneute Messung. Keine massive Deko, bis die Slate/Graybox-Grundrouten stabil sind. Bei Format- und Kamerawechsel die physische Hülle konstant, die sichtbare Vorschau separat testen.

| ID | Echte Projektabnahme |
|---|---|
| LY01 | Map-/Konfigurations-/Export-Identität; keine Render-Mesh-Falschplattform, geladenen Worldbestand kontrollieren |
| LY02 | repräsentative Kombination aus Absprung, Zielhöhe, Landebreite und Stop bei mehreren Startzuständen |
| LY03 | schmale Wand/Decke, realer Capsule-Sweep, Kollision bei höherem Tempo und Hitch |
| LY04 | Spawn/Checkpoint mit vollständiger Capsule, tatsächlichem Floor, gegnerfreier Startphase, Kamera |
| LY05 | Vorwärts- und Rückkehrpfade, Nebenroute, kein unerkannter Dead End bei leerer Sonderenergie |
| LY06 | One-way, bewegende Plattform und Slopes als eigene Fälle statt statischer Box-Näherung |
| LY07 | echte Vorwarnsicht in verschiedenen Viewports/Framerates und mit Art-Layern |
| LY08 | Test-/Produktionsmap nach Cook starten, Kollisions- und Component-Inventar vergleichen |
