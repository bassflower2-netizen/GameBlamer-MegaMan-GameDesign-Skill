# Unreal Engine 5 – Implementierungsverfahren
Engine-Version und lokale Toolchain vor Änderungen prüfen (bei Dennis UE 5.9 als erwartete, nicht verifizierte Zielversion). Für andere Projekte bleiben 2D/2.5D und 3D mögliche Alternativen; für Dennis’ aktuelles Projekt gilt der unten definierte 2.5D-Vertrag.

1. Graybox: origineller Testparcours mit neutralen Shapes. Für 2.5D Bewegungsebene festlegen, perspektivische oder orthografische Kamera nach Test wählen.
2. Eingaben: Enhanced Input mit Aktionen Move, Jump, Attack und einer projektspezifischen Fähigkeit; Tastatur/Gamepad, Rebinding. In bestehendem Projekt vorhandene Input-Mappings berücksichtigen.
3. Architektur: Bewegungslogik, Health/Damage, Attack/Ability, Gegnerzustände und Fortschritt getrennt halten. Data Assets für Tuning, keine hardcodierten Werte in wiederholten Komponenten.
4. Gegner und Boss: reproduzierbare Zustandsübergänge und Daten für Telegraphing; ein Boss mit eigenen Angriffsmustern, kein Serienklon.
5. Level: Graybox-Module mit eindeutigen IDs, spawn/checkpoint validation, Neustart ohne verlorene Eingaben. Ein Miniboss oder Boss erst nach Bewegungstest.
6. Automatisierung: Tests für Jump-/Land-Transitions, Treffer einmal pro Ereignis, Cooldown, Save/Load, Checkpoint und Dead-End-Freiheit. Functional Tests für Controller-Menü und komplette Kernschleife.
7. Verschiedene Bildraten testen; geskriptete Eingabesequenzen zeitbasiert ausführen. Profilierung auf Zielhardware, keine FPS-Garantien ohne Messung.
8. Build- und Testlogs archivieren. Wenn Engine nicht verfügbar, nur statische Tests melden und einen exakten lokalen Testauftrag ausgeben. Keine erfundene Kompilierung und keinen Build als getestet ausgeben.

## Verbindlicher Projektpfad ab v0.3.0
Dennis' Ziel: eigenes 2.5D-Action-Plattformspiel, 3D-Modelle mit Pixel-Look, kontinuierliches Follow-Scrolling. Die bereits installierte Engine laut Nutzer: `H:\Epic Games\UE_5.9`. Das ist ein lokaler Windows-Pfad, nicht der Pfad eines Cloud-/Linux-Agenten. Zuerst durch lokalen Zugriff nachweisen, z. B. PowerShell `Test-Path 'H:\Epic Games\UE_5.9\Engine\Binaries\Win64\UnrealEditor.exe'`. Bei fehlendem Zugriff nur Code-/Dokumentprüfung melden; keinen Build vortäuschen.

### Technische Orientierung (P19, P20, P24–P26)
- UE5.9 bietet im Third-Person-Template eine Side-Scroller-Variante (P19). Sie ist ein optionaler Einstieg mit Ebenenbeschränkung und Beispielkameras, kein fertiges Projektdesign. In einem bereits vorhandenen Projekt nicht ungefragt ersetzen; prüfe Version, vorhandene Character-/Camera-Komponenten und Assets.
- X/Z-Bewegungsebene mit Normalvektor (0,1,0) und definiertem Ursprung (P24). Planare Beschränkung auf CharacterMovement prüfen, Projektil-, Knockback-, Root-Motion-, Spawn- und Teleportcode separat validieren. Keine Konflikte zwischen Root Motion und Ebenenvertrag.
- Enhanced Input (P26): eigenes bewegungsbezogenes Action Mapping, Jump, Fire, optional Secondary/Ability, Pause; Menü-Kontext getrennt. Xbox-Controller und Tastatur, remappbar. Stick-Deadzone unabhängig von Kamera.
- Camera Actor oder PlayerCameraManager/Component mit eigenständigem Camera Controller. Weltposition, Look-ahead, Deadzone, Bounds und Reset getrennt als Parameter. Fixe Seitenorientierung, kein freies Orbitieren. Ein Spring Arm ist optional; vermeide versehentliche Kollision/Zoom durch dekorativen Hintergrund. Verwende zeitbasierte Glättung mit klarer Zustands-/Resetlogik; keine pro-Frame-Lerp-Konstante.
- Orthografische Projektion (P20) hält Maßstab unabhängig von Tiefe. Alternativ perspektivische Kamera mit geringer perspektivischer Verzerrung; Screenshotvergleich mit identischer neutraler Szene. Orthografie und Renderer-Einstellungen auf tatsächlicher Hardware prüfen, keine Behauptung identischer Darstellung aller Features.
- Kamera-Volumes und Boss Lock als eigener State, Übergabe atomar, keine versteckten Bildwechsel regulärer Stage. Wenn gegebene Welt-Bounds kleiner als Sichtbreite, zentrieren/maskieren explizit oder Setup ablehnen. Streaming niemals vom Render-Sichtstatus allein abhängig machen.
- Gameplay-Kollisionskanäle für Player, Enemy, Projectile, Hazard, World, Pickup und ggf. OneWay. Dekorative Tiefenebenen nicht blockierend. Sweep für schnelle Geschosse; eindeutige Treffer-ID, TTL und Ereignisregeln. Durchlässige Plattformen separat prüfen.
- Datenorientiert: MovementTuning, CameraTuning, AbilityDefinition, EnemyRole, SpawnZone, CheckpointData, StageDefinition als eigene Datenverträge. Feste eindeutige Gameplay-IDs. SpawnDirector verwendet Raumgrenzen und Hysterese; Checkpoint/Save definiert persistente Daten. Kein Original-Layout, importierter Seriensprite oder kopierte Helden-/Bossfigur.
- Pixel-Look als Präsentationsschicht (Filter/PostProcess oder stilisierte Materialien nach Vergleich); Bewegung, Physik und Treffer bleiben kontinuierliche Weltkoordinaten. Anti-Aliasing, Auflösungs-Skalierung und orthografische Artefakte konkret testen, keine vorgeschriebene Renderer-Einstellung ohne Messung.
- Unreal Functional Test Actor gemäß P25. SC01–SC16 aus tests/sidescrolling-protocol.md operationalisieren; Ergebnis aus echter Engine-Session erfassen. Python-Referenzmodell ist zusätzliche Vorprüfung, nicht Enginecode.

### Meilenstein M1 – Side-Scroller-Vertikalschnitt
Neutraler eigener Parcours: Laufen beidseitig, Sprung, Feuer, eine ungefährliche Einführungsfläche, Plattformvariation, zwei Gegnerrollen, optionaler Abzweig, begrenzte Bossarena, eigener einfacher Boss, Checkpoint/Belohnung/Neustart. Tests: SC01–SC09, SC11–SC14, SC16 in der Engine ausführen; SC10 erst wenn tatsächliche Zusatzfähigkeit existiert. Kein Acht-Bosse-Massenbau vor Basisfreigabe. Unterschiede der Projektvariante, Zielplattform und Farbpallette später in eigenen Design-Dokumenten versionieren.

## Erweiterung ab v0.4.0
Für konkrete UE5.9-Implementierung die detaillierten Module gezielt laden: ue59-gameplay.md (Input, Physik, Collision, Waffen, Gegner/Stage/Save), ue59-production.md (lokaler Preflight, Render, Pipeline, Build/G0–G6). Das kompakte Regelmodul rules/shooter-production.md und tests/shooter-production-protocol.md sind zusätzliche Freigabeverträge. UE5.9-Build und Tests werden erst im tatsächlich zugänglichen Projekt ausgeführt. Vorhandene Animationen/Assets und das Template nicht ungefragt ersetzen; keine Serienassets.
