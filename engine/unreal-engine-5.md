# Unreal Engine 5 – Implementierungsverfahren
Engine-Version und lokale Toolchain vor Änderungen prüfen (bei Dennis UE 5.9 als erwartete, nicht verifizierte Zielversion). 2D/2.5D und 3D sind Alternativen, keine beschlossenen Anforderungen.

1. Graybox: origineller Testparcours mit neutralen Shapes. Für 2.5D Bewegungsebene festlegen, perspektivische oder orthografische Kamera nach Test wählen.
2. Eingaben: Enhanced Input mit Aktionen Move, Jump, Attack und einer projektspezifischen Fähigkeit; Tastatur/Gamepad, Rebinding. In bestehendem Projekt vorhandene Input-Mappings berücksichtigen.
3. Architektur: Bewegungslogik, Health/Damage, Attack/Ability, Gegnerzustände und Fortschritt getrennt halten. Data Assets für Tuning, keine hardcodierten Werte in wiederholten Komponenten.
4. Gegner und Boss: reproduzierbare Zustandsübergänge und Daten für Telegraphing; ein Boss mit eigenen Angriffsmustern, kein Serienklon.
5. Level: Graybox-Module mit eindeutigen IDs, spawn/checkpoint validation, Neustart ohne verlorene Eingaben. Ein Miniboss oder Boss erst nach Bewegungstest.
6. Automatisierung: Tests für Jump-/Land-Transitions, Treffer einmal pro Ereignis, Cooldown, Save/Load, Checkpoint und Dead-End-Freiheit. Functional Tests für Controller-Menü und komplette Kernschleife.
7. Verschiedene Bildraten testen; geskriptete Eingabesequenzen zeitbasiert ausführen. Profilierung auf Zielhardware, keine FPS-Garantien ohne Messung.
8. Build- und Testlogs archivieren. Wenn Engine nicht verfügbar, nur statische Tests melden und einen exakten lokalen Testauftrag ausgeben. Keine erfundene Kompilierung und keinen Build als getestet ausgeben.
