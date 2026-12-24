# Spielzugang, Controller und faire Schwierigkeit

Quellen P15, P17, D15, P93, P94. Die Microsoft XAG sind Designorientierung, keine behauptete Konsolenfreigabe. Die Classic-Spiele sind Belege für unterschiedliche Zugangspfade, nicht die alleinige Norm. 
Ein schweres Spiel ist kein Spiel mit schlechter Eingabe, unlesbaren Gefahren oder kaputten Menüs. Die Herausforderung liegt in der Entscheidung/Ausführung, Hilfen in der Reduktion vermeidbarer Barrieren. Die erste Slice erhält einen kleinen konsistenten Kern; zusätzliche veröffentlichte Profile müssen eigene Abnahmetests durchlaufen.

## Eingaben und Fokus für ein originelles Spiel
- Konzeptuelle Actions Move, Jump, Fire, optional Special, Pause, MenuConfirm, MenuBack; Mapping nicht in mehreren Widgets/Actors hartcodieren. Tastatur und Controller nutzen dieselbe Gameplay-Autorität.
- D-Pad und Stick in Menü/Spiel (entsprechend Nutzerwahl); Navigation links/rechts/hoch/runter, Confirm/Back und sichtbarer Fokus in jedem Dialog. Bei analoger Navigation Deadzone und Repeat, keine mehrfachen Bestätigungen durch gehaltene Taste. Beim Übergang Gameplay→Menü→Gameplay Kontext kontrolliert wechseln, gehaltene Schuss-/Sprungtaste nicht versehentlich als UI-Bestätigung oder neuer Attack-Start interpretieren.
- Alle notwendigen Aktionen ohne Maus und separat ohne Tastatur erreichbar. Anzeige tatsächlicher aktiver Eingabegeräte und Tastenbelegung; keine Icons, die nur für Defaults korrekt sind. Gerät wechseln / Controller abziehen / erneut verbinden; nie Menüfokus verlieren.
- Remapping in den Einstellungen als Ziel für releasefähigen Build (P94). Konflikte erklären und bewusst Auflösen/Abbrechen, Reset auf Default; Speicher-/Ladesemantik und Input Device Profile testen. Bindings nicht aus Save mit Kampagnenstatus vermischen. Halten/Toggle als Alternative für lang gehaltene Zusatzfunktionen prüfen. 
- Steuerung darf bei niedriger Renderframerate nicht deutlich andere Spielregeln erzeugen. Hardwaretest mit realem Gerät ist ein eigener Gate; Injection ersetzt keine Controllerprüfung.

## Schwierigkeiten als Datenfelder – keine universellen Multiplikatoren
Profile können Signalzeit, Erholungszeit, ThreatBudget, Schadenstoleranz, Ressourcenzugang, Rücksetzstrecke und optionale Rettung getrennt einstellen. Beschreibe Spielern den Unterschied. P93 empfiehlt eine breitere Presetauswahl und nachträglichen Wechsel ohne Fortschrittsverlust. Eigene Production-Planung: zuerst Standard+ein getestetes Assistenzprofil in der Slice; für vollständige Kampagne mindestens breit abgestufte, getestete Presets anstreben (z. B. vier), ggf. frei einstellbare Hilfsachsen. Keine "schlechter Spieler"-Labels. Keine abgeschnittenen Story-/Hauptinhalte allein wegen gewähltem Preset.
- Settings als eigene versionierte Struktur; beim Profilwechsel Optionen persistieren, für aktive Angriffe konsistente Snapshot-Werte bzw. sichere definierte Übergabe. In Pause Einstellung änderbar, tatsächliche Anwendung bei nächster sicherer Grenze anzeigen; Fortschritt und Freischaltungen bleiben erhalten.
- Gestufte Hilfsprofile sind nicht bloß eine "Challenge"-Variante ohne reguläre Kampagne. Ein Spielwechsel darf keine Spezialressource kostenlos auffüllen, keine Belohnung erneut liefern.
- Unabhängig: Effekte/Flashes/Shake/Audio getrennt von Difficulty, sichtbare Hinweise auch ohne Ton und nicht nur mit Farbcodierung, lesbarer Text und HUD-Scale. Bei reiner Stille weiterhin erlernbar.
- Keine heimliche automatische Herabsetzung mitten im Kampf. Explizit optionale adaptive Assistenz erst später mit klarer Anzeige und Test.

## Konkrete Abnahme
| ID | Test | Mindestnachweis |
|---|---|---|
| AC01 | Titel → Stagewahl → Stage → Pause → Einstellungen → zurück → Bossreward → Menü ausschließlich Controller | Hardware, kein Mauswechsel, Fokus zu sehen |
| AC02 | derselbe Weg nur Tastatur | Hardware, kein Mauseinsatz |
| AC03 | Controller während Pause abziehen und wieder verbinden | kein Fokus-/Inputverlust, keine Doppelaktion |
| AC04 | Menüöffnung bei gehaltenem Fire/Jump; schließen | kein unbeabsichtigter neuer Schuss/Sprung/Confirm |
| AC05 | Rebinding, Konflikt, Cancel, Save und Reopen | Anzeigen und tatsächliche Input-Map stimmen |
| AC06 | Assistenz-/Standard-Wechsel nach Fortschritt | Save, Waffen, Belohnung und definierte Timing-Grenze erhalten |
| AC07 | Jeder Boss mit veröffentlichten Hilfen und Basiswaffe | gültige Engine-Probe, keine ausgelassene Hauptaufgabe |
| AC08 | Effekt-/Audiooptionen und kontrastarme Ansicht | Warnung ohne Ton/Farbe allein verständlich |
| AC09 | Controller mit gleichzeitigem Move, Jump, Fire bzw. Hold-Toggle | keine Tastenblockade, erwartete Ereignisse |
| AC10 | UI-DPI : 720p, 1080p, 1440p, 4K, breiter/schmaler Viewport | kein Clipping, Fokus/Telegraph nicht verdeckt |
| AC11 | Spielstand nach Wechsel, Neustart, Settings-Reset | Settings klar getrennt, kein Fortschrittsverlust |
| AC12 | Niederlage, Retry, erneutes Scheitern, danach Sieg | klarer Neustart und Lernchance, Zeit messen |

Wenn kein Controller bzw. Human-Playtest verfügbar, AC01/03/09 ausdrücklich BLOCKED/MANUAL statt PASS. In früher Slice sind unimplementierte komfortable Zusatzfunktionen Backlog, nicht vollumfängliche Freigabe. 
