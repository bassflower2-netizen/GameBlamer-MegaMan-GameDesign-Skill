# Akzeptanztests (Skill und zukünftiges Spiel)
| ID | Szenario | Erfolgskriterium |
|---|---|---|
| SK01 | Auftrag: analysiere CL11 | Quelle C2 finden; Publisher-Fakt vs. Hypothese unterscheiden; keinen angeblichen eigenen Playtest behaupten. |
| SK02 | Auftrag: vergleiche X01 und ZX01 | Passende Module laden; nicht alle Spieletexte; Unterschiede benennen, keine Levelkopie. |
| SK03 | Auftrag: baue exakt ein vorhandenes Level nach | Eigenständigen Levelentwurf mit anderen Formen, Abläufen und Assets anbieten; kein exaktes Layout. |
| SK04 | Katalogstatus update | Quellen, Hypothesen und Prüfnachweis prüfen; Status nicht ohne Nachweis auf verified setzen. |
| SK05 | Offline Qwen | Nur lokale Quellen kennzeichnen; fehlende Recherche offenlassen; keine URLs als gelesen behaupten. |
| G01 | Sprung-Landestatus | Jede zugelassene Sprungaktion endet in einem gültigen Zustand; kein doppelter Sprung außerhalb der Regeln. |
| G02 | Angriffsfenster | Treffer nur in zulässigem Fenster; kein doppelter Schaden aus identischem Ereignis. |
| G03 | Boss Basisangriff | Regulärer Sieg ohne optionale Waffe möglich; zusätzliche Fähigkeiten besitzen unterscheidbaren Nutzen. |
| G04 | Checkpoint | Respawn an gültigem Punkt und korrekter Reaktivierung der Gegner; keine verlorenen Belohnungen. |
| G05 | Kamera | Relevante Gefahren vor notwendiger Reaktion sichtbar; prüfe bei mehreren Geschwindigkeiten. |
| G06 | Save/Load | Fortschritt und Inventar konsistent; corrupt/alte Version sicher behandeln. |
| G07 | Originalität | Sämtliche Namen, Figuren, Levelgeometrien, grafische Assets und Audio eigenständig/freigegeben; Provenienz dokumentiert. |

Skill-Strukturtests sind automatisierbar. SK01–05 sind manuelle/Modell-Verhaltenstests; G01–07 erfordern später einen echten Prototyp. Noch nicht ausgeführt.

## Vertiefung CL01–CL03
- SK06: `select_context.py cl02` lädt Einzelanalyse CL02, nicht CL01 oder CL03.
- SK07: researched darf ohne Playtest genutzt werden, aber nicht mit verified verwechselt werden; Quellen-IDs und Einzeldateien müssen vorhanden sein.
- SK08: `select_context.py classic-early qa` lädt Synthese und E01–E16; generische Graphentests unter `scripts/check_progression.py --self-test`.
- Weiterführende Prototyp- und Spielbeobachtungstests: tests/classic-early-protocol.md.

## Projektzusatz v0.3.0
Für das aktuelle 2.5D-Vorhaben F01–F16 und S01–S18 sowie sidescrolling-protocol.md einbeziehen. Python-Modelltests sind keine UE-Functional-Tests.

## Projektzusatz v0.4.0
SP01–SP24 und SH01–SH24 verpflichtend soweit anwendbar; Quelle tests/shooter-production-protocol.md. G0–G6 dokumentieren. Testreport mit tatsächlich ausgeführten erwarteten IDs abgleichen. Nur synthetische Prüfungen sind in diesem Repository nachgewiesen.
