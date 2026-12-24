# Classic 1–11 – Das übergreifende Designwissen

Stand 2026-12-24: alle elf nummerierten Hauptspiele researched, ohne eigene Messreihen. Frühtrilogie: early-comparison.md. Alle folgenden Prinzipien sind Synthesen, keine objektiven Qualitätsranglisten. Andere Reihen und Ableger derzeit nicht Gegenstand der Projektentscheidung.

| Titel | Belegter Entwicklungsschritt / Schwerpunkt | Wert für ein eigenständiges Spiel | Kritische Gegenprobe |
|---|---|---|---|
| 1 (P01/P04) | Kompakte Grundaktionen, Missionswahl, Bossbelohnung | Schneller Zugriff auf den eigentlichen Spielkern | Unklare Pflichtwerkzeuge, fehlende Rückwege |
| 2 (P02/P05) | Acht Hauptziele, Ressourcenreserve, Fortschrittsaufzeichnung | Wahlfreiheit und Fehlertoleranz | Dominantes Arsenal, Pflichtressourcen erschöpft |
| 3 (P03/P06) | Neue Bewegungsoption und Unterstützung | Bewegung wird Kampfwerkzeug | Eingabekonflikte, zusätzliche Testfläche |
| 4 (P08/R21) | Aufladbarer Grundangriff | Zeitliche Angriffswahl statt immer gleicher Schussfolge | Verdrängt Aufladen alle anderen Waffen? |
| 5 (P10/R22) | Sammelbelohnung, zusätzliche Unterstützung | Freiwillige sekundäre Motivation | Sammelpflicht, nutzlose oder übermächtige Hilfe |
| 6 (P11/R24) | Spezialisierte, eingeschränkte Bewegungsformen | Alternative Wege und situative Fähigkeiten | Unerreichbare Ziele, Wechselunterbrechung |
| 7 (P12/P13/R27) | 16-Bit-Darstellung, Händler, gestufte Auswahl | Faire optionale Wirtschaft, Exploration | Grinden, geringe Voraussicht, künstliche Sperren |
| 8 (P13/R29/R30) | 32-Bit, Sondersequenzen, parallele Angriffe | Abwechslung, Input-Ergonomie, optionales Upgradebudget | Unfaire Moduswechsel, zu viel Inszenierung |
| 9 (P13/D04) | Bewusste Reduktion der Aktionen und Retro-Darstellung | Qualität aus Situationen statt Tastenmenge | Monotonie oder schwer verständliche Gefahr |
| 10 (P15/P16/R34) | Zugangshilfen und unterschiedliche spielbare Stile | Schwierigkeit, Fähigkeitstypen, Wiederspielwert | Progressionsfehler pro Stil, schlechte Vergleichbarkeit |
| 11 (C2/P18/D05) | Moderne 2D/3D-Darstellung, temporäre Verstärkung | Begrenztes strategisches Zeitfenster, lesbare Bosskonzepte | Dauerhafte Dominanz, Simulation und Kamera geraten auseinander |

## Strukturelle Erkenntnisse
- Bewegung, Waffennutzung, Gegner, Stage und Fortschritt bilden ein System. Eine Veränderung am Sprung beeinflusst zugleich Gegnerpositionen, sichtbare Landeflächen, Checkpoints, Energiebedarf und die Anzahl möglicher Wege. Deshalb vertikale Demo vor Massenerstellung von Levels.
- Keine monotone Zunahme von Mechaniken: CL09 widerlegt eine Pflicht zur Addition aller früheren Systeme. Prototyp zuerst Basisaktionen, dann begründet eine ergänzende Bewegung und eine ergänzende Kampfentscheidung. Der Vorteil muss im Playtest erkennbar sein.
- Kernschleife: eigenes Ziel wählen → Bewegungs-/Kampfsituationen meistern → selbstständig entworfenen Boss bewältigen → neue Fähigkeit/Belohnung verstehen → nächste Wahl. Das ist eine allgemeine Genre-Schleife, kein Originalspielplan.
- Mindestens ein sicherer, regulärer Fortschrittspfad mit Basisaktionen; situative Fähigkeiten ändern Strategien, nicht zwingend die Zugänglichkeit. Abstrakte Graphprüfung ergänzt echte Bewegungstests, ersetzt diese aber nicht.
- Lesbare Risiken: Spieler muss das Problem und eine mögliche Gegenaktion erkennen, bevor eine irreversible Entscheidung fällt. Nach Niederlage muss schnell ein erneuter sinnvoller Versuch möglich sein.
- Bosskonzepte: pro Boss ein eigenständiges Thema und eine mechanische Frage, visuelle Hinweise, Aufbau in der Stage; Beziehungen zwischen Belohnungen qualitativ testen, keine Original-Schwächenmatrix.
- Wirtschaft und Sammeln als optionales Zusatzsystem; begrenzte Käufe, Gesundheitsreserven und permanente Freischaltungen getrennt speichern. Keine Pflichtfarm.
- Zugänglichkeit: getrennte Presets und Hilfen, weder Beschämung noch Abschneiden der Story. Unabhängige Herausforderung für erfahrene Spieler.
- Kamera: NES bereits gemischtes Scrollen (R36); CL08 verdeutlicht separate erzwungene Passagen, CL11 moderne Seitenansicht. Unser Standard ist flüssiges bidirektionales Follow-Scrolling; nur bei klarer Begründung Arenafixierung oder Sonderform.
- Ästhetik: moderne UE5-3D-Modelle mit Pixel-Look als eigene Produktionsentscheidung. Lesbare Tiefenebenen, Projektilkontur, stabiler Maßstab; visuelle Schönheit darf keine Kernregel beschädigen.

## Priorität für Dennis' Projekt
1. 2.5D X-Z-Bewegung und getrennter Camera Controller; frei laufen, springen und schießen, sicherer Neustart, ein Controller. Prototyp darf neutrale Formen verwenden.
2. Eine vollständig originale Graybox mit 3 Lernstufen, zwei Gegnerrollen, Abzweigung und abgeschlossener Bossarena. Projektentscheidung: noch keine Pflicht für Shop, Zusatzfiguren, Zeitmanipulation, autoscroll oder acht fertig ausgearbeitete Stages.
3. Eigener Hauptcharakter mit lila/pinker Rüstung; acht originelle Bosse, deren Konzepte auf eigenen Vorlagen beruhen, aber nicht Franchise-Figuren kopieren. Prototyp einen Boss mechanisch validieren, dann sieben weitere entwerfen. Namen, Kräfte und Missionsfolge später projektbezogen entscheiden.
4. Eine neue Fähigkeit und eine optionale Ressourcendimension im Test; nur gute Ergebnisse führen zur Erweiterung. Schwierigkeit, Kamera und Lesbarkeit bei verschiedenen FPS, Seitenverhältnissen und Eingabegeräten prüfen.
5. Art, Audio und Inhaltsproduktion erst auf dem bestandenen Fundament. Keine Aussagen zu tatsächlicher Engine-Leistung oder Spielspaß, bevor lokal gebaut und getestet wurde.

## Evidenzgrenze
Beleglage der Titelanalyse ist unterschiedlich: insbesondere CL04–08 stützen sich auf Auszüge von Handbüchern und Sekundärquellen. CL09 und CL11 besitzen Entwicklerzeugnisse, CL10 und CL11 Herstellerbeschreibungen zu Zugang. Die Lösungsregeln sind Hypothesen mit Gegenproben. Kein Original-Layout, ROM, Sprite, Audio oder exakter Schwächen-/Schadenswert wurde übernommen.
