# UE 5.9 – Levelproduktion von der Spielfrage bis zur überprüften Map

Status: eigene Produktionsarchitektur, technische Referenzen P89–P92. Kein vorgegebener Capcom-Level, kein ausgeführter UE-Projektbau. G0–G6, SP-Regeln und die Runtime-Rezepte gelten weiterhin. Die Methode ergänzt die elf titelgenauen Entscheidungslabore. Die erste funktionsfähige eigene Stage und ein Boss sind Lieferziel, nicht acht unfertige Kulissen.

## A. Architektur: eine Datenautorität je Bedeutung
| Schicht | Daten/Artefakte | Verantwortung |
|---|---|---|
| Designvertrag | StageId, Skill-Vertrag, Lernfrage, abstrakter Beat-Graph, Akzeptanzkriterien | Was wird gelernt, welches Ziel ist Pflicht? |
| Tuning | eigenes UPrimaryDataAsset oder typisierte DataTable, Balanceparameter/IDs/Einheiten | Zahlen ändern ohne Map- oder Code-Kopien; eine Quelle pro Parameter |
| UE-Map | echtes .umap mit kollidierbaren Teilen, Checkpoints, Kamera-Bounds, Spawn-/Encounter-Actors und Bossarena | tatsächlich räumlich spielbarer Aufbau |
| Runtime | StageController, Encounter, Spawn, Camera, Boss/Reward, PersistentState | konsistente Zustände und deterministischer Reset |
| Nachweise | Testreport, Kalibrierlogs, Screenshots, manuelle Messung, commitgebundene Evidenz | kein Ersatz durch Dokumentation oder Konzeptkunst |

DataTables (P90) erlauben strukturierten Datenimport; RowStruct mit FName/Enums/SoftClass-/SoftObjectPtr passend zur installierten Version entwerfen. Dieselbe Spawn-Position nicht zugleich in frei editierbarer Map und CSV duplizieren. Entscheide z. B. Map für Positionen, Data Asset für Spawn-Konfiguration und stabile ActorId für Verbindung. Wenn ein Generator die Map aus Daten erzeugt, deklarieren welche Objekte generiert und welche handgepflegt sind. Generator wiederholbar und diffbar, nicht jede Ausführung alle Maps zerstören.

Beispiel-Namenskonvention: DA_Stage_<Id>, DT_EnemyTuning, L_<StageId>, BP_EncounterAnchor, BP_Checkpoint, BP_CameraZone. Namen können an Projektstandard angepasst werden. Stabile IDs leben in Daten, nicht Label, transientem Objektpfad oder automatisch erzeugtem Index. Jede ID pro Stage eindeutig. Default-/Map-GameMode, PlayerStart, Navigation nicht für reine X/Z-Schiene voraussetzen. Editor Utility Widget (P91) ist Beta und ausschließlich ein optionelles Editorwerkzeug, kein Shipping-Dependency.

## B. Erste Stage: abstrakte Dramaturgie statt nachgebauter Levelkarten
Skizziere einen eigenständigen Beat-Graph ohne importierte Spiellayouts:
- Ankunft: sichtbare Richtung, Controller-Hinweise nur bei Bedarf, sichere Möglichkeit Springen/Schießen zu prüfen.
- Einzelne Lernfrage: eine bisher neue Bewegungs-/Kampfregel an einem sicheren Ort vermitteln. Scheitern ohne langen Reset.
- Variationen: zuvor gelernte Regel in neuer Umgebung oder mit anderem Timing, immer mit Vorwarnung.
- Optionale Seitenroute mit klarer Wiederkehr: eigenes Erkundungsziel, nicht unverzichtbare Ressource.
- Kombinationsabschnitt: zwei bekannte Anforderungen, gemeinsames ThreatBudget.
- Ruhe/Checkpoint: vorhersehbare Stelle und klare Rücksetzregeln; Kamera view target weiterhin korrekt.
- Arena: kontrollierter Eintritt, Escape/Death/Reset korrekt, neuer Boss als Test der Stage-Lernfrage.
- Belohnung und Rückkehr: eindeutige Identität, Waffe/Option tatsächlich verfügbar und UI erreichbar.

Das ist eine flexibel kombinierbare Dramaturgie, keine Pflicht-Reihenfolge. Jede Beat-Zeile enthält: beatId, Ziel, erforderliche Grundfähigkeit, erlaubte Zusatzfähigkeit, Ausgangslage, sichere Standflächen, maximale Annäherungs-/Gefahrgeschwindigkeit, Telegraphtiming, Fallback/Retry, camera bounds, ActorIds, Abschlussbedingung. Bei mehreren Routen: Knoten/Edges und Pfadbeweise. Die Endkarte muss tatsächlich in der Engine existieren und in Play/Standalone startbar sein.

## C. Kalibrier-Methode: vermessene statt vermutete Räume
1. Baue eigenständige TestMap: gerade Laufbahn mit Markierungen, Treppen aus variablen Plattformbreiten und Höhen, Kante, niedrige Durchgänge, kleine bewegbare Plattform, horizontale Zielmarken, harmlose Testgegner. Kein Nachbau.
2. Messung bei den veröffentlichten Eingabe- und Framerateprofilen: RunMax, timeToStop, jump apex/air time, Landefenster für horizontalen Abstand/stufenweise erhöhte Ziele, Mindestbreite. Pro Test Startzustand, Eingabezeiten, Position/Velocity, MovementMode und OnLanded sichern.
3. Konservative erreichbare Hülle: aus real gemessenen Wiederholungen mit festem Mindeststartbereich, Sicherheitsmarge und Landeplatzbreite ableiten. Maximaler Idealsprung ist kein Designminimum. Bewegung mit Gegnerkontakt oder veränderter Plattformphase separat prüfen.
4. Überführung: Raum-Positionsdaten aus echter Map auslesen oder im Editor prüfen. Für jeden Pflichtübergang Start- und Landebereich, Kollisionshöhen, Hindernis/Decke, Vorwarnreichweite und erlaubte Zustände vergleichen. Variablen Lücke+Höhe zusammen statt einzeln prüfen. Für bewegte Plattformen zulässige Phasen und sichere Warteposition.
5. Art-Pass darf keinen Fugenrand, Pivot, invisible collider oder neue Bodenhöhe unbemerkt einführen. Nach Art-/Collision-Reimport die Kalibrierung und gefährlichen Übergänge wiederholen.

## D. Spawn-/Kamera-Zonen authoringfreundlich
Debug-Overlays direkt in Map/PIE: Game Plane Y, tatsächlich kollidierende Plattformkanten, StageBounds, Camera Center Bounds, Zielzone/Deadzone, Sichtrechteck, aktivierbare Spawn-Bereiche, First Danger Distance, Checkpoint, Encounter-IDs und Status. Preview niemals nur Actor-Origin markieren: Bounding/Collider berücksichtigen. Kamera passt dasselbe Regelwerk an Breite/Aspect an; an Levelende keine Sicherheit aus Zentrumclamp allein folgern. 
Reentry: Spawn bei Bewegung in beide Richtungen prüfen; Spawn- und Despawn-Hysterese getrennt, kein Respawn innerhalb einer sichtbaren aktiven Gefahr. Aktivierung außerhalb der sichtbaren Zone erlaubt, gefährlicher Angriff erst nach tatsächlichem Signal im Sichtfeld und Budget. Vor Arenaeintritt Kamera/Spieler/AttackScheduler explizit in Zustand überführen; bei Abort/Retry zurück. Kleine TestMap kann synchron resident bleiben; Streaming erst bei Messgrund. 
Level Instancing (P92): für sinnvolle wiederholbare Sublevels; Packed Level Actors sind Mesh-Optimierung und nicht Container für alle Spawn-/Trigger-/Checkpoint-Komponenten. Export/Warnungen prüfen. Kein pauschales World Partition/PCG für einen kompakten Side-Scroller. PCG höchstens Dekoration nach stabiler Route; deterministische Seed- und Asset-Palette; nie unkontrolliert Pflichtgeometrie generieren.

## E. Datenvalidierung vor Cook
Epic Data Validation Plugin (P89) unterstützt Editor-Regeln und Commandlet. Lokal überprüfen:
- Validator-/Editor-Modul nur im Editor-Build; Regeln ohne Runtime-Abhängigkeit, passende C++/Blueprint-API der installierten 5.9 prüfen.
- Asset-Level: Datentyp und Bereich, eigenständige Stage-/Boss-/Reward-IDs, referenzierte SoftClass und Assets; validierte SoftRefs müssen trotzdem Cook-Regel haben.
- Map-Level: PlayerStart, Hauptspielfläche, Checkpoint-IDs, Bounds und Kamera-Zonen, Spawn-Referenzen, Bossarena und Exit; keine nicht vorgesehenen externen Besitzreferenzen, keine fehlenden Komponenten.
- Import/Generator idempotent bei gleichen Daten; Assets bei Wiederholung nicht dupliziert. Vor Generator Änderungen sichern und nur explizit erreichbare Projektpfade editieren.
- Editorprüfung/Commandlet (installierte Dokumentation / Help verifizieren). Beispiel: UnrealEditor-Cmd.exe Projekt.uproject -run=DataValidation -unattended -nop4 -log; Ergebnis und Warnungen prüfen. Epic dokumentiert C++-Validierung als Standard im Commandlet; nicht annehmen, dass Blueprint-/Python-Validator ohne zusätzliche Einrichtung läuft.
- Save/Cook, Package, tatsächlicher Start und Testreports bleiben getrennte Gates. Datenvalidierung beweist keine erfolgreiche Route. 

## F. Regression und Arbeitspaket
Nach jedem zusammenhängenden Block mindestens: Git status, Diff, ungeänderte Fremdarbeit erhalten, Build, neue relevante Engine-Test-IDs, Regression der Grundmechanik, Map öffnen/ausführen (wenn Zugriff), Evidence/Checkpoint. Kein blindes globales Asset-Rename oder Migrationsskript. Erfordert ein UE-Editor-Schritt manuelle Hilfe, dokumentiere exakt den Blocker und nutze unabhängige Arbeitsbereiche (Design/Tuning/Tests) statt wiederholt dieselbe fehlgeschlagene Aktion. Bei Reparatur: jüngste funktionsfähige Ausgangsbasis und aktuellen Diff vergleichen, minimale Ursache beheben. Erst dann nächstes Feature.
