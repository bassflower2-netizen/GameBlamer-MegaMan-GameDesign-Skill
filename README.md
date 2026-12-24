# GameBlamer-MegaMan-GameDesign-Skill

Version **0.3.0** · Forschungsgrundlage für Dennis / GameBlamer und lokale KI-Agenten (Qwen via LM Studio / Glimmer in Bionic).

Ziel: die Designentscheidungen der gesamten Mega-Man-/Rockman-Familie systematisch erforschen und überprüfbare Prinzipien für ein eigenes, visuell und inhaltlich eigenständiges Action-Spiel gewinnen. Keine Kopie und kein offizielles Capcom-Projekt.

## Start
- Agent: [SKILL.md](SKILL.md) zuerst lesen.
- Recherche: [Katalog](research/catalog.tsv), [Methodik](research/methodology.md), [Quellen](research/sources.md).
- Qwen: [Agent-Vertrag und Ladeplan](exports/qwen-lm-studio.md).
- UE5: [Implementierungsleitfaden](engine/unreal-engine-5.md).
- Prüfen: `python scripts/validate.py`; Modulauswahl z. B. `python scripts/select_context.py classic movement boss qa`.

## Stand
v0.3.0 vertieft alle elf nummerierten Classic-Hauptspiele, ergänzt einen Gesamtreihenvergleich, Side-Scrolling-Genreanalyse, 34 neue Design-/Kameraregeln, UE5.9-Umsetzungsvertrag, Transferexperimente, Abnahmeprotokoll und Kamera-Referenzmodell. Katalog: 124 Einträge, 11 researched, 35 preliminary, 78 queued, 0 verified. Kein eigener Spieltest und keine empirischen Physikmessungen. Katalog und regionale Fassungen noch nicht vollständig abgeglichen. Arbeitsstand pro Titel: queued (inventarisiert), preliminary (qualitative Ersthypothese), researched (vertiefte dokumentengestützte Analyse ohne empirische Spielmessung), verified (quellengeprüft mit eigener Analyse und ausgeführtem Prüfprotokoll).

## Vertiefte Classic-Analyse
- [Mega Man 1](research/classic/CL01-mega-man.md)
- [Mega Man 2](research/classic/CL02-mega-man-2.md)
- [Mega Man 3](research/classic/CL03-mega-man-3.md)
- [Mega Man 4](research/classic/CL04-mega-man-4.md)
- [Mega Man 5](research/classic/CL05-mega-man-5.md)
- [Mega Man 6](research/classic/CL06-mega-man-6.md)
- [Mega Man 7](research/classic/CL07-mega-man-7.md)
- [Mega Man 8](research/classic/CL08-mega-man-8.md)
- [Mega Man 9](research/classic/CL09-mega-man-9.md)
- [Mega Man 10](research/classic/CL10-mega-man-10.md)
- [Mega Man 11](research/classic/CL11-mega-man-11.md)
- [Gesamtsynthese](research/classic/full-comparison.md) · [Classic-Regeln F01–F16](rules/classic-full.md) · [Side-Scrolling-Forschung](research/sidescrolling.md) · [Kamera-Regeln S01–S18](rules/sidescrolling.md) · [16 Abnahmetests](tests/sidescrolling-protocol.md)
- [Vergleich](research/classic/early-comparison.md) · [16 Regeln](rules/classic-early.md) · [Testprotokoll](tests/classic-early-protocol.md)
- Qwen/Glimmer: `python scripts/select_context.py cl11` oder `python scripts/select_context.py classic-full sidescroll ue5 qa`. Für direkte Implementierung ohne Forschungsballast: `python scripts/select_context.py prototype`.
- Für Bionic: installierten Snapshot kontrolliert durch v0.3.0 ersetzen, siehe [Ladeplan](exports/qwen-lm-studio.md).

## Roadmap
1. Classic 1–11 quellenbasiert analysiert. Projektfokus aktuell Classic und moderner 2.5D-Sidescroller; als Nächstes eigener spielbarer Graybox-Vertikalschnitt und echte Tests.
2. Später, nur nach Auftrag: X, Zero, ZX: Mobilität, Kampfstile und Fortschritt; Unterschiede und Gegenbeispiele.
3. Legends, Battle Network, Star Force und Nebenreihen: genreübergreifende Erkenntnisse und Grenzen des Transfers.
4. Nebenprodukte, regionale Varianten, Remakes und Neuauflagen: Katalogabgleich, keine Doppelzählung.
5. Originales Projektbriefing, mechanischer Prototyp, automatisierte Tests und Playtests. Erst dann eine vertikale Demo.

Markennamen werden ausschließlich zur sachlichen Identifikation der Forschungsreferenzen verwendet; alle eigenen Spielinhalte müssen originell sein.
