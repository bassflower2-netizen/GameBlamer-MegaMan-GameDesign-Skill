# UE 5.9 Verifikation: vom Test zur glaubwürdigen Build-Abnahme
P25, P44–P49, P62, P69–P74. Offizielle Tests/CLI-Quellen, eigene QA-Konvention. Hier wurde keine Unreal Engine ausgeführt. UE5.9-Header und tatsächliche Testregistrierung lokal prüfen.

## 1. Vier Ebenen sauber trennen
| Ebene | Validiert | Kann nicht beweisen |
|---|---|---|
| Static/Synthetic | Register, IDs, Constraints, Testmodelle, statische Source-Verträge | tatsächliche UE-Laufzeit |
| C++ Automation | kleine pure oder Engine-integrierte Logik, Regression | vollständiges Spielerlebnis/-Rendering |
| Functional Test / Input Injection in World | echte Actor-/Kollisions-/Movement-/State-Interaktion | physische Controller-Verbindung und subjektiver Spielspaß |
| Standalone/Packaged + visuell + freiwillige Spieler | Start, Assets, realer Input, Darstellung, messbare menschliche Beobachtung | absolute Fehlerfreiheit |

Keine dieser Ebenen durch eine andere ersetzen. Wenn noch kein Test registriert ist, zuerst den Test schreiben, nicht einen beliebigen Engine-Start als PASS deklarieren. Keine neue erwartete Test-ID erfinden, bevor ein Test registriert ist. Skripte und Code für synthetische Tests müssen ihre Grenzen ausgeben.

## 2. Projekt, ausführbares Target und reproduzierbare Session
- G0: Git commit, Dirty-Flag, Skill-Version, Engine Build.version, Editor/Client/Target, CPU/GPU, Render-/FPS-Profil, Map/Startoptionen, LFS, Zeitstempel erfassen. Bei Source-Änderung in separatem kurzen Worktree bauen; nicht alten Build einer anderen Kopie starten. Windows-Zielpfade ermitteln, nicht Nutzerdaten überschreiben.
- Laufkennung zufällig/eindeutig; je Session neuer lokaler Reportordner und Log. Dateien nach Lauf nicht überschreiben. Ein vom vorherigen Commit stammender Bericht ist kein Nachweis. Vorher erwartete Test-IDs und Testszenarien festhalten. QA-Ausgabepfade unter Saved (Git ignore); nur sanitisierten Zusammenfassungsbericht/versionierte Testfixtures committen.
- P70: Automation RunTest Prefix oder explizite mit + getrennte IDs. Beispiel PowerShell (variablenbasiert; keine Engine hier):
```powershell
# $EditorCmd and $Project absolute, verified, build matching commit
# $TestGroup is a registered prefix, $RunDir is UNIQUE per run
$report = Join-Path $RunDir 'AutomationReport'
$log = Join-Path $RunDir 'UE.log'
& $EditorCmd $Project "-ExecCmds=Automation RunTest $TestGroup;Quit" "-ReportExportPath=$report" "-abslog=$log" "-unattended" "-nopause"
$rc = $LASTEXITCODE
# Validate report/log against expected IDs; do not treat $rc alone as PASS.
```
CLI von installierter Version bestätigen. Für ungerenderte reine Tests optional -nullrhi; für Screenshot/Grafik/visuelles Gameplay ausdrücklich nicht. Keine automatische pauschale Beendigung anderer Editorprozesse. Prozess-Timeout via eigener Process-ID mit dokumentierter Obergrenze; Ergebnis TIMEOUT/FAIL. Ein "Quit" im Befehl, das vorherige Tests abbricht, ist kein Erfolg. -ResumeRunTest setzt laut P70 einen passenden Report voraus, unterbrochene Fälle bleiben Fehler; für neue Nachweise separate frische Session.

## 3. Tatsächliche Testlogik
**Unit/Automation:** P74 beschreibt Makros simple/complex und testabhängige Flags. Kleine reine Funktionen (ID-Map, Reward, cooldown, Input-Übergang, Epoch) testen; bei Engineobjekten Lebensdauer, World-Kontext, Cleanup und Testfilter prüfen. Beispiel Testname GameBlamer.Types.WeaponContract ist nur dann erwarteter Test, wenn die Klasse tatsächlich existiert. Kein Test, der lediglich true zurückgibt, statische Flags kontrolliert oder Mock mit sich selbst vergleicht. Positive und negative Gegenprobe, z.B. falsche WeaponId muss abgelehnt werden.

**World Functional Test:** P25. PrepareTest/StartTest bzw. lokal verifizierter Lifecycle: map/character/controller, collision & inputs loaded; initialer Save/Seed/RunState; Stepper mit zeitbasierter Sequenz; pro Schritt Assertions an realen Actors, deadline; EndResult und Cleanup. Keine Teleports über alle schwierigen Stellen als "Playtest". Für isolierte Situationen ist Teleport/Spawn am Fixture legitim; für vollständige Runde reale physische Bewegung + Treffer. Testfälle isoliert, bei Fail ursprüngliche QA-Daten erhalten.

**Input:** P62 beschreibt InjectInputForAction inklusive Modifiers/Triggers. Für Action-Injection echte UInputAction und lokale PlayerSubsystem-Verfügbarkeit, kontinuierliche Werte über definierte Zeit liefert Engine-Trigger; Release/Cancel explizit. Dieser Pfad überspringt reale FKeys, Mapping-Device-/Focus-Probleme separat prüfen. Für Keyboard-/Mouse-EndToEnd kann Automation Driver (P75) passend sein; dessen dokumentierte Funktion nicht ungeprüft als physische Controller-Simulation bezeichnen. Bei Legacy Input einen testbaren Intent-Layer und separate tatsächliche Keyboard/Gamepad-Prüfung. Bei Gamepad-Besitz und physischer Prüfung ohne Mensch: technisch automatisierte Tests PASS, hardwareabhängiger Fall bleibt NOT RUN.

**Reproduzierbarer Stepper:** Aktion bei Zeit t in GameTime, reale Frames fortschreiten lassen; Sequenz mit t, ActionValue, Duration, ExpectedState; beim Warten immer Deadline. Spielerposition, velocity, camera bounds, grounded, active attack IDs, HP/Energie, RunState, RewardLedger und Actorcounts messen. Bei 30/60/120 und künstlichem Hitch gleiche Zeitfolge, Toleranzen vorher definieren. Feste Simulationsschritte können Deterministik approximieren, beweisen aber keine echte Engine-Deterministik.

## 4. Report-Gate (P69/P70)
Dokumentierte Logmuster Test Started. Name={...} Path={...}, Test Completed. Result={...}. Name={...} Path={...}, mit abschließender TEST COMPLETE EXIT CODE. Der genaue native JSON-Bericht kann je Engine-Version andere Felder haben; mit lokalem Export prüfen. Behalten: original report, Log, erwartete Test-IDs, Prozesstod und echte Exit-/Test-Codes. Kein Pseudo-Erfolg durch fehlende Tests oder stale Ergebnisse.
Der Skill liefert scripts/check_ue_test_log.py, einen **konservativen Offline-Prüfer des dokumentierten Logmusters**. Er akzeptiert nur explizit positive Resultate, genau einen Start/Abschluss je ID in einer Session, ein eindeutiges Abschluss-Signal, keine fehlenden erwarteten Tests, keinen unerwarteten Fehler und Prozesscode 0. Bei anderem Format Anpassung an reale UE-Logs und neue Fixture nötig; nicht blind Pass-Strings in Logs hinzufügen. Das Tool allein validiert weder Herkunft/Frische, noch tatsächliche Assertions. Beispiel (synthetische Fixture, niemals als Engine-Artefakt verwenden):
```text
python scripts/check_ue_test_log.py --self-test
python scripts/check_ue_test_log.py --log <frisches UE.log> --expected GameBlamer.Types.WeaponContract --process-exit 0
```
Für Reporting zusätzlich JSON/Warnungen/Fail-Events prüfen. Erwartete IDs vor Lauf fixieren, bewusst einen negativen Test auslösen (separate Session), dessen Failure erkannt werden muss. Bei NullRHI darf mechanische Testabnahme möglich sein, nie Renderabnahme.

## 5. Visuelle QA und Standalone
P73: Screenshot-Functional-Tests mit konsistenten Kamera-/Renderbedingungen und Vergleichstoleranzen. Neue Baseline nie automatisch akzeptieren. Capture: eigener tatsächlich gerenderter Level, Debug-Overlay für Muzzle/Hitbox/Plane optional, feste Bildschirmformate, Pixel-Look on/off, 4 typische Momente (Lauf, Sprung, Treffer, Arena). Bei Rendering auf schwarzem Bild o. fehlendem UI ist Test FAIL. Vergleich nicht auf Bitidentität bei Temporal-AA bestehen; Testziele definieren: Plattformkante, sichtbare Projektilgröße, Silhouette, Health, HUD-Kontrast, stabile Kamera und keine Verdeckung. Screenshots zusätzlich wirklich ansehen; ein erzeugtes Bild ist keine Sichtprüfung.
Gauntlet (P71/P72) optional, überwacht bereits vorhandene Builds; erzeugt sie nicht. Für M1 simpler Standalone-Start mit RuntimeTestController oder Functional-Test-Map, echter Loop und Log; erst bei Bedarf zusätzliche Gauntlet-Infrastruktur. Packaged Development Build separat starten, Eingang, Checkpoint, Tod, Boss, Reward, UI-Abbruch/Wiederaufnahme, Save-Load, fehlende Referenzen. Bei Tests an packaged Build Testcontroller nur Dev/QA einschalten, nicht unverifiziert im Shipping-Build.
Unreal Insights/stat-Profiling laut ue59-production.md. CSV: relative Framezeit, p50/p95/p99, Max, GPU/Game/Render, Actorcount, Memory, Auflösung/RHI/Settings, Abschnitt-ID. Zielwerte vorab setzen, nicht nachträglich Ausreißer verschweigen. Leeres Bild unter NullRHI ist kein GPU-Test.

## 6. Qualitative Abnahme mit Dennis
Menschliche Erstspieler-Aufgabe: Start ohne Erklärung, erste Stage, Boss ohne Spezialwaffe, Tod/Retry, Waffenerklärung und Auswahl. Beobachtungen respektvoll, freiwillig; nicht behaupten Mensch habe getestet, wenn Agent allein ausgeführt hat. Frage nach Steuergefühl, Gefahrenerkennbarkeit und Wiederholungswunsch erst nach dem Durchlauf. Erfasst Gerät/Erfahrung/Modus, Ursachen statt nur Siegquote. A/B-Szenarien möglichst Reihenfolge wechseln, kleine Stichprobe kennzeichnen. Hilfsmodi gleichwertig. Testdaten keine privaten Screens oder Secrets auf GitHub.
