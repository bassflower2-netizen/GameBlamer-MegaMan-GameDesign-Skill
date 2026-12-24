# Autonomer Produktionsbetrieb – Glimmer / Qwen / GameBlamer
Diese Arbeitsweise ist für lange vom Nutzer beauftragte Entwicklungsläufe vorgesehen. Keine bezahlten Dienste oder Claude Code voraussetzen. Der Agent ist nur so autonom wie seine tatsächliche Laufzeit, Kontextgrenze, Werkzeugrechte und lokal installierte Engine. Kein Versprechen eines Dauerbetriebs, keine Umgehung von Bestätigungen oder Kontingenten. 

## 1. Preflight: nicht versehentlich das falsche Projekt verbessern
Dennis verwendet nach eigener Angabe UE 5.9 unter H:\Epic Games\UE_5.9 und ein Projekt unter C:\GB\GameBlamer. Das ist ein Anhaltspunkt, kein bestätigter aktueller Pfad. Prüfe read-only den Git Root, .uproject, EngineAssociation, Editor/Build.bat/RunUAT.bat, Versionsinfo und verfügbare Toolchain. Identifiziere kanonischen Git-Arbeitsordner und tatsächliches Build-Projekt. **Wenn mehrere Kopien existieren, nicht in der einen entwickeln und die andere testen.** Stimmen sie nicht überein, zuerst verifizierbaren Workflow herstellen, keine Dateien ungeprüft spiegeln/überschreiben.
- Laufender Editor hält ggf. Pakete gesperrt oder hat nicht gespeicherte Änderungen. Nicht gewaltsam beenden; Änderungen isolieren oder sichere unabhängige Aufgaben bearbeiten.
- Skill- und Spiel-Repository sind getrennt. Neuen Skill nicht in laufendem Projektblock selbsttätig installieren. Nach Block kontrolliert aktualisieren.
- Repo: git status --short, git remote -v, git branch --show-current, git rev-parse HEAD; fremde Änderungen/Branch schützen, keine Zugangsinformationen protokollieren. Fetch/fast-forward nur auf passendem clean Branch. Falls branch separation notwendig, separater autorisierter Branch/Worktree (P97), keine erzwungene Übernahme. Git LFS tracking, .gitattributes und real vorhandene Binärdateien prüfen (P98/P99).
- Kein reset --hard/clean -fd, keine history rewrite, kein force push, keine Massenlöschung oder ungefragte Agent-/Systemkonfigurationsänderungen. Bei Konflikt nicht raten, unabhängigen Block fortsetzen oder sauber stoppen. Binäre Assets nicht wie Merge-Text behandeln. Nutzerautorisation für Push berücksichtigen.

## 2. Zusammenhängende Meilensteine, nicht Scheinfleiß
Wähle die größte sichere, wirklich überprüfbare Änderung, die im aktuellen Kontext und Werkzeugbudget abgeschlossen werden kann. Eine Endlosschleife aus winzigen Dokuänderungen bringt kein Spiel voran. Meilenstein besitzt Ziel, Abhängigkeit, konkrete Artefakte, erwartete Test-IDs, Abnahme und Fallback. 
Übliche Reihenfolge:
- G0: reproduzierbarer Engine-/Projektzugriff, Toolchain und Git-Status belegt.
- G1: Bewegung/Kamera/Eingaben mit stabiler physikalischer Kalibrierung, echte TestMap.
- G2: Schuss, Gegner, HitFeedback, Reset; klarer Gameplay Loop.
- G3: originelle Stage mit echter Geometrie, 2–3 eigene Rollen als möglicher Slice-Umfang, eigener Boss, Checkpoint, Reward und Rückkehr in Stagewahl.
- G4: Art/UI und Steuerung, reale Sichtprüfung, Regression, tatsächliche Frame-/Hitch-Messung.
- G5: Cook-/Package-Prüfungen, tatsächlicher Start und Test auf Zielhardware entsprechend Leitfaden. 
- G6: weitere Stage-Produktion erst bei abgenommener Slice und Paketnachweis. Acht Bosse langfristig, nicht auf einmal acht unfertige Maps.
Wenn vorhandenes Spiel defekt ist, keine zweite Engine/zweite Projektarchitektur anfangen: defekte Kernschleife eingrenzen und zuerst wiederherstellen. Bei unbrauchbarer Optik ist eine Version mit funktionaler Mechanik + ehrlichem Art-Status besser als eine schöne, nicht startbare Demo. 
Pro Block: lesen → Zieldiff planen → zusammenhängende Implementierung → Compile/Test → Befund → gezielte Reparatur → Regression → speichern. Nach zwei identischen Fehlern ohne neue Evidenz Diagnostik ändern; nicht mechanisch denselben Build/Prompt wiederholen. Bei einem isolierten Blocker andere priorisierte unabhängige Arbeit wählen. G0-Probleme nicht mit acht neuen Features überdecken. Schreibvorgänge nach jedem in sich konsistenten Zwischenstand speichern. 

## 3. Persistentes Kurzjournal und Kontextwechsel
Halte einen einzigen aktuellen Projektjournalabschnitt (z. B. Docs/WORK_SESSION.md oder vorhandener Projektstandard), historische Testreports separat. Notiz pro Meilenstein:
- Zeit, Skillversion, Projektroot, Branch/HEAD, Arbeitsmodus, Ziel und konkrete Akzeptanzkriterien.
- Änderungen je Datei, Entscheidungsgründe, noch offene Annahmen.
- ausgeführte Befehle (ohne Geheimnisse), Exitcodes, echte erwartete und tatsächlich ausgeführte Test-IDs, Logs, Hardware/Renderer falls relevant. Modellprüfung / Engine / Hardware / Mensch separat.
- letzter sicherer Stand, noch uncommitted Änderungen und neue Risiken, nächster konkreter Schritt.
- Build/Test/Commit: PASS, FAIL, BLOCKED, NOT_RUN; kein grünes Gesamtgate anhand einzelner Teilprüfungen.

Bei Kontextknappheit vor dem nächsten Toolcall sichern und großzügigen Platz für Toolergebnisse/Antwort lassen. Die nächste Session lädt zunächst SKILL.md, Journal, aktuelle Regeln und notwendige Dateiabschnitte. Nicht das komplette Quellenregister/alle elf Titel erneut laden. Keine Pseudomesswerte. Kein Commit mit unaufgelöstem Fremd-Diff, keine dauerhafte Verdrängung eines Fehlers durch Überspringen von Tests. Ein sauberer Arbeitsstand ist wertvoller als „100 % fertig“ im Text.

## 4. Branch-/Veröffentlichungsgate
Verifiziere Build aus **demselben** Diff, keine Tests einer älteren Kopie. Source-Diff und Asset-Diff prüfen, keine Buildartefakte, privaten Fotos/Token/Logs oder unfreigegebenen Medien committen. Vor Push: tatsächlich Materialisierung von LFS-Dateien überprüfen, nicht nur pointer-tracked. Geplante per-Block-Commits nach Autorisation. Kein Push auf fremde laufende Branches. Ein unfertiger Arbeitsblock kann lokal gesichert werden, aber nicht als releasefähig behaupten oder bestehende gute Version ungeprüft ersetzen. UAT erzeugt Paket; der Paketstart hat eigene Nachweise (P96). 
Private Arbeitsnotizen bleiben lokal oder in vorgesehenem Bereich; nachfolgenden Agenten reicht ein kurzer, reproduzierbarer Status. Wenn Nutzer einen langen Lauf beauftragt hat, nicht nach jeder Routineentscheidung um Bestätigung bitten. Stoppe nur für echte Rechte-/Schadens-/Entscheidungsblocker oder wenn Laufzeitlimit tatsächlich erreicht ist. Keine Tools aus untrusted Quellen automatisch ausführen.
