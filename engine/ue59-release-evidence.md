# Release-Evidenz: ein überprüfbarer Weg zum spielbaren Slice

Eigenständiger projektinterner Evidenzvertrag. Kein nativer Unreal-Report und keine automatische Echtheitsprüfung. G0–G5 aus engine/ue59-production.md, Detailprotokolle aus motion-lab, combat-runtime, layout-lab, campaign-save, visual-review, accessibility und shooter-qa. G6 ist ein Ausbauentscheid, kein Nachweis einer vollständigen Acht-Boss-Kampagne. Technische Basis: P25 Functional Test, P45 Test-CLI, P49 Build/Cook/Package; siehe ue59-verification.md.

## Das Problem, das dieses Gate löst
Ein synthetischer Test des Skills, ein erfolgreicher C++-Build, ein PIE-Lauf und eine gute spielbare Version sind vier verschiedene Ergebnisse. Jede einzelne Abnahme darf nur die tatsächlich geprüfte Stufe melden. Der Skill kann selbst ohne Engine komplett validiert werden. Für den Prototyp braucht es eindeutige Evidenz mit Build-Identität und manueller Sichtprüfung. Eine große Zahl bestandener Python-Fälle sagt nichts darüber, ob die reale UE-Figur läuft.

## Ein Befehl für den Skill
Im dedizierten Skill-Prüfordner:
~~~powershell
python scripts/run_skill_checks.py --json-out skill-checks-local.json
~~~
Der Runner führt die Strukturprüfung, alle registrierten synthetischen Test-Suiten (einschließlich eigener Runner-Selbsttests), neutrale Fixtures, alle Selektoren und Kontextbeschreibung aus. Keine externen Pakete. Keine Engine-Ausführung. Bei FAIL nicht installieren; bei PASS_WITH_SKIPS dokumentiere den Grund und prüfe auf einem geeigneten Host nach, bevor du vollständige Abdeckung behauptest. JSON ist das tatsächliche Resultat dieses lokalen Skill-Runs; nicht als Unreal-Report ins Projekt kopieren. Der Runner zählt nur tatsächlich gestartete Suiten, misst keine Coverage. CI benutzt denselben Einstieg. Keine fremden Dateien überschreiben; Git-Status kontrollieren.

## 22 minimale Evidenzpositionen
Die folgende Liste ist ein Mindestindex, nicht der Ersatz für sämtliche SC-/SH-/ML-/RT-/LY-/CP-/VR-/AC-Abnahmefälle. Jeder Report muss die zutreffenden Fall-IDs und tatsächlichen Ergebnisse enthalten. Eine Position kann FAIL/BLOCKED/NOT_RUN bleiben, wenn die nächste Stufe noch nicht erreicht ist. Keine "nicht anwendbar"-Abkürzung für diese minimalen Slice-Fälle. Kritische Fälle aus Detailprotokollen bleiben hartes Gate.

| Gate | Slot-ID | Inhalt |
|---|---|---|
| G0 | engine-preflight | Pfad, Version, Toolchain, Ausgabe, Rückgabestatus |
| G0 | project-identity | uproject, Source-Commit, Arbeitsbaum sauber bzw. genaue Patches dokumentiert |
| G1 | motion-runtime | Motion-Trace, Rate/Policy, ML-Fälle, Z/Y/Stop/Sprung; tatsächliche UE-Messung, kein Modell |
| G1 | camera-runtime | SC-Fälle, Aspect/Bounds, Rücklauf, Vorwarnfenster |
| G1 | movement-playtest | realer Clip mit Eingaben/Bewegung/Kamera und tatsächlichem Gameplay |
| G2 | combat-runtime | RT-/SH-Fälle, Treffer-IDs, Warnung/aktive Phase, Reset, Framevariation |
| G2 | combat-playtest | realer Gegner-/Attacken-Clip, sichtbare Treffer, Ausweichen |
| G3 | stage-layout | exportierte Collider plus LY-Screening und tatsächliche Pflichtpfade |
| G3 | stage-flow | echter Stage-/Boss-Loop mit Übergängen |
| G3 | checkpoint-save | CP-/SH-Fälle, Checkpoint/Respawn, Save/Load, Reset/Belohnungsduplikate |
| G3 | boss-reward | Sieg/Reward genau einmal, Ausstieg, Navigationsstatus |
| G4 | visual-gameplay | echter Visual-Build, VR-Capture bei Bewegung/Angriff, gleiche Conditions beim Vergleich |
| G4 | visual-hud | finaler Frame mit lesbarem HUD/Fokus, tatsächliches Bild |
| G4 | visual-review | zuständige menschliche Sichtprüfung mit VR-Fällen, korrekte Figurenidentität, Restmängel |
| G5 | build-log | tatsächliche Build-Ausgabe und Exit-Code für richtiges Target |
| G5 | cook-log | tatsächliches Cook/Stage/Package-Ergebnis, Assets/Maps |
| G5 | automation-log | originale Logdatei eines neuen Runs, erwartete Test-IDs, Prozess-/Automation-Exit |
| G5 | automation-review | Auswertung erwarteter IDs und Fehler/Skip/Timeout; echte Reportpfade und Resultate |
| G5 | package-identity | exakter Build/Commit/Target, Manifest, Pfad, Executable- und Paketdatei-Hashes |
| G5 | launch-log | Start des identifizierten Pakets, richtige Map, kein Crash |
| G5 | hardware-profile | CPU/GPU, Treiber, Zielauflösung, Settings, Framezeit-Perzentile, Worst Case |
| G5 | packaged-playtest | tatsächliches menschliches Spiel-/Controllerfeedback, G0–G5-Gegenprüfung und offene Befunde |

## Erstellen und Verifizieren
- Separate Evidenzwurzel außerhalb von Source-/Content-Ordnern. Nicht automatisch hochladen: Debuglogs können PC-Namen oder private Pfade enthalten; Clips können private Assets enthalten. Reale Daten bleiben lokal, nur nach tatsächlicher Freigabe teilen. Keine temporären Daten oder EXE blind ins GitHub-Repo pushen.
- Für einen zusammenhängenden Validierungslauf eindeutige run_id und build_id vergeben; alle Belege auf denselben Stand und dasselbe Build beziehen. Editor- und packaged Tests eines Builds dürfen unterschiedliche ausführbare Ziele besitzen; genaue Ziel-/Targetidentität, Testzeit, Settings und Ausgabe im Einzelreport dokumentieren. Neue Code-/Map-/Config-Änderungen invalideren passende Belege; finaler PASS benötigt wiederholte Prüfungen für den zu veröffentlichenden Stand.
- Projekt-Commit als vollständige Git-SHA erfassen; unabhängige Erwartung aus dem tatsächlich gebauten Source-Stand (nicht aus dem JSON zurücklesen). Build-ID aus dem wirklichen Paket-/Buildmanifest. Untracked Inputs/Assets prüfen. Repo-Skills-Commit ist getrennt von Spielprojekt-Commit.
- Neutrale Vorlage examples/neutral-release-evidence.json ist absichtlich vollständig NOT_RUN. Für echte lokale Captures Felder project_id, project_commit, engine_version (tatsächliche UE5.9-Version), build_id, run_id, platform, map_id, settings_id, hardware_id und source=declared_local_capture setzen. Jedes Gate-Slot-ID beibehalten; status und observation nach tatsächlich ausgeführter Prüfung ausfüllen. FAIL benötigt Evidenz, BLOCKED/NOT_RUN kann ohne Datei deklariert werden. Für jede PASS-Datei: path relativ zur Evidenzwurzel (Schrägstriche), bytes, SHA256 (Kleinbuchstaben), run_id, build_id, kind; manual_review zusätzlich eindeutiger reviewer. Links/Symlinks, Pfadtraversal und wiederholte identische Artefakte nicht erlaubt. Ein Clip je Position oder getrennte nachvollziehbare Auswertung, nicht 22-mal dasselbe Log referenzieren.
- Hash vom unveränderten tatsächlichen Artefakt erfassen (PowerShell Get-FileHash -Algorithm SHA256 und Get-Item ... .Length). Dateigröße und Hash verhindern, dass einer alten Deklaration eine andere lokale Datei untergeschoben wird, beweisen aber weder Erstellungsdatum noch Testerfolg, Echtheit oder Inhalt. Dateiendung allein prüft keine Medienvalidität. Ohne echte unabhängige Inhaltauswertung kein Release-PASS.
- Prüfe Inventar während der Arbeit:
~~~powershell
python scripts/check_release_evidence.py --manifest <manifest.json> --root <evidence-root>
~~~
- Für Abschluss des Slice: dieselbe Prüfung mit --release --expected-commit <wirklich-gebauter-40-stelliger-Commit> --expected-build <tatsächliche-Build-ID>. Platzhalter durch lokale Werte ersetzen. Der Modus akzeptiert nur eine als real deklarierte, vollständige und dateiintegritätsgeprüfte Evidenzliste. Ausgabe DECLARED_EVIDENCE_INTEGRITY_OK ist ausdrücklich nicht G5-PASS. Synthetische Vorlagen werden im Release-Modus immer abgelehnt. Selbsttests verwenden absichtlich erfundene Dateien und können keine Prototypqualität belegen.
- Anschließend **unabhängig** Reportinhalt, Logs (check_ue_test_log.py, expected test IDs, echte Automation-Reports, Crash-/Timeoutindikatoren), Capture, Packagehashes, menschliches Feedback und Restfehler auswerten. Nur dann G0–G5 einzeln finalisieren. Nach den erforderlichen Detailfällen entscheidet der verantwortliche Reviewer, ob der Slice tatsächlich freigegeben wird.

## Autonomer Betrieb
Der lokale Agent soll nicht nach jedem Dateiedit anhalten. Arbeite im aktuellen Gate bis zu zusammenhängendem Build/Test, sichere den letzten funktionierenden Stand und den nächsten größeren Block. Skillupdates nur an einem abgeschlossenen Arbeitsblock; neue Skillversion während eines laufenden Build-/Testjobs nicht still in den Kontext mischen. Wenn Artefakt fehlt, Evidenzstatus BLOCKED, nächster lokal ausführbarer Schritt. Gegebenenfalls andere unabhängige Aufgaben abschließen. Kein "alles funktioniert", wenn nur C++ kompiliert oder ein Wrapper PASS meldet. Bei fehlender menschlicher Kontrolle vorbereiten, nicht Reviewer erfinden.
