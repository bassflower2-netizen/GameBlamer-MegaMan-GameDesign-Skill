# Changelog

## v0.29.0 – 2026-12-25
- SKILL.md gekürzt, ausführliche Routen und Prüfanweisungen nach exports/module-index.md ausgelagert. --plan und --part für vollständige Themenpakete. Sechs neue Tests einschließlich aller Selektoren und der 211 Quellenzeilen.

## v0.28.0 – 2026-12-25
- Gegner bei Rückkehr. C++17-Beispiel EncounterSlot, Blueprint-Ablauf und RS01–RS08 für Rücklauf, alte Ladeantworten und Neustart.

## v0.27.0 – 2026-12-25
- Offline-Ansicht der Prüfbrücke mit wählbarer Zeit, Kontakt- und Landemarken. Neuaufbau aus JSON, Abgleich und separater Chrome-Test.

## v0.26.0 – 2026-12-25
- Gemeinsamer Levelversuch. Prüfbrücke mit einer Uhr für Warnung, Eingabe, Flugbahn und Deck. check_crossing.py und CX01–CX08.

## v0.25.0 – 2026-12-25
- Bossentscheidungen und Lerntransfer. Gemeinsame Reaktionen auf Angriffssignale und garantierten Fortschritt mit check_boss.py prüfen. BD01–BD10 im Projekt erproben.

## v0.24.0 – 2026-12-25
- Gegner am Kamerarand. Projizierte Warnung, HUD-Verdeckung und Rücklauf mit check_cue.py und CV01–CV08 auswerten.

## v0.23.0 – 2026-12-25
- Bewegliche Plattformen und Absprungfenster. Horizontale Fähre, Bewegungsbasis, bewegte Warnflächen und FM01–FM08. Kandidatenzeiten mit check_ferry.py berechnen.

## v0.22.0 – 2026-12-25
- Abgleich der UE-Kollisionsboxen. Blueprint-Aufruf über C++-Vorlage in examples/ue59 und Python-Vergleich mit dem Layout. BX01–BX08 lokal in UE prüfen.

## v0.21.0 – 2026-12-25
- Gemeinsame Ausweichwege. Bewegte Trefferflächen über ganze X/Z-Bahnen prüfen. Beispiel mit zwei Gefahren und drei Aktionen, ER01–ER08.

## v0.20.0 – 2026-12-25
- Gegnersteuerung für UE 5.9. C++17-Beispiel unter examples/cpp mit eigenem Compiler-Test, Blueprint-Ablauf und EI01–EI10. UE-Anbindung lokal prüfen.

## v0.19.0 – 2026-12-25
- Classic-Werkstatt für Level und Gegner. Eigene Prüfbrücke, fünf Gegnerrollen, zwei Varianten für die Landung und EW01–EW08. Erst A bis C erproben.

## v0.18.1 – 2026-12-24
- Portfolio-Beispiel-IDs STG-A–STG-H und RV-A–RV-H von bestehenden Quellen-/Regel-IDs entkoppelt; verhindert irrelevante Quellen im lokalen Kontextbundle. Neuer Regressionstest für Quellen und 32.000-Zeichen-Budget.

## v0.18.0 – 2026-12-24
- Stage-Portfolio: acht originelle hypothetische Stage-Fragen, Boss-Prüfideen und situative Reward-Verben mit Rolle, Grenze und alternativen Gelegenheiten.
- Lernbogen, Boss-Formular und PF01–PF10 als Produktionsentscheidungen; kein Ersatz vorhandener Projektinhalte, keine reale Stage-Abnahme.

## v0.17.0 – 2026-12-24
- Playtest- und Iterationslabor mit methodischen Quellen D29–D31/P112–P115, UE5.9 lokaler Capture-Architektur, PT01–PT08 und 19 synthetischen Fällen.
- Kohortenbezogene Deskriptivanalyse, unterschiedliche Expositionsnenner, Abbruch-/Retry-/Waffen-Verfügbarkeitskontrakte. Keine menschliche Playtest-Ausführung oder echte UE-Telemetrie.

## v0.16.0 – 2026-12-24
- Zentraler Skill-Runner mit allen Suiten, Fixtures, sämtlichen Selektoren, JSON-Report und sechs Selbsttests; CI und Bionic-Update vereinfacht.
- Release-Evidenzvertrag mit 22 Mindestpositionen G0–G5, 24 synthetischen Selbsttests, sicheren lokalen relativen Pfaden und Datei-Hash-Abgleich. Keine Authentisierung, Engine- oder reale Spielabnahme.

## v0.15.0 – 2026-12-24
- Visual Review Lab: eigene Art Direction, Gameplay-Capture, Kontrast-/Signalvertrag, VR01–VR10; 18 synthetische Farbprüfungen, keine Renderanalyse.
- D27/D28/P111, Selektor und CI.

## v0.14.0 – 2026-12-24
- Layout-Lab: konservatives statisches X/Z-Screening, Graph, Anlauf und kombinierte Hülle, kontinuierliche Segmentprüfung und Checkpoint-Freiheit; 25 Modelltests und acht echte QA-Fälle.
- P108–P110, Selektor und CI. Keine reale UE-Map-/Physics-Messung.

## v0.13.0 – 2026-12-24
- Combat Runtime Lab: eigener Attack-State-Vertrag, geordnete Ereignis-Capture und 28 synthetische Ledger-Prüfungen; RT01–RT10 echte Projektabnahme.
- Quellen P106/P107, Selektor und CI. Kein realer Combat-/Render-Test.

## v0.12.0 – 2026-12-24
- Kampagnengraph, idempotente Rewards und modelliertes A/B-Save-Protokoll mit 27 synthetischen Testfällen und CP01–CP12 für echte Engine-QA.
- Quellen P104/P105, Selektor und CI. Keine reale Save-I/O- oder Map-Ausführung.

## v0.11.0 – 2026-12-24
- Motion Lab mit acht Engine-Abnahmefällen, numerischer Capture-Policy, neutraler Trace-Fixture, 22 synthetischen Tests; keine tatsächlichen UE-Messwerte.
- Quellen P100–P103, dreistellige Quellen-ID-Prüfung, Selektor und CI.

## v0.10.0 – 2026-12-24
- Selektive Kontextgenerierung mit relevanten Quellen-IDs, Budgetprüfung und 15 Selbsttests; Zeichenbudget statt behaupteter Tokenmessung.
- Vier kleine Slice-Selektoren und zwölf A/B-Aufgaben AE01–AE12 zur tatsächlichen Agentenkompetenz, keine lokalen Modellmessungen.
- Installations-/CI-Prüfungen aktualisiert.

## v0.9.0 – 2026-12-24
- Autonomer Produktionsbetrieb mit zusammenhängenden Gates, persistentem Journal, sicheren Branch-/Build-Preflight und Kontextwiederaufnahme.
- Runtime Budget, LFS-/Paketidentität, Art-Deklarationsprüfer mit 19 synthetischen Testfällen und optionaler Dateipräsenzprüfung.
- Quellen P95–P99, neue Selektoren und CI. Keine reale UE- oder visuelle Abnahme.

## v0.8.0 – 2026-12-24
- Alle elf Classic-Berichte um titelbezogene Entscheidungs- und Engine-Labore ergänzt.
- UE5.9 Stage-Authoring: konkrete Map-/Datenarchitektur, Kalibrierung, Editor-/Cook-Validierung, wiederholbare Map-Arbeit.
- Accessibility- und Controller-Regeln mit 12 Engine-/Hardware-Abnahmefällen AC01–AC12, P89–P94, Selektoren und CI. Keine reale Ausführung dieser zwölf Fälle.

## v0.7.0 – 2026-12-24
- Combat-Balance-Lab, 12 überprüfbare Verträge CB01–CB12, synthetischer Boss-/Waffen-Zeitfensterprüfer mit 20 Gegenproben.
- Eigenständige UE5.9 Art-Pipeline für Rig, Mesh, Pixel-Look, HUD, visuelle Nachweise; D26 und P76–P88 ergänzt.
- Selektoren combat-depth und art-pipeline, Installations- und CI-Prüfungen aktualisiert. Keine Engine- oder menschlichen Playtests.

## 0.6.0 – 2026-12-24
- 23 weitere offizielle API-/Dokumentationsfundstellen (P53–P75); zwei ältere API-Abrufe ausdrücklich versionsgebunden und lokal zu verifizieren.
- UE5.9 Runtime-Rezepte: exakte Zuständigkeiten, Input-Kanten, Jump- und Dash-Verträge, Kamera, Collider/Sweep, Damage-Epoch, stabile Reward-IDs, sichere Saves und Cook-Referenzen.
- Echte QA-Ebenen, Functional Testing, Input-Injection, Render-/Package-Nachweise und konservativer Logmarker-Prüfer mit 19 synthetischen Negativ-/Positivtests; neue Kontextselektoren.
- Keine Unreal-Kompilierung, kein Spieltest und keine Leistungswerte behauptet.

## 0.5.0 – 2026-12-24
- Classic Design-DNA als titelübergreifende, differenzierte Synthese mit sieben Entwicklungsfragen und fünf zeitlichen Entscheidungsebenen.
- 14 zusätzliche Quellen, darunter gelesene Entwicklerpassagen zu MM9/10, Shovel Knight, 20XX, MM11 und MM5-Handbuchtranskription.
- Vergleich weiterer Side-Scroller, sieben Transferexperimente, DD01–DD20; neue Selektoren und Strukturprüfungen.
- Keine Spielmessung und keine Engine-Verifizierung; Referenzquellen von eigenen Transferhypothesen getrennt.

## 0.4.0 – 2026-12-24
- Vertiefte Side-Shooter-Planung: Stage-Rhythmus, gemessene Sprunghülle, Gegnerrollen, Encounter-Zellen, Bedrohungsbudgets, Kampf und Boss-/Checkpoint-Flow; acht zusätzliche Transferexperimente.
- 30 neue Quellen (P27–P49, D08–D14) mit Schwerpunkt offizielle UE 5.9-Dokumentation und Entwicklerberichte; Auszüge/Fundstellen, keine eigene Engine-Messung.
- Zwei neue technisch detaillierte UE5.9-Module: Gameplay-/Collision-/Combat-/Save-Architektur sowie Projektorganisation, Pixel-Look, Profiling und echte Build-/Automation-/Packaging-Gates G0–G6.
- SP01–SP24, SH01–SH24, vier neue Kontextselektoren, neutraler synthetischer JSON-Datensatz und 23 neue Python-Selbsttests; vorhandene 19 Modelltests beibehalten.
- Keine Spiel-Assets, Engine-Kompilierung, Performancewerte oder Playtests behauptet.

## 0.3.0 – 2026-12-24
- CL04–CL11: acht weitere quellenbasierte Analysen; alle elf nummerierten Classic-Hauptspiele jetzt researched.
- Gesamtsynthese, genreübergreifende Side-Scrolling-Orientierung und 34 weitere Design-/Kameraregeln (F01–F16, S01–S18), 16 Abnahmefälle SC01–SC16.
- UE5.9-Projektvertrag für durchgehend scrollendes 2.5D mit eigenständigen Figuren; 32 neue per Titel ausgearbeitete Transferexperimente; keine Serienassets.
- Kamera- und Spawn-Referenzmodell mit 11 Selbsttests; aktualisierte CI, titelgenauer Selektor, Bionic-Snapshot-Anleitung.
- Keine realen Engine-Tests oder Playtests; Quellen meist über Auszüge geprüft.

## 0.2.0 – 2026-12-24
- CL01–CL03: drei quellenbasierte Tiefenanalysen mit insgesamt 22 Hauptmissionsrollen, Waffen-, Bewegungs-, Boss-, Ressourcen- und Fortschrittsbetrachtung; 29 neue Quellenregistereinträge.
- Reihenvergleich, 16 operationalisierte Regeln, 14 Transferexperimente, Testprotokoll und generische Fortschrittsprüfung.
- Neuer Status researched, strikt getrennt von verified; keine Spielmessung behauptet.
- Titelgenaue Qwen-Modulauswahl und automatisierte Struktur-/Graphentests.

## 0.1.0 – 2026-12-24
- Initialer Titelkatalog mit stabilen IDs, Forschungsstatus und Quellen-IDs.
- Erste qualitative Analysen der sieben Hauptfamilien; Ableger als Forschungsaufträge.
- Verbindliche Designregeln, UE5-Prototypverfahren und Akzeptanztests.
- Offline-fähiger Qwen-Modul selektor und Strukturvalidator.
- Keine vollständige Einzeltitelanalyse, keine Messdaten und kein ausgeführter UE5-Test.
