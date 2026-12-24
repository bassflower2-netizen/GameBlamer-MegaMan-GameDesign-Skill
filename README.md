# GameBlamer-MegaMan-GameDesign-Skill

Version **0.1.0** · Forschungsgrundlage für Dennis / GameBlamer und lokale KI-Agenten (Qwen via LM Studio).

Ziel: die Designentscheidungen der gesamten Mega-Man-/Rockman-Familie systematisch erforschen und überprüfbare Prinzipien für ein eigenes, visuell und inhaltlich eigenständiges Action-Spiel gewinnen. Keine Kopie und kein offizielles Capcom-Projekt.

## Start
- Agent: [SKILL.md](SKILL.md) zuerst lesen.
- Recherche: [Katalog](research/catalog.tsv), [Methodik](research/methodology.md), [Quellen](research/sources.md).
- Qwen: [Agent-Vertrag und Ladeplan](exports/qwen-lm-studio.md).
- UE5: [Implementierungsleitfaden](engine/unreal-engine-5.md).
- Prüfen: `python scripts/validate.py`; Modulauswahl z. B. `python scripts/select_context.py classic movement boss qa`.

## Stand
v0.1.0 ist ein Startbestand: Titelkatalog, erste qualitative Vergleichsanalysen und abgeleitete Testregeln. Keine Behauptung einer vollständigen Einzeltitel-Tiefenanalyse oder praktisch gemessener Spielphysik. Der Katalog soll erweitert und um Varianten, mobile Veröffentlichungen, Sammlungen und regional dokumentierte Titel bereinigt werden. Unveröffentlichte Titel separat behandeln. Arbeitsstand pro Titel: queued (inventarisiert), preliminary (qualitative Ersthypothese, keine abschließende Analyse), verified (quellengeprüft mit eigener Analyse und ausgeführtem Prüfprotokoll).

## Roadmap
1. Klassische Hauptreihe: pro Titel einen quellengeprüften Steckbrief und Vergleich von Kernmechanik, Schwierigkeit und Progression.
2. X, Zero, ZX: Mobilität, Kampfstile und Fortschritt; Unterschiede und Gegenbeispiele.
3. Legends, Battle Network, Star Force und Nebenreihen: genreübergreifende Erkenntnisse und Grenzen des Transfers.
4. Nebenprodukte, regionale Varianten, Remakes und Neuauflagen: Katalogabgleich, keine Doppelzählung.
5. Originales Projektbriefing, mechanischer Prototyp, automatisierte Tests und Playtests. Erst dann eine vertikale Demo.

Markennamen werden ausschließlich zur sachlichen Identifikation der Forschungsreferenzen verwendet; alle eigenen Spielinhalte müssen originell sein.
