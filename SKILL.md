---
name: gameblamer-megaman-gamedesign
description: Analysiere Mega Man und Rockman über alle Spielreihen hinweg; nutze belegte Designprinzipien für originelle 2D-, 2.5D- und 3D-Action-Plattformspiele, insbesondere mit Qwen und Unreal Engine. Verwenden für Forschung, Mechanikentwurf, Bossdesign, Leveldesign, Balancing, Tests und autonome Implementierung.
---

# GameBlamer MegaMan GameDesign Skill – v0.28.0

## Verbindlicher Auftrag
Untersuche die Reihe als Designreferenz, nicht als Bauplan zum Kopieren. Unterscheide Beobachtung, Interpretation, Hypothese und eigene Designentscheidung. Entwickle ein eigenständiges Spiel mit selbst entworfenen Figuren, Welten, Levels, Bossen, Benutzeroberfläche, Story, Code und audiovisuellen Assets. Reproduziere keine konkreten bestehenden Spiele, Levels, Figuren, Grafiken, Musik oder Dialoge. Verwende keine extrahierten Assets, ROMs oder dekompilierten Quellcodes.
 
## Arbeitsstart
1. Lies README.md und diese Datei. Prüfe Version und Git-Status; überschreibe keine fremden Änderungen.
2. Wähle genau einen Arbeitsmodus: RESEARCH, DESIGN, IMPLEMENT oder QA. Formuliere Ziel, Akzeptanzkriterien und betroffene Dateien. Bei einem autonomen Auftrag arbeite in einem überprüfbaren Block und beende ihn erst nach Tests oder dokumentiertem Blocker.
3. Lies nur relevante Module aus der Tabelle. Für Qwen, Glimmer in Bionic und andere lokale Agenten: exports/qwen-lm-studio.md lesen; keine pauschale Volltextladung aller Forschungsdateien. scripts/prepare_context.py erzeugt bei Bedarf vollständige Themenmodule mit relevanten Quellenauszügen und Zeichenbudget; keine stille Kürzung.
4. Nutze bei Tatsachenbehauptungen die Quellen in research/sources.md und die Forschungsregeln. Überprüfe Versionsunterschiede. Keine erfundenen Messwerte oder behaupteten Spieltests.
5. Dokumentiere neu belegte Erkenntnisse mit Quellen, Status, Transferidee und Gegenprobe. Nutze eindeutige Titel-IDs und aktualisiere Katalog, Changelog und Abdeckungsstatus. Offene Fragen bleiben offen.

| Auftrag | Pflichtmodule |
|---|---|
| Titelinventar / Analyse | research/catalog.tsv, research/methodology.md, research/sources.md; passendes Reihenmodul |
| Classic – Übersicht | research/classic.md |
| CL01 / Mega Man 1 | research/classic/CL01-mega-man.md |
| CL02 / Mega Man 2 | research/classic/CL02-mega-man-2.md |
| CL03 / Mega Man 3 | research/classic/CL03-mega-man-3.md |
| CL04 / Mega Man 4 | research/classic/CL04-mega-man-4.md |
| CL05 / Mega Man 5 | research/classic/CL05-mega-man-5.md |
| CL06 / Mega Man 6 | research/classic/CL06-mega-man-6.md |
| CL07 / Mega Man 7 | research/classic/CL07-mega-man-7.md |
| CL08 / Mega Man 8 | research/classic/CL08-mega-man-8.md |
| CL09 / Mega Man 9 | research/classic/CL09-mega-man-9.md |
| CL10 / Mega Man 10 | research/classic/CL10-mega-man-10.md |
| CL11 / Mega Man 11 | research/classic/CL11-mega-man-11.md |
| Classic 1–11 Vergleich / Projektentwurf | research/classic/full-comparison.md, rules/classic-full.md |
| Classic Design-DNA, tiefe Synthese und Referenzgenre | research/classic/design-dna.md, research/genre-comparison.md, rules/design-depth.md |
| Kontinuierliches Side-Scrolling / Kamera / Spawns | research/sidescrolling.md, rules/sidescrolling.md |
| Side-Scrolling Implementierung / QA | rules/sidescrolling.md, engine/unreal-engine-5.md, tests/sidescrolling-protocol.md |
| Shooter-Level, Begegnungen, Lernrhythmus | research/sidescroller-encounters.md, rules/shooter-production.md |
| UE5.9 Bewegung, Kampf, Projektile, Gegner, Stage/Save | engine/ue59-gameplay.md, rules/shooter-production.md |
| UE5.9 konkrete Runtime-Rezepte | engine/ue59-runtime-recipes.md, rules/design-depth.md |
| UE5.9 tatsächliche Testnachweise und Automation | engine/ue59-verification.md, tests/shooter-production-protocol.md |
| UE5.9 Pixel-Look, Profiling, Build/Cook/Package | engine/ue59-production.md, rules/shooter-production.md |
| Shooter Abnahme / Datenvertrag | tests/shooter-production-protocol.md, examples/neutral-shooter-stage.json |
| Classic 1–3 Vergleich | research/classic/early-comparison.md, rules/classic-early.md |
| Classic 1–3 Prototyp oder QA | rules/classic-early.md, tests/classic-early-protocol.md |
| X / actionorientierte Mobilität | research/x-series.md |
| Zero / ZX | research/zero-zx.md |
| Legends | research/legends.md |
| Battle Network / Star Force | research/network-starforce.md |
| Ableger / Sonderfälle | research/spinoffs.md |
| Bewegungsgefühl | rules/movement.md |
| Bewegung messen, Framerate-Regression | engine/ue59-motion-lab.md |
| Kampf / Waffen / Boss | rules/combat-boss.md, rules/combat-depth.md |
| Gegner-/Boss-/Waffenbalance und Modell | research/combat-balance.md, rules/combat-depth.md |
| Gegner-/Boss-Runtime / Treffer-Ledger | engine/ue59-combat-runtime-lab.md |
| UE5.9 eigene Art-Produktion / Rig / Pixel | engine/ue59-art-pipeline.md |
| UE5.9 echte Level-Produktion, Kalibrierung, Editor-Daten | engine/ue59-stage-authoring.md |
| Layout-Export / Raumgeometrie / Pfadscreening | engine/ue59-layout-lab.md |
| Zugänglichkeit / Controller / Difficulty / Fokus | rules/accessibility.md |
| Autonomer Produktionslauf, Git und Wiederaufnahme | exports/autonomous-production.md |
| Reale Playtests, Lernkurve, Balancing-Iteration | research/playtest-iteration.md |
| Agentenkompetenz und Skill-A/B | tests/agent-evaluation.md |
| Release-Evidenz / zentraler Skill-Check | engine/ue59-release-evidence.md |
| Runtime Budget / Package-Identität / Art-Manifest | engine/ue59-runtime-budget.md |
| Classic-Werkstatt für Level und Gegner (encounter-workshop) | research/classic/encounter-workshop.md |
| Gegnersteuerung für UE 5.9 (enemy-implementation) | engine/ue59-enemy-implementation.md |
| Gemeinsame Ausweichwege (encounter-routes) | engine/ue59-encounter-routes.md |
| Abgleich der UE-Kollisionsboxen (stage-box-probe) | engine/ue59-stage-box-probe.md |
| Bewegliche Plattformen und Absprungfenster (moving-platforms) | engine/ue59-ferry.md |
| Gegner am Kamerarand (cue-visibility) | engine/ue59-cue-visibility.md |
| Bossentscheidungen und Lerntransfer (boss-decisions) | engine/ue59-boss-decisions.md |
| Gemeinsamer Levelversuch (crossing-lab) | engine/ue59-crossing.md |
| Gegner bei Rückkehr (enemy-return) | engine/ue59-enemy-return.md |
| Acht-Stage-Portfolio / originelle Boss- und Verbvielfalt | rules/stage-portfolio.md |
| Level / Progression / Schwierigkeit | rules/levels-progression.md |
| Kampagnenlogik / Save / Missionswahl | engine/ue59-campaign-save.md |
| Visuelle Abnahme, Pixelprofil, eigener Look | engine/ue59-visual-review.md |
| Grafik / Lesbarkeit / Audio | rules/presentation.md |
| Unreal-Implementierung | engine/unreal-engine-5.md |
| Qualitätsprüfung | tests/acceptance.md |

## Transferprozess
Für jede Regel: Erkenntnis → möglicher Wirkmechanismus → eigenständige Variante → prüfbare Erwartung → Test → Entscheidung. Baue nicht blind mehrere widersprüchliche Systeme zusammen. Priorisiere die Identität und Spielschleife des eigenen Projekts. Ein ausgewogenes Beispiel ist kein Beweis, dass es für jede Zielgruppe funktioniert.

## Forschungsstand und Modulwahl
Alle elf nummerierten Classic-Hauptspiele sind quellenbasiert vertieft (researched), ohne eigenen Playtest. Nutze cl01 bis cl11 titelgenau; classic-full lädt Synthese und Regeln, nicht sämtliche Einzelberichte. Für direkte Entwicklung nutze den kompakten Selektor prototype (Regeln, Engine-Übersicht und Protokoll ohne Forschungsregister im Kontext). Für eine aktuelle Aufgabe gezielt shooter-level, shooter-gameplay, shooter-build oder shooter-qa hinzuladen. Nicht alle Module pauschal einlesen. SP01–SP24 und SH01–SH24 zusätzlich beachten. Für kleineren Kontext slice-movement, slice-combat, slice-stage, slice-art nutzen. Zur Prüfung der tatsächlichen Skill-Anwendung agent-eval wählen. Für längere autonome Implementierung autonomous-production laden, performance-budget für Messung/Release und Art-Manifest. Für Stagebau stage-authoring laden; für UI, Controller und Difficulty accessibility (AC01–AC12) verpflichtend. Die titelgenauen Labore ergänzen CL01–CL11 mit überprüfbaren Transferentscheidungen. CB01–CB12 aus rules/combat-depth.md gelten für Combat; für Balance combat-depth und für Asset-Arbeit art-pipeline wählen. DD01–DD20 aus rules/design-depth.md sind verbindlich für Stage, Waffen, Boss, Art und Abnahme. Für Entscheider classic-depth oder genre-design als Selektor; keine fremden Level-/Angriffssequenzen übertragen. Für das aktuelle Projekt bleiben andere Reihen nachrangig. Bei Designs rules/classic-early.md und rules/classic-full.md beachten. Projektstandard: originelles, kontinuierlich scrollendes 2.5D-Action-Plattformspiel in UE5, X/Z-Bewegung, lila/pinker Hauptcharakter und acht eigenständige Bosse als langfristiges Ziel. Bossarenen dürfen begrenzt sein; Autoscroll kein Standard. Lies rules/sidescrolling.md für Kamera/Spawn und tests/sidescrolling-protocol.md für Abnahme. Zuerst eine eigene Graybox und einen Boss; keine Kopie eines bestehenden Spiels. Folge G0–G6 in engine/ue59-production.md. Beim ersten lokalen Block Engine- und Projektpfad prüfen; danach Bewegung/Kamera, Kampf, Stage/Checkpoint/Boss, Art-Pass und echter packaged Build in dieser Reihenfolge. Die 3D-Pixeloptik verändert niemals die Physik.

Pflichtressourcen und Erreichbarkeit mit scripts/check_progression.py prüfen; Kamera-/Aktivierungsmodell mit scripts/check_camera_contract.py. Shooter-Deklarationen, Treffer- und Reset-Invarianten mit scripts/check_shooter_contract.py prüfen. Alle drei sind synthetische Referenzmodelle, kein Engine-Test. Die neutrale JSON ist eine Testfixture mit erfundenen Zahlen, kein fertiges UE-Level. Glimmer-Installation ist laut Nutzer ein lokaler Snapshot; Version ausdrücklich prüfen und neue GitHub-Version kontrolliert neu installieren.

## Freigabegate
- Für mehrere Stages stage-portfolio und PF01–PF10: acht verschiedene Lernfragen, eigene Welt-/Bossmotive und situative Rewards; Beispiele optional, vorhandene Projektentscheidungen nicht überschreiben. G6 erst nach Slice-Abnahme.
- Für menschliche Spielversuche playtest-lab und PT01–PT08: lokale Zustimmung, Expositionsnenner, getrennte Kohorten, Beobachtung plus Spielererklärung; keine simulierte Spielermeinung, kein automatisches Tuning nach reinen Zahlen.
- Vor Skill-Installation python scripts/run_skill_checks.py. Für G0–G5 release-evidence: 22 minimale Belegpositionen, echte Projektprotokolle plus inhaltliche und manuelle Kontrolle; Dateiintegrität niemals mit Gameplay-PASS gleichsetzen.
- Visualpass: visual-review und VR01–VR10. Tatsächliche Screens/Clips, korrekte Figurenidentität, getrennte menschliche Ästhetikabnahme; Graybox und Palette allein sind kein G4-PASS.
- Basisfähigkeiten ermöglichen regulären Spielfortschritt; optionale Verstärker eröffnen Alternativen.
- Treffer, Gefahren, Zustände und Zeitfenster sind klar erkennbar. Scheitern erklärt sich aus Regeln, nicht aus verborgenem Wissen oder Technikfehlern.
- Jede neue Mechanik hat ein Messverfahren, Grenzfälle und mindestens einen automatisierbaren Test.
- Keine geschützten Assets oder nachgebauten Levels; keine originalgetreue Kopie einer konkreten Spielidentität.
- Führe python scripts/validate.py, die drei Modell-Selbsttests und die JSON-Deklarationsprüfung aus. Dies prüft die Wissensdatenbank und synthetische Invarianten, nicht die tatsächliche Spielqualität. Bei Implementierung SC01–SC16 und SH01–SH24 soweit anwendbar im Engine-Projekt ausführen, Testreport inkl. erwarteter Test-IDs prüfen und tatsächliche Ergebnisse kennzeichnen. Für konkrete Umsetzung ue-runtime (abschnittsweise), für Nachweise ue-verify laden; scripts/check_ue_test_log.py als konservativen Logmarker-Prüfer verwenden, tatsächlichen Report/Provenienz zusätzlich prüfen. Bei Layoutänderungen layout-lab laden, scripts/check_layout.py --self-test und LY01–LY08 soweit anwendbar; geometrisches Screening ist keine Physikfreigabe. Bei Runtime-Kampfänderungen combat-runtime laden, scripts/check_combat_trace.py --self-test und RT01–RT10 soweit anwendbar; tatsächliche Ledger-Daten und Visual-/Physics-Abnahme separat. Bei Kampagnen-/Save-Änderungen campaign-save laden, scripts/check_campaign.py --self-test und CP01–CP12 soweit anwendbar; keine reale Save-Garantie aus Modell. Bei Bewegungsänderungen motion-lab laden, scripts/check_motion_trace.py --self-test und echte ML01–ML08 soweit anwendbar; neutrale Trace-/Policy-Fixture ist keine UE-Messung. Bei Balanceänderungen scripts/check_balance_contract.py --self-test und --balance examples/neutral-balance.json prüfen; nur Modellannahmen, reale Tests separat. Bei Art-Änderungen scripts/check_art_manifest.py --self-test und --manifest examples/neutral-art-manifest.json prüfen; für Projektinventar echtes Manifest und optional --root, Freigabe mit --release plus echte Engine-/Visual-Nachweise. Ein leerer Report, nur Exit 0 oder ein gestarteter Editor ist kein Testnachweis.
- Bericht: bearbeitete Dateien, Evidenz, Tests mit Ergebnissen, offene Punkte, nächster sinnvoller Schritt. Bei fehlender Engine oder Live-Messung nur tatsächlich ausgeführte Prüfungen als bestanden melden.
