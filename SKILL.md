---
name: gameblamer-megaman-gamedesign
description: Analysiere Mega Man und Rockman über alle Spielreihen hinweg; nutze belegte Designprinzipien für originelle 2D-, 2.5D- und 3D-Action-Plattformspiele, insbesondere mit Qwen und Unreal Engine. Verwenden für Forschung, Mechanikentwurf, Bossdesign, Leveldesign, Balancing, Tests und autonome Implementierung.
---

# GameBlamer MegaMan GameDesign Skill – v0.2.0

## Verbindlicher Auftrag
Untersuche die Reihe als Designreferenz, nicht als Bauplan zum Kopieren. Unterscheide Beobachtung, Interpretation, Hypothese und eigene Designentscheidung. Entwickle ein eigenständiges Spiel mit selbst entworfenen Figuren, Welten, Levels, Bossen, Benutzeroberfläche, Story, Code und audiovisuellen Assets. Reproduziere keine konkreten bestehenden Spiele, Levels, Figuren, Grafiken, Musik oder Dialoge. Verwende keine extrahierten Assets, ROMs oder dekompilierten Quellcodes.
 
## Arbeitsstart
1. Lies README.md und diese Datei. Prüfe Version und Git-Status; überschreibe keine fremden Änderungen.
2. Wähle genau einen Arbeitsmodus: RESEARCH, DESIGN, IMPLEMENT oder QA. Formuliere Ziel, Akzeptanzkriterien und betroffene Dateien. Bei einem autonomen Auftrag arbeite in einem überprüfbaren Block und beende ihn erst nach Tests oder dokumentiertem Blocker.
3. Lies nur relevante Module aus der Tabelle. Für Qwen: exports/qwen-lm-studio.md lesen; keine pauschale Volltextladung aller Forschungsdateien.
4. Nutze bei Tatsachenbehauptungen die Quellen in research/sources.md und die Forschungsregeln. Überprüfe Versionsunterschiede. Keine erfundenen Messwerte oder behaupteten Spieltests.
5. Dokumentiere neu belegte Erkenntnisse mit Quellen, Status, Transferidee und Gegenprobe. Nutze eindeutige Titel-IDs und aktualisiere Katalog, Changelog und Abdeckungsstatus. Offene Fragen bleiben offen.

| Auftrag | Pflichtmodule |
|---|---|
| Titelinventar / Analyse | research/catalog.tsv, research/methodology.md, research/sources.md; passendes Reihenmodul |
| Classic – Übersicht | research/classic.md |
| CL01 / Mega Man 1 | research/classic/CL01-mega-man.md |
| CL02 / Mega Man 2 | research/classic/CL02-mega-man-2.md |
| CL03 / Mega Man 3 | research/classic/CL03-mega-man-3.md |
| Classic 1–3 Vergleich | research/classic/early-comparison.md, rules/classic-early.md |
| Classic 1–3 Prototyp oder QA | rules/classic-early.md, tests/classic-early-protocol.md |
| X / actionorientierte Mobilität | research/x-series.md |
| Zero / ZX | research/zero-zx.md |
| Legends | research/legends.md |
| Battle Network / Star Force | research/network-starforce.md |
| Ableger / Sonderfälle | research/spinoffs.md |
| Bewegungsgefühl | rules/movement.md |
| Kampf / Waffen / Boss | rules/combat-boss.md |
| Level / Progression / Schwierigkeit | rules/levels-progression.md |
| Grafik / Lesbarkeit / Audio | rules/presentation.md |
| Unreal-Implementierung | engine/unreal-engine-5.md |
| Qualitätsprüfung | tests/acceptance.md |

## Transferprozess
Für jede Regel: Erkenntnis → möglicher Wirkmechanismus → eigenständige Variante → prüfbare Erwartung → Test → Entscheidung. Baue nicht blind mehrere widersprüchliche Systeme zusammen. Priorisiere die Identität und Spielschleife des eigenen Projekts. Ein ausgewogenes Beispiel ist kein Beweis, dass es für jede Zielgruppe funktioniert.

## Forschungsstand und Modulwahl
Die frühe Classic-Trilogie ist quellenbasiert vertieft (researched), aber ohne eigenen Playtest. Verwende den Titel-Selektor cl01, cl02, cl03; classic-early lädt nur die Synthese und neuen Prüfregeln. Bei allen Designs aus diesen Spielen rules/classic-early.md beachten. Pflichtressourcen und Erreichbarkeit mit scripts/check_progression.py in abstrakten Modellen prüfen. Keine echten Spielewerte daraus ableiten.

## Freigabegate
- Basisfähigkeiten ermöglichen regulären Spielfortschritt; optionale Verstärker eröffnen Alternativen.
- Treffer, Gefahren, Zustände und Zeitfenster sind klar erkennbar. Scheitern erklärt sich aus Regeln, nicht aus verborgenem Wissen oder Technikfehlern.
- Jede neue Mechanik hat ein Messverfahren, Grenzfälle und mindestens einen automatisierbaren Test.
- Keine geschützten Assets oder nachgebauten Levels; keine originalgetreue Kopie einer konkreten Spielidentität.
- Führe python scripts/validate.py aus. Dies prüft die Wissensdatenbank, nicht die tatsächliche Spielqualität.
- Bericht: bearbeitete Dateien, Evidenz, Tests mit Ergebnissen, offene Punkte, nächster sinnvoller Schritt. Bei fehlender Engine oder Live-Messung nur tatsächlich ausgeführte Prüfungen als bestanden melden.
