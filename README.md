# GameBlamer-MegaMan-GameDesign-Skill

Version **0.2.0** · Forschungsgrundlage für Dennis / GameBlamer und lokale KI-Agenten (Qwen via LM Studio).

Ziel: die Designentscheidungen der gesamten Mega-Man-/Rockman-Familie systematisch erforschen und überprüfbare Prinzipien für ein eigenes, visuell und inhaltlich eigenständiges Action-Spiel gewinnen. Keine Kopie und kein offizielles Capcom-Projekt.

## Start
- Agent: [SKILL.md](SKILL.md) zuerst lesen.
- Recherche: [Katalog](research/catalog.tsv), [Methodik](research/methodology.md), [Quellen](research/sources.md).
- Qwen: [Agent-Vertrag und Ladeplan](exports/qwen-lm-studio.md).
- UE5: [Implementierungsleitfaden](engine/unreal-engine-5.md).
- Prüfen: `python scripts/validate.py`; Modulauswahl z. B. `python scripts/select_context.py classic movement boss qa`.

## Stand
v0.2.0 ergänzt drei umfangreiche, quellenbasierte Einzelanalysen samt Vergleich, 16 Designregeln und einem generischen Zustandsgraph-Validator. Katalog: 124 Einträge, 3 researched, 43 preliminary, 78 queued, 0 verified. Kein eigener Spieltest und keine empirischen Physikmessungen. Katalog und regionale Fassungen noch nicht vollständig abgeglichen. Arbeitsstand pro Titel: queued (inventarisiert), preliminary (qualitative Ersthypothese), researched (vertiefte dokumentengestützte Analyse ohne empirische Spielmessung), verified (quellengeprüft mit eigener Analyse und ausgeführtem Prüfprotokoll).

## Vertiefte Classic-Analyse
- [Mega Man 1](research/classic/CL01-mega-man.md)
- [Mega Man 2](research/classic/CL02-mega-man-2.md)
- [Mega Man 3](research/classic/CL03-mega-man-3.md)
- [Vergleich](research/classic/early-comparison.md) · [16 Regeln](rules/classic-early.md) · [Testprotokoll](tests/classic-early-protocol.md)
- Qwen: `python scripts/select_context.py cl02` oder `python scripts/select_context.py classic-early qa`.

## Roadmap
1. Klassische Hauptreihe (1–3 vertieft; als nächstes 4–6): pro Titel einen quellengeprüften Steckbrief und Vergleich von Kernmechanik, Schwierigkeit und Progression.
2. X, Zero, ZX: Mobilität, Kampfstile und Fortschritt; Unterschiede und Gegenbeispiele.
3. Legends, Battle Network, Star Force und Nebenreihen: genreübergreifende Erkenntnisse und Grenzen des Transfers.
4. Nebenprodukte, regionale Varianten, Remakes und Neuauflagen: Katalogabgleich, keine Doppelzählung.
5. Originales Projektbriefing, mechanischer Prototyp, automatisierte Tests und Playtests. Erst dann eine vertikale Demo.

Markennamen werden ausschließlich zur sachlichen Identifikation der Forschungsreferenzen verwendet; alle eigenen Spielinhalte müssen originell sein.
