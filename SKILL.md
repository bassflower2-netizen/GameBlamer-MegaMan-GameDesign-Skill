---
name: gameblamer-megaman-gamedesign
description: Analysiere Mega Man und Rockman über alle Spielreihen hinweg; nutze belegte Designprinzipien für originelle 2D-, 2.5D- und 3D-Action-Plattformspiele, insbesondere mit Qwen und Unreal Engine. Verwenden für Forschung, Mechanikentwurf, Bossdesign, Leveldesign, Balancing, Tests und autonome Implementierung.
---

# GameBlamer MegaMan GameDesign Skill – v0.29.0

## Verbindlicher Auftrag
Untersuche die Reihe als Designreferenz, nicht als Bauplan zum Kopieren. Unterscheide Beobachtung, Interpretation, Hypothese und eigene Designentscheidung. Entwickle ein eigenständiges Spiel mit selbst entworfenen Figuren, Welten, Levels, Bossen, Benutzeroberfläche, Story, Code und audiovisuellen Assets. Reproduziere keine konkreten bestehenden Spiele, Levels, Figuren, Grafiken, Musik oder Dialoge. Verwende keine extrahierten Assets, ROMs oder dekompilierten Quellcodes.
 
## Arbeitsstart
1. Lies README.md und diese Datei. Prüfe Version und Git-Status; überschreibe keine fremden Änderungen.
2. Wähle genau einen Arbeitsmodus: RESEARCH, DESIGN, IMPLEMENT oder QA. Formuliere Ziel, Akzeptanzkriterien und betroffene Dateien. Bei einem autonomen Auftrag arbeite in einem überprüfbaren Block und beende ihn erst nach Tests oder dokumentiertem Blocker.
3. Lies nur relevante Module aus dem Verzeichnis. Für Qwen, Glimmer in Bionic und andere lokale Agenten: exports/qwen-lm-studio.md lesen; keine pauschale Volltextladung aller Forschungsdateien. scripts/prepare_context.py erzeugt bei Bedarf vollständige Themenmodule mit relevanten Quellenauszügen und Zeichenbudget; keine stille Kürzung.
4. Nutze bei Tatsachenbehauptungen die Quellen in research/sources.md und die Forschungsregeln. Überprüfe Versionsunterschiede. Keine erfundenen Messwerte oder behaupteten Spieltests.
5. Dokumentiere neu belegte Erkenntnisse mit Quellen, Status, Transferidee und Gegenprobe. Nutze eindeutige Titel-IDs und aktualisiere Katalog, Changelog und Abdeckungsstatus. Offene Fragen bleiben offen.

## Auswahl für den aktuellen Auftrag
Das vollständige Verzeichnis und die detaillierten Prüfanweisungen stehen in exports/module-index.md. Die Selektoren in scripts/select_context.py liefern die benötigten Pfade. Lokale Agenten laden die zum aktuellen Schritt passenden Module. Große Themen über scripts/prepare_context.py mit --plan und anschließend --part 1, --part 2 usw. vollständig lesen. Zwischen Teilen Ergebnisse und offene Punkte im Projektprotokoll festhalten. Zeichenbudget und Tokenlimit separat behandeln.

- Classic-Forschung über cl01 bis cl11 und classic-depth. Alle elf Haupttitel sind quellenbasiert untersucht. Eigene Playtests stehen aus.
- Eigenes Projekt mit kontinuierlichem Side-Scrolling in UE 5.9, Bewegung in X/Z, eigener lila/pinker Hauptfigur und langfristig acht eigenen Bossen. Pixeloptik von der Physik trennen. Bestehende Projektentscheidungen respektieren.
- Für den ersten Abschnitt prototype und gezielt slice-movement, slice-stage, slice-combat oder slice-art verwenden. Die Reihenfolge G0–G6 steht in engine/ue59-production.md. Zuerst eine eigene Stage mit einem Boss bis zum Spieltest bringen.
- Für Level- und Gegnerarbeit encounter-workshop, stage-box-probe, enemy-implementation, enemy-return, encounter-routes, moving-platforms, cue-visibility, crossing-lab oder boss-decisions nach Bedarf wählen. Die Prüfbrücke ist ein eigenständiges Beispiel.
- Für längere Arbeitsblöcke autonomous-production, für den Nachweis release-evidence und für echte Spielversuche playtest-lab verwenden. Weitere Themen und konkrete Testfall-IDs im Modulverzeichnis nachschlagen.

## Transferprozess
Für jede Regel: Erkenntnis → möglicher Wirkmechanismus → eigenständige Variante → prüfbare Erwartung → Test → Entscheidung. Baue nicht blind mehrere widersprüchliche Systeme zusammen. Priorisiere die Identität und Spielschleife des eigenen Projekts. Ein ausgewogenes Beispiel ist kein Beweis, dass es für jede Zielgruppe funktioniert.

## Abnahme
Die Grundausstattung ermöglicht den regulären Spielfortschritt. Warnung, letzte mögliche Eingabe und sichere Reaktion im tatsächlichen Spiel prüfen. Jede neue Mechanik benötigt Grenzfälle und ein Messverfahren. Die zuständigen Prüffälle aus exports/module-index.md anwenden. Vor einer Skill-Installation python scripts/run_skill_checks.py ausführen. Die portablen C++-Tests und der Browserlauf sind separate CI-Schritte. Für echte Engine-Abnahmen die tatsächlich ausgeführten Tests mit Build, Bedingungen, Ergebnis und offenem Risiko belegen. Modellbeispiele, Build-Erfolg und menschliches Spielurteil getrennt ausweisen. Glimmer verwendet laut Nutzer einen lokalen Snapshot. Bei Updates laufende Arbeiten erhalten, Version und Installation kontrollieren.
