# GameBlamer-MegaMan-GameDesign-Skill

Version **0.29.0** · Forschungsgrundlage für Dennis / GameBlamer und lokale KI-Agenten (Qwen via LM Studio / Glimmer in Bionic).

Ziel: die Designentscheidungen der gesamten Mega-Man-/Rockman-Familie systematisch erforschen und überprüfbare Prinzipien für ein eigenes, visuell und inhaltlich eigenständiges Action-Spiel gewinnen. Keine Kopie und kein offizielles Capcom-Projekt.

## Start
- Agent: [SKILL.md](SKILL.md) zuerst lesen.
- Recherche: [Katalog](research/catalog.tsv), [Methodik](research/methodology.md), [Quellen](research/sources.md).
- Qwen: [Agent-Vertrag und Ladeplan](exports/qwen-lm-studio.md).
- UE5: [Implementierungsleitfaden](engine/unreal-engine-5.md).
- Komplett prüfen: `python scripts/run_skill_checks.py`; Struktur allein: `python scripts/validate.py`; Modulauswahl z. B. `python scripts/select_context.py classic movement boss qa`.

## Stand
Aktuell v0.29.0: alle elf Classic-Hauptspiele vertieft; 385 synthetische Selbsttests in einundzwanzig Prüfsuiten plus Kontextselektor, Struktur-/Datenprüfungen und Engine-/Hardware-Abnahmeprotokolle. Keine realen Engine- oder Modellläufe. 211 katalogisierte Quellenzeilen (Hersteller, Entwicklerberichte, Sekundärquellen und technische Dokumentation); nicht alle Volltexte gelesen.

Historischer Meilenstein v0.4.0 behält alle elf Classic-Analysen und ergänzt vertiefte Side-Shooter-Produktionsforschung, 24 neue Produktionsregeln, 24 UE5.9-Abnahmefälle, ein neutrales Stage-Datenmodell, 23 synthetische Shooter-Selbsttests sowie getrennte technische Handbücher. Katalog: 124 Einträge, 11 researched, 35 preliminary, 78 queued, 0 verified. Kein eigener Spieltest und keine empirischen Physikmessungen. Katalog und regionale Fassungen noch nicht vollständig abgeglichen. Arbeitsstand pro Titel: queued (inventarisiert), preliminary (qualitative Ersthypothese), researched (vertiefte dokumentengestützte Analyse ohne empirische Spielmessung), verified (quellengeprüft mit eigener Analyse und ausgeführtem Prüfprotokoll).

## Kleine Kontextpakete ab v0.29.0

Die [Modulübersicht](exports/module-index.md) enthält die vollständige Zuordnung der Themen und Abnahmeregeln. Die kompakte SKILL.md bleibt in jedem Teil erhalten.

    python scripts/prepare_context.py prototype --plan
    python scripts/prepare_context.py prototype --part 1
    python scripts/prepare_context.py prototype --part 2

Den ausgegebenen Plan für die tatsächliche Zahl der Teile verwenden. Die Auswahl und --max-chars bei allen Aufrufen gleich lassen. Die Voreinstellung beträgt 32.000 Zeichen pro Teil. Das Tokenlimit hängt vom Modell ab. Bei kleinem Kontext nach jedem Teil Entscheidungen, offene Aufgaben und die nächsten Pflichtfälle sichern. Vor der endgültigen Bewertung alle zum Auftrag gehörenden Teile berücksichtigen. Themenmodule bleiben intakt, das vollständige Quellenregister wird an Abschnittsgrenzen geteilt. Wenn selbst ein einzelnes Modul zu groß ist, meldet das Werkzeug die Grenze.

## Praktischer Einstieg für Glimmer

| Aufgabe | Modul | Ergebnis |
|---|---|---|
| Eine spielbare Strecke planen | [encounter-workshop](research/classic/encounter-workshop.md) | Eigene Prüfbrücke und Alternativen für Gegnerplatzierung |
| Geplante und gebaute Flächen vergleichen | [stage-box-probe](engine/ue59-stage-box-probe.md) | UE-C++-Vorlage und Vergleich von Boxen und Spielerkapsel |
| Einen Gegner implementieren | [enemy-implementation](engine/ue59-enemy-implementation.md) | Portabler C++17-Kern und Ablauf für Blueprints |
| Mehrere Gefahren kombinieren | [encounter-routes](engine/ue59-encounter-routes.md) | Überlebende Bewegungspfade und widersprüchliche Gegnerpaare |

Pro Arbeitsblock ein Modul laden. Die beiden C++17-Tests sind eigene CI-Schritte mit 45 und 47 Assertions zusätzlich zu den Python-Tests. Für die UE-Vorlage stehen Kompilierung und Spielprobe im Zielprojekt aus.

## Von der Prüfbrücke zum Boss

| Schritt | Selektor | Prüfung im Skillordner |
|---|---|---|
| Absprung vom Anleger kalibrieren | [moving-platforms](engine/ue59-ferry.md) | python scripts/check_ferry.py --ferry examples/neutral-ferry.json |
| Warnung im Spielbild kontrollieren | [cue-visibility](engine/ue59-cue-visibility.md) | python scripts/check_cue.py --cue examples/neutral-cue.json |
| Bossentscheidungen erproben | [boss-decisions](engine/ue59-boss-decisions.md) | python scripts/check_boss.py --boss examples/neutral-boss.json |

Arbeitsfolge für Glimmer ab v0.25.0. Erst die stationäre Strecke prüfen. Bei der Fähre ein Absprungfenster und zwei Randversuche auswählen. Den Gegner nach der Landung einzeln zuschalten. Eine echte Aufnahme der Warnung auswerten. Zuletzt die Bossvariante aus Grundwaffe, sichtbarer Warnung und sicherer Endposition ableiten. Die drei Beispiele prüfen unabhängige Modellannahmen. Für die kombinierte Plattformprobe ab v0.26.0 crossing-lab wählen. Der Bossgraph bleibt eine eigene Prüfung.

## Prüfbrücke im Browser (v0.27.0)

[Pruefbruecke.html](examples/Pruefbruecke.html) aus dem Skillordner lokal öffnen. In der GitHub-Dateiansicht zuerst die Rohdatei herunterladen. Die Seite arbeitet offline. Wähle einen Absprung und verwende den Zeitregler oder die Messpunkte. Die Zeitwerte stammen aus der gemeinsamen Modellprüfung.

Für eine veränderte Testkopie im Skillordner ausführen

    python scripts/crossing_report.py --model examples/neutral-crossing.json --out MeineProbe.html

Der Generator verlangt einen neuen Dateinamen. python scripts/crossing_report.py --check-demo prüft die gespeicherte Demo gegen Vorlage und Modell. python scripts/test_crossing_page.py prüft die Bedienung separat in einem installierten Chrome. Dieser Browserschritt gehört zum GitHub-Workflow. Die Seite illustriert die nominelle Bahn und die modellierte Scannerwirkung. Sie enthält keine UE-Aufnahme.

## Gemeinsamer Levelversuch (v0.26.0)
[crossing-lab](engine/ue59-crossing.md) · Prüfbrücke mit einer Uhr für Warnung, Eingabe, Flugbahn und Deck. check_crossing.py und CX01–CX08.

## Gegner bei Rückkehr (v0.28.0)
[enemy-return](engine/ue59-enemy-return.md) · C++17-Beispiel EncounterSlot, Blueprint-Ablauf und RS01–RS08 für Rücklauf, alte Ladeantworten und Neustart.

## Acht-Stage-Portfolio (v0.18.0)
- [Portfolio-Werkzeug](rules/stage-portfolio.md): acht hypothetische originelle Raum-/Boss-Fragen und acht mögliche Reward-Verben, Lernbogen, Rollenmatrix, PF01–PF10, Boss-Formular.
- Selektor stage-portfolio; Entwurfsbeispiele sind freiwillig, keine bestehenden Projektinhalte ersetzen. Keine realen Stage-/Bosstests.

## Playtest Lab (v0.17.0)
- [Spielanalyse und Iteration](research/playtest-iteration.md): Beobachtung, relative Fehler-/Waffennutzungsraten, Testkohorten, UE5.9 lokale Instrumentierung und PT01–PT08.
- python scripts/analyze_playtest.py --self-test; Beispiel: python scripts/analyze_playtest.py --dataset examples/neutral-playtest.json. 19 synthetische Fälle; kein menschlicher Spieldatensatz. Selektor playtest-lab.

## Release Evidence und Skill-Runner (v0.16.0)
- [Evidenzvertrag](engine/ue59-release-evidence.md) mit 22 Pflichtpositionen G0–G5, klarer Build- und Run-Identität sowie Datei-Hash-Abgleich.
- python scripts/run_skill_checks.py --json-out skill-checks-local.json: sämtliche Suiten, Fixtures, Selektoren. 83 Kommandos lokal geprüft, kein Unreal-/Glimmer-Lauf.
- python scripts/check_release_evidence.py --self-test: 24 synthetische Fälle; sechs weitere Runner-Selbsttests. Neutrales Inventar enthält nur NOT_RUN. Hash-/Deklarationsprüfung ist kein Abnahmepass. Selektor release-evidence.

## Visual Review Lab (v0.15.0)
- [Visuelle Abnahme](engine/ue59-visual-review.md): originelle 2.5D-Art-Direction, eigene Figurenidentität, tatsächliche Spielscreens, Bewegungsclips und VR01–VR10.
- python scripts/check_visual_palette.py --self-test; Beispiel: python scripts/check_visual_palette.py --palette examples/neutral-palette.json. 18 synthetische Prüfungen der deklarierten Farb-/Signalregeln; keine echte Bildanalyse. Selektor visual-review.

## Layout Lab (v0.14.0)
- [Layout-Labor](engine/ue59-layout-lab.md), LY01–LY08: statische X/Z-Kollisionsgeometrie, echte Export-Provenienz, konservative Takeoff-/Landing-Hülle und sichere Checkpoints.
- python scripts/check_layout.py --self-test; Beispiel: python scripts/check_layout.py --layout examples/neutral-layout.json.
- 25 synthetische Tests, kein Physiksimulator; reale Bewegung, Kollision, Kamera und Cook separat. Selektor layout-lab.

## Combat Runtime Lab (v0.13.0)
- [Combat Runtime](engine/ue59-combat-runtime-lab.md), RT01–RT10: Attack-Auswahl, ThreatSlots, Telegraph, Hitresolver, Damage, IFrames, Reset-/Death-Epochen.
- python scripts/check_combat_trace.py --self-test; Beispiel: python scripts/check_combat_trace.py --trace examples/neutral-combat-trace.json --policy examples/neutral-combat-policy.json.
- 28 synthetische Ledger-Prüfungen; tatsächliche Runtime-Capture, Visual- und Physics-Checks separat. Selektor combat-runtime.

## Kampagne und Save-Recovery (v0.12.0)
- [Campaign/Save](engine/ue59-campaign-save.md) CP01–CP12: Missionswahl, stabile IDs, einmalige Rewards, A/B-Generationen, Recovery und verifizierte UI-Übergänge.
- python scripts/check_campaign.py --self-test; python scripts/check_campaign.py --campaign examples/neutral-campaign.json.
- 27 Modelltests; neutrale 8+Bonus+Final-Struktur mit 386 rechnerischen Clear-Mengen; keine reale Save-/Map-Ausführung. Selektor campaign-save.

## Bewegungslabor (v0.11.0)
- [Motion Lab](engine/ue59-motion-lab.md), ML01–ML08: Controller-/Sprung-/Stop-/Framerate-Tests mit dokumentiertem Capture.
- python scripts/check_motion_trace.py --self-test; Beispiel: python scripts/check_motion_trace.py --trace examples/neutral-motion-trace.json --policy examples/neutral-motion-policy.json.
- 22 neue synthetische Prüfungen, keine UE-Physikmessung; echte Messungen mit gesonderter Provenienz. Selektor motion-lab.

## Lokale Modelle – Kontext und Agentenprüfung (v0.10.0)
- python scripts/prepare_context.py cl11 --describe: Modulgrößen und relevante IDs; python scripts/prepare_context.py cl11 --max-chars 32000 erzeugt vollständige Module mit den passenden Quellenzeilen, sofern das Zeichenbudget reicht. Zeichen sind keine Token.
- Bei kleinem Kontext: slice-movement, slice-combat, slice-stage, slice-art; große Pakete werden nicht still abgeschnitten. --full-sources lädt bewusst vollständiges Register.
- [A/B-Kompetenzprotokoll](tests/agent-evaluation.md) mit 12 Aufgaben für lokale Agenten; keine tatsächlichen Modellversuche in diesem Release.
- 15 zusätzliche Context-Selbsttests: python scripts/prepare_context.py --self-test.

## Autonomie, Performance und Asset-Qualität (v0.9.0)
- [Autonomer Produktionsbetrieb](exports/autonomous-production.md): größere autonome Arbeitsblöcke, sicheres Git, Wiederaufnahme und dokumentierte Blocker ohne Scheinfleiß.
- [Runtime Budget](engine/ue59-runtime-budget.md): messbare Frame-Budgets/VRAM, LFS, Paketidentität und Launch-Evidenz.
- [Asset-Manifest](examples/neutral-art-manifest.json), python scripts/check_art_manifest.py --self-test und --manifest examples/neutral-art-manifest.json: 19 synthetische Testfälle, optional reale Dateipräsenzprüfung mit --root, keine Bestätigung der Bild-/Mesh-Qualität.
- Selektoren autonomous-production, performance-budget.

## Alle elf Titel, Levelproduktion und Spielzugang (v0.8.0)
- Alle Einzelanalysen CL01–CL11 um Entscheidungslabore mit eigenen UE-Gegenproben ergänzt.
- [Stage-Authoring](engine/ue59-stage-authoring.md): Datenautorität, echte Maps, Kalibrier-Testmap, Spawn-/Kamera-Preview, Editor Validation und idempotente Arbeitspakete.
- [Controller und Accessibility](rules/accessibility.md): Eingabefokus, Rebinding, Hilfsprofile und 12 konkrete Abnahmefälle; Human- und Hardwaretests nicht vortäuschen.
- Selektoren stage-authoring und accessibility. Neue offizielle UE-/Microsoft-Quellen P89–P94.

## Combat Balance und Art Production (v0.7.0)
- [Combat Balance Lab](research/combat-balance.md), [12 Verträge CB01–CB12](rules/combat-depth.md): Boss-Zeitfenster, Waffenrollen, Ressourcen, Difficulty, Messblatt.
- [UE5.9 Art-Pipeline](engine/ue59-art-pipeline.md): eigenes 3D-Mesh/Rig, FBX-Import, Pixel-Look, modularer Levelbau, UMG und visuelles Gate.
- Synthetisches Timing-Modell: python scripts/check_balance_contract.py --self-test und --balance examples/neutral-balance.json. Keine Engine-Ausführung. Selektoren combat-depth und art-pipeline.

## UE5.9 Runtime und tatsächliche Testnachweise (v0.6.0)
- [Runtime-Rezepte](engine/ue59-runtime-recipes.md): Migration, Zustand, Eingabe, mathematische Jump-Startschätzung, Kamera, Sweep, HitResolver, Save, Reward, Actor-Lebenszeiten. API-nahe **unkompilierte Referenzen**, lokal verifizieren.
- [Verifikationsleitfaden](engine/ue59-verification.md): Testpyramide, Input-Injection, unabhängige Build-/Run-/Report-/Visual-Gates.
- scripts/check_ue_test_log.py --self-test: synthetische Logparser-Gegenproben; keine Engine-Tests. Selektoren ue-runtime und ue-verify.

## Neue Tiefensynthese (v0.5.0)
- [Classic Design-DNA](research/classic/design-dna.md): Entscheidungen, Gegner-/Raumrhythmus, Bossbelohnung, Lernkurve und Wiederspielbarkeit.
- [Vergleich weiterer Action-Plattformer](research/genre-comparison.md): Contra, Metal Slug, Gunstar Heroes, Shovel Knight, 20XX, Gunvolt, Celeste; konkrete Transfergrenzen und Experimente.
- [DD01–DD20](rules/design-depth.md): Produktionsentscheidungen als beobachtbare Qualitätsverträge.
- Selektoren: classic-depth, genre-design, production-depth. Keine empirische Spielmessung.

## Side-Scroller-Produktion (v0.4.0)
- [Level/Encounter-Forschung](research/sidescroller-encounters.md) · [SP01–SP24](rules/shooter-production.md)
- [UE5.9 Gameplay und Kollision](engine/ue59-gameplay.md) · [UE5.9 Rendering, Build und Gates G0–G6](engine/ue59-production.md)
- [24 Abnahmefälle SH01–SH24](tests/shooter-production-protocol.md) · [synthetische Stage-Deklaration](examples/neutral-shooter-stage.json)
- Modulauswahl: prototype als kompakter Start; shooter-level, shooter-gameplay, shooter-build und shooter-qa bei konkreten Fragen.
- Prüfungen: python scripts/check_shooter_contract.py --self-test und python scripts/check_shooter_contract.py --stage examples/neutral-shooter-stage.json. Referenzdaten sind erfunden, keine reale UE-Leveldatei.

## Vertiefte Classic-Analyse
- [Mega Man 1](research/classic/CL01-mega-man.md)
- [Mega Man 2](research/classic/CL02-mega-man-2.md)
- [Mega Man 3](research/classic/CL03-mega-man-3.md)
- [Mega Man 4](research/classic/CL04-mega-man-4.md)
- [Mega Man 5](research/classic/CL05-mega-man-5.md)
- [Mega Man 6](research/classic/CL06-mega-man-6.md)
- [Mega Man 7](research/classic/CL07-mega-man-7.md)
- [Mega Man 8](research/classic/CL08-mega-man-8.md)
- [Mega Man 9](research/classic/CL09-mega-man-9.md)
- [Mega Man 10](research/classic/CL10-mega-man-10.md)
- [Mega Man 11](research/classic/CL11-mega-man-11.md)
- [Gesamtsynthese](research/classic/full-comparison.md) · [Classic-Regeln F01–F16](rules/classic-full.md) · [Side-Scrolling-Forschung](research/sidescrolling.md) · [Kamera-Regeln S01–S18](rules/sidescrolling.md) · [16 Abnahmetests](tests/sidescrolling-protocol.md)
- [Vergleich](research/classic/early-comparison.md) · [16 Regeln](rules/classic-early.md) · [Testprotokoll](tests/classic-early-protocol.md)
- Qwen/Glimmer: `python scripts/select_context.py cl11` oder `python scripts/select_context.py classic-full sidescroll ue5 qa`. Für direkte Implementierung ohne Forschungsballast: `python scripts/select_context.py prototype`.
- Für Bionic: installierten Snapshot kontrolliert durch v0.10.0 ersetzen, siehe [Ladeplan](exports/qwen-lm-studio.md).

## Roadmap
1. Classic 1–11 quellenbasiert analysiert. Projektfokus aktuell Classic und moderner 2.5D-Sidescroller; als Nächstes eigener spielbarer Graybox-Vertikalschnitt und echte Tests nach G0–G5, erst dann Ausbau G6.
2. Später, nur nach Auftrag: X, Zero, ZX: Mobilität, Kampfstile und Fortschritt; Unterschiede und Gegenbeispiele.
3. Legends, Battle Network, Star Force und Nebenreihen: genreübergreifende Erkenntnisse und Grenzen des Transfers.
4. Nebenprodukte, regionale Varianten, Remakes und Neuauflagen: Katalogabgleich, keine Doppelzählung.
5. Originales Projektbriefing, mechanischer Prototyp, automatisierte Tests und Playtests. Erst dann eine vertikale Demo.

Markennamen werden ausschließlich zur sachlichen Identifikation der Forschungsreferenzen verwendet; alle eigenen Spielinhalte müssen originell sein.
