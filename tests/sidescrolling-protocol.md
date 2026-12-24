# Abnahmeprotokoll – Sidescrolling und Classic-Full

Status dieses Repos: synthetische Python-Prüfung, keine UE-Playtests. Diese Checkliste ist für die später lokal ausgeführte UE5-Graybox. Alle Parameter sind eigene Tuningwerte. Vorher Video/Log, Konfiguration, Version, Eingabegerät und FPS-Aufzeichnung vereinbaren.

| Test | Aktion | Erwartung / Messung |
|---|---|---|
| SC01 | Lauf 10 s rechts, dann links, stoppe mehrfach, kurze Richtungswechsel | kontinuierliche Kamera, Look-ahead wechselt erst stabil, maximale Abweichung und Nachlauf protokollieren |
| SC02 | springe mehrfach, falle, lande auf anderer Höhe | stabile Horizontsicht, erkennbare Landefläche, kein Nachschwingen |
| SC03 | jeweils 30/60/120 FPS plus Frame-Spike, gleiche zeitbasierte Inputsequenz | vergleichbare Position, Zustände, Weg- und Angriffszeit innerhalb vorab vereinbarter Toleranz |
| SC04 | Bildschirmformat wechseln und an Enden laufen | legale Bounds, sichere Marge; bei Konflikt Level-/Zoom-Fehler melden |
| SC05 | Gegnergrenze wiederholt überqueren, danach Rückweg | kein Flattern; Spawn-ID und Zustandsfolge stabil |
| SC06 | besiege Gegner, sammle Item, laufe zurück, stirb, lade Checkpoint | deklarierter Respawn, kein doppelter Reward, keine negative/duplizierte Ressource |
| SC07 | Projektil vom Rand, Spieler wendet, mehrere Einschläge | genug Vorwarnzeit, korrekte Treffer und Verfall, kein unsichtbarer unvermeidbarer Treffer |
| SC08 | wechsle in Arena, kämpfe, siegte/sterbe, verlasse Arena | legale Camera Clamp, offene Ausgangsregel, Reset korrekt |
| SC09 | Laufen/Springen/Feuern gleichzeitig, Rebind, Pause, Fokusverlust | genau beabsichtigte Events, keine klemmende Eingabe, keine Tiefe |
| SC10 | alternative Bewegung oder zeitweise Stärke (nur falls gewählt) | Budget, Abbruch, Zeitskalen und Collider korrekt; Basisweg weiter nutzbar |
| SC11 | normaler Modus und angebotene Hilfspresets, leerer Spezialvorrat | reguläres Ende möglich; Unterschiede dokumentiert |
| SC12 | Pixel-Look an/aus, Shake aus, kontrastarme Grafik korrigieren | gleiche Physik, lesbare Treffer, Gefahren und Plattformen |
| SC13 | optionale Abzweigung entdecken und zurücklaufen | sichtbarer Hinweis, Rückweg, Persistenz |
| SC14 | künstlicher Hitch, Pause, Teleport und Respawn | Kamera und aktive Zustände neu initialisiert, kein Blindtreffer |
| SC15 | freiwillige Erstspieler sehen neutralen Parcours ohne Vorwissen | Fehlertyp, Wiederanlaufzeit, Reaktionszeit und Feedback; keine erfundenen Daten |
| SC16 | Stage samt Boss, Belohnung, Auswahl und erneutem Start | komplette Kernschleife; Boss ist eigenständig, Basiswaffe genügt |

Automatisierte Vorprüfung des abstrakten Vertrags: python scripts/check_camera_contract.py --self-test. Außerdem python scripts/check_progression.py --self-test. Python-Tests bestätigen ausschließlich die definierten Modelle. Sie prüfen weder Renderer, Engine-Physik, tatsächliche FPS noch Spielspaß. In UE5 Functional Tests (P25) für SC01–SC14, SC16 entwickeln; SC15 benötigt freiwillige Menschen. Reale Ergebnisse und Testmethoden separat versionieren.
