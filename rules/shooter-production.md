# Side-Shooter-Produktionsregeln (SP01–SP24)
Ergänzt E-, F- und S-Regeln. Stand v0.4.0. Die ausführliche Forschung steht in research/sidescroller-encounters.md. Technische Umsetzung engine/ue59-gameplay.md, engine/ue59-production.md. Priorität: Projektvertrag und eigener Spielkern, kein Originalspiel nachbauen.

| ID | Verbindlicher Standard | Nachweis |
|---|---|---|
| SP01 | Vor Layout reale Bewegungsmaße bestimmen; Sprunghülle nach Höhe, Start/Landung, FPS und Modus. Theoretische Ballistik nur Plausibilität. | Messparcours, konservative Hülle mit Sicherheitsreserve |
| SP02 | Lernfolge pro Stage: sicher vorstellen, variieren, kombinieren, Erholung; kein ungelehrtes Pflichtproblem. | deklarierte Lern-/Routenmatrix und Erstspieler |
| SP03 | Eine Basisroute mit leeren Spezialressourcen, transparenten Einbahnstellen und erreichbaren Rückwegen. | Zustandsgraph + echte Geometrie |
| SP04 | Encounter-Zellen sind Design-/Spawn-Einheiten, keine fixen Screens; durchgängiges Follow-Scrolling. | Hin-/Rücklauf, Exit-/Arena-Vertrag |
| SP05 | Gegnerrolle solo verständlich; Kombination erst nach Solo-Freigabe. | Rolle/Frage/Antwort, Telegraph, sichere Basisreaktion |
| SP06 | Bedrohungsbudget nach gleichzeitiger Forderung, nicht bloßer Actor-Zahl. Wellen nachvollziehbar und reversibel/resetbar. | Warn-/Aktivintervalle, sichere Reaktionsroute |
| SP07 | Vorschau aus relativer Geschwindigkeit, Reaktionszeit, Ausweichdistanz und Nachlauf; sichtbar bevor Gefahr irreversibel. | echte Messung pro Viewport und Bewegungsprofil |
| SP08 | Planare Bewegung, Kollisionshülle und Präsentation getrennt; Root Motion nur mit Vertrag. | Boden/Decke, Knockback/Teleport, Y-Toleranz |
| SP09 | One-way und bewegte Plattformen nur mit korrekter relativer Bewegung, Drop-through- und Wiederaktivierungsregel. | Grenzfälle, sichere Landung, kein globaler Collision-Off |
| SP10 | Input Actions und Attack State als einzige Feuerautorität; auf Abbruch und Fokusverlust reagieren. | gleichzeitiger Input, Press/Hold, Cancel/Pause/Reset |
| SP11 | Cooldown in Sekunden, definierter Hitch-Policy und aktives Projektil-Limit; niemals Feuersalven pro Frame. | 30/60/120 FPS, Hitch, Limit-Ablehnung |
| SP12 | Projektile haben Collision Root, Sweep/Trace, Ebene, TTL/Range, Besitzer; Renderobjekt allein ist kein Hit. | dünne Wand, Startüberlappung, Team, Lifetime |
| SP13 | Kollisionsprofile beider Seiten bewusst prüfen; Kontakt, Hurtbox, World, Pickup und Dekoration getrennt. | Paarmatrix und doppelte Eventquellen |
| SP14 | Damage-Ereignis-ID, Ziel-ID und Epoch, genau einmalige Verarbeitung; HP- und Todesgrenzen. | Mehrfachcallback, i-frames, Pierce, alter Attempt |
| SP15 | Attack FSM mit Telegraph, Active, Recovery und gezieltem Abort. VFX/Notify nicht einzige Autorität. | unterbrochene Attacke, Timer/State in legalem Zustand |
| SP16 | Aktor-/Attack-Lebenszyklus über Spawn, Stream, Reset und Pool eindeutig; alte Callbacks verwerfen. | Randpendeln, Epoch, Cleanup, Recycling (falls genutzt) |
| SP17 | Arena Clear Condition auf erwarteten Gegner-IDs; Ausgang, Sieg, Tod und Reset unabhängig von Kamera/Animationsende. | Boss/Exit, Tod und neuer Attempt ohne Softlock |
| SP18 | Reward Ledger, Fortschritt, Restore-Policy und Save-Version; keine Live-Pointer/ungeordneten Saves. | idempotentes Unlock, Load/Restart, Fehlermeldung |
| SP19 | Data Assets + Validator für Grenzen, ID, Pflichtreferenz; echte Editor-Assets nur über tatsächliche UE-Werkzeuge ändern. | registrierte Regel-Ausführung, Cook/Referenzaudit |
| SP20 | Pixel-Look nur nach stabiler Graybox, optional Orthografie; Gameplay unverändert, scharfe UI. | A/B bei mehreren Viewports, Kollision gleich |
| SP21 | Effekte, Kamera/Parallax, Audio/Animation zeigen Trefferzustand lesbar; optional abschaltbar. | Gefahr sichtbar, reduziertes FX-Preset gleiches Gameplay |
| SP22 | Erst profilieren (Game/Render/GPU, P95/P99, Hitch), dann Streaming/Pooling/Renderer optimieren. | packaged Zielhardware, dokumentiertes Lastszenario |
| SP23 | Lokale UE-Version, echtes Projekt, Build-Target und Testreport verifizieren; 0 Tests ist kein PASS. | G0, Data Validation/Automation, Cook + Standalone |
| SP24 | Erst komplette Original-Graybox mit einem Boss und Freigabe G1–G5, dann acht Stages. | echte Gate-Nachweise und offene Punkte; kein Massenbau |

**Arbeitsreihenfolge:** G0 Zugriff → G1 Bewegung/Kamera → G2 Kampf → G3 Stage/Boss/Save → G4 Pixeloptik → G5 packaged Test → G6 Ausbau. Jeder Abschnitt enthält mehrere zusammenhängende Änderungen. Nicht jeden Mechanikentwurf in eine Pflichtfunktion verwandeln. Kein automatischer Toolchain-Umbau. Synthetische Zahlen aus examples/neutral-shooter-stage.json sind ausschließlich Testfixtures, keine empfohlenen Produktionswerte.

Prüfkommandos: python scripts/validate.py; python scripts/check_progression.py --self-test; python scripts/check_camera_contract.py --self-test; python scripts/check_shooter_contract.py --self-test; python scripts/check_shooter_contract.py --stage examples/neutral-shooter-stage.json. Kein Python-Check bestätigt tatsächliche Engine-Kollision, Spielspaß, Renderqualität oder FPS.
