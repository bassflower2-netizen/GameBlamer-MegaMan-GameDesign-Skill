# Bewegungs-Labor: echte Messung vor Levelbau (UE 5.9)

## Warum
Sprung, Anlauf und Bremsen sind die Grundlage aller späteren Plattformen, Gegnerfenster und Kameraränder. Nicht anhand einer GIF-Vorschau oder einer einzelnen Maximaldistanz freigeben. Dieses Labor ergänzt M01–M08 und SC01–SC16; es ist **kein Originalspiel-Physikdatensatz**. Alle Zahlen der neutralen Beispiele sind erfunden. Apex- und Distanzformeln in ue59-runtime-recipes.md dienen ausschließlich als Anfangsschätzung.

## Messaufbau
- Eigene Testmap, flacher Boden, ebene Kollision, keine Gegner, Projektil- oder Kamerabewegung als physische Kraft. Bodenhöhe anhand des gleichen Capsule-Bezugspunktes messen, nicht Fuß-Bone einer Animationspose. Planarer X/Z-Vertrag. Welt-Einheiten cm, Geschwindigkeit cm/s, Zeit s.
- Einen definierten Spawn, keine Root Motion im Basislauf, ein festes Movement- und Input-Profil, definierte Startausrichtung, normierte Achsenintention, bekannte Taste-/Hold-Dauer. Vor jedem Durchlauf resetten, ruhenden Start und Aufwärmen dokumentieren. Keine Änderung der Tuningparameter zwischen den Framerate-Durchläufen.
- CMC für Basisbewegung, Capsule als Bewegungs-Collision, Mesh/Art vom physikalischen Körper trennen (P100, P101). CMC- und UE-Version in Buildreport erfassen. Für variable Sprunghöhe den dokumentierten Zusammenhang von JumpMaxHoldTime und StopJumping beachten (P54/P55). Bei eigener Cutoff-Kurve nicht zusätzlich unkontrolliert JumpHold anwenden.
- Teste Ziel-Renderprofile 30/60/120 fps und zusätzlich absichtliche Hitches; echte Framerate und Tick-Abstände separat aufnehmen. Ein Framerate-Limit allein beweist keine tatsächliche Rate. Benutze Release/Cancel, Pause, Input-Kontextwechsel, Controller und Tastatur; testbare Action-Injection (P62) ist kein Hardware-Test.
- Instrumentierung: pro unpausiertem Game-Update exakt eine Zeile nach Bewegungsupdate, GameTime monoton, x/y/z der Collision-Capsule, vx, tatsächlicher Grounded-Zustand, Ereignisse dieser Probe. Für exaktere Latenzen zusätzlich eigene monotone RealTime-Stamps an Hardware-, Action- und Konsumgrenzen dokumentieren. Die Trace-Schnellanleitung und Entwicklermakros (P102/P103) zeigen Bookmarks; nur Zustandswechsel markieren, nicht jedes Sample als Bookmark.
- Für lokale Instrumentierung ist JSON/CSV plus strukturierter Automation-Test hinreichend. Aufwendige Trace-Anbindung erst bei Bedarf. Keine sensiblen Input-Aufzeichnungen oder beliebige Dateien aus einem Nutzerverzeichnis veröffentlichen.

## Messgrößen
| Wert | Definition | Nutzung |
|---|---|---|
| Action→Takeoff | erste erfasste Probe mit echtem Übergang in Luft minus Action-Press-Probe | Input-/Stateverzögerung, keine Hardware-Photon-Latenz |
| Sampled Apex | höchster abgetasteter Capsule-Z relativ zum letzten Grounded-Sample vor Takeoff | kurze/lange Sprunghülle; Abtastfehler beachten |
| Flight Time | erster Land-Kontakt-Grounded-Sample minus Takeoff-Sample | Fenster und gemeinsame X/Z-Hülle |
| Travel | absoluter X-Weg vom letzten Grounded-Sample bis Landung | erreichbarer Korridor unter Testbedingungen |
| Action→Motion | erste Probe mit |vx| > dokumentierter Ruhe-Schwelle minus Press | Reaktionsindikator |
| Peak Speed | maximaler gemessener Betrag vx während Run-Hold | Tuning-Normalisierung |
| Stop Time | vom Release bis Beginn der durchgehend ruhigen Endphase | Bremsgefühl |
| Stop Travel | größte absolute X-Abweichung ab Release bis zum Stopp | maximale Überschwingweite, nicht nur Netto-Endpunkt |
| Plane Error | max |y - gameplay_y| aller Proben | Seitenebenen-Vertrag |

Feine Ereigniszeiten liegen bei einer Frame-Probe nur näherungsweise vor; bei 30 fps ist ein Sample rund 33 ms. Zeitvergleiche benötigen vorher festgelegte Toleranzen. Eine langsame Bewegung unter der Stop-Schwelle kann trotzdem driften; explizit Restdrift und Bewegungskollision in weiteren Abnahmefällen überprüfen.

## Exportvertrag
scripts/check_motion_trace.py prüft einen JSON-Trace gegen eine **vor Messung festgelegte Policy**. Neutraler Trace: examples/neutral-motion-trace.json; neutrale Limits: examples/neutral-motion-policy.json. Nicht die synthetischen Zahlen als Projektvorgaben übernehmen.

Trace-Wurzel: schema=1, source=ue_capture oder synthetic, build_id, capture_id, engine_version, map, clock=unpaused_game_seconds, input_origin=injected_action/physical_action/synthetic, runs. Jeder Run: id, profile, scenario (jump_short, jump_hold, run_stop), rate (angefordertes FPS-Profil als positive Ganzzahl), samples. Jede Probe: t,x,y,z,vx,grounded,events; Events press und release genau einmal, für Sprung zusätzlich takeoff und land. Ereignis in dieselbe Probe wie beobachteter Zustandswechsel; keine manuell konstruierten Zeilen aus Sollwerten. Stehender Basis-Sample und End-Sample nötig. Ein Sprung landet auf dem gleichen Testboden, sonst anderer Versuch. Keine Pause in diesem Trace; Pause separat im Engine-Test. Bei mehreren Eingaben, Landings oder Sonderzuständen getrennte Capture-Fälle verwenden.

Policy: Profil, mindestens zwei Rates, Mindestwiederholungen, Zeitlücken-Obergrenze, planare Toleranz, Ruhegeschwindigkeit/-dauer, Bodenhöhentoleranz, Limits je Szenario, Vergleich von Median-Spreads je Rate, minimale Differenz langer/kurzer Sprung. Limits werden für **jeden Einzelrun** geprüft; Medianvergleiche ersetzen keine Einzelgrenzen. Nicht nach schlechtem Trace toleranter machen ohne erklärten Designentscheid und neue Baseline. Beispiel:
    python scripts/check_motion_trace.py --self-test
    python scripts/check_motion_trace.py --trace examples/neutral-motion-trace.json --policy examples/neutral-motion-policy.json
    python scripts/check_motion_trace.py --trace PATH_TO_CAPTURE.json --policy PATH_TO_PROJECT_POLICY.json --require-ue

Der letzte Schalter prüft deklarierte Herkunft und Version, **nicht** die Echtheit des Trace. Der Report enthält provenance_verified=false. Zu echter Freigabe müssen Testlauf, Git-/Build-ID, Map, relevante Logs, FPS-Messung, Hardware/Action-Injection und Abnahmecase unabhängig identifiziert werden. Keine erfundenen Daten nachtragen. Trace-Tool ist kein Simulator, erkennt keine fremde versteckte Kollision, überprüft kein Spielerlebnis.

## Fehlersuche nach Symptom
- Schwammiger Richtungswechsel: zuerst Input-Intent und State prüfen, dann CMC Beschleunigung/Reibung/Braking getrennt verändern. Videoaufnahme plus Stop-Travel. Drehe ArtRoot, nicht den gesamten Capsule-/Kamera-Root.
- Schuss stoppt Sprung: Input-/Montage-/Movement-State-Kopplung isolieren; Gameplay- und Animationszustand nicht gegenseitig blockieren, sofern beabsichtigte Mechanik nicht explizit anderes regelt.
- Uneinheitlicher Apex: JumpHold/Release, Kollision, Moving Base, TimeStep, Clock, Root Motion, Velocity beim Verlassen des Bodens prüfen; keine DeltaTime-Fixierung ohne Untersuchung.
- Doppeltrigger an Plattformkante: Grounded-Epoch und verbrauchte Jump-Press-ID prüfen. Coyote nicht nach bereits ausgeführtem Sprung erneut erlauben. Pending-Jump bei Death/Reset/UI invalidieren.
- Landeschwierigkeit: kombinierte X/Z-Hülle mit tatsächlicher Capsule, Startfamilien (still, Anlauf, Gegenrichtung), verschieden hohe Plattformen, Mindestlandebreite und Kameravorlauf bestimmen. Nie das Maximum horizontal und vertikal unabhängig als Levelmaß verwenden.

## Abfolge für Glimmer
(1) Bestehende CMC/Movement-Implementierung auditieren; keine Totalmigration nur aufgrund der Anleitung. (2) Graybox-Szenarien anlegen. (3) Projekt-Policy vor Messung versionieren. (4) Testtrace erfassen und numerisch prüfen. (5) Kurze/lange Sprünge, Stop, Richtungswechsel, bewegte Plattform, Kante und Pause manuell prüfen. (6) Erst dann Plattformmetrik und Kamera festlegen. Mechanikänderungen lösen dieselben Regressionen aus.

| ID | Engine-/Hardware-Abnahme (nicht in der synthetischen Suite ausgeführt) |
|---|---|
| ML01 | Stand, definierter Anlauf und Bremsprofil je Rate; Trace- und Videobeleg |
| ML02 | kurzer und gehaltener Sprung, Release vor Landung, wiederholbare Apex/Travel-Messung |
| ML03 | Framerateprofile, gemessene Sample-Abstände, Wiederholung; separat Stör-/Hitch-Test |
| ML04 | Richtungsumkehr am Boden und in Luft; Überlaufdistanz und Inputrichtung |
| ML05 | Kante, Coyote, Buffer, bereits verbrauchter Sprung, mehrere Press-/Release-Ereignisse |
| ML06 | kombinierte Lücke+Höhe+Landefläche für mehrere Startzustände, Wand/Decke |
| ML07 | One-way und bewegte Plattform: Bewegung der Base, Kollision und Abstieg |
| ML08 | Treffer, Pause/Resume, Fokusverlust, Respawn, Device-Wechsel; keine gespeicherten alten Aktionen |
