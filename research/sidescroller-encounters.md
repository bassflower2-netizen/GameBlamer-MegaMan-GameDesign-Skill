# Side-Scrolling-Shooter: Levelbau und Begegnungsdesign

Stand 2026-12-24; ergänzend zu sidescrolling.md. Quellen P21–P23, P27, D05–D14. Herstellerbelege und Entwicklerzeugnisse sind keine empirischen Beweise für Spielspaß. Keine Nachbildung eines konkreten Spiellevels; alle Zahlen, Rollen, Graphen und Beispiele sind eigene Entwurfsmodelle. Unser Projekt ist ein eigenständiger, spielergesteuerter 2.5D-Action-Plattformer mit frei gewähltem Fortschritt, lila/pinkem Hauptcharakter und langfristig acht eigenen Bossen. Genrevergleich dient der Orientierung, nicht der Erweiterung auf sämtliche Franchise-Unterserien.

## 1. Was erfolgreiche Genreformen strukturell gemeinsam haben können
Die Designfamilien unterscheiden sich vor allem durch Entscheidungstempo und Art des räumlichen Problems. P27 beschreibt eine moderne Run-and-Gun-Neuinterpretation mit Lauf, Sprung, Schuss, Waffenvarianten, mehreren Schwierigkeitsangeboten und verschiedenen Traversalformen. P22 zeigt situativen Werkzeugwechsel; P23 beschreibt kombinierbare Waffen. D05 zeigt die bewusste Verbindung verständlicher Bosskonzepte mit dem Level. Es folgt kein allgemeiner Zwang, mehr Waffen, Modi oder Gegner einzubauen.

| Designfamilie | Spielerentscheidung | Zusätzlicher Produktions-/Fairnessaufwand |
|---|---|---|
| Classic-orientierter Action-Plattformer | Positionieren, Springen, Gegneröffnung erkennen, Schuss abgeben | Sprungreichweite, Plattformlesbarkeit, sichere Basislösung |
| Run-and-Gun | Unter Bewegung mehrere Angriffsrichtungen und Gegnerrollen beherrschen | Zielkonflikt zwischen Bewegung und Schussrichtung; mehr Vorwarn- und Gegnerkombinationstests |
| Arena-/Boss-orientierte Form | Telegraph lesen, Ausweichen, Fenster nutzen | Sichtbarkeit der Arena, Phasenkombinationen, Wiederanlauf |
| Autoscroller/Shooter | Vorgegebenes Tempo einhalten, Projektilräume ausweichen | zeitbasierte Sicht-, Spawn- und Reaktionsgarantie; keine stillschweigende Modusumschaltung |
| Tempo-/Arcade-Herausforderung | sichere vs. schnelle Route, Ressourcen-/Punkteentscheidung | unterschiedliche Ziele, faire Reset- und Messregeln |

Unser Standard ist die erste Form mit ausgewählten Eigenschaften der zweiten und dritten. Autoscrolling bleibt ausdrücklich optional. Keine Vorgabe für Koop, Fahrzeugmodus, Mehrfachwaffen oder Ranglisten im Mindestprototyp.

## 2. Makrostruktur vor Geometrie
Erstelle zunächst eine abstrakte Stage-Karte: Start, Lernabschnitte, optionale Verzweigung, Checkpoint, Arena, Belohnung, Übergang. Zeichne keine Dutzenden Level, bevor die Spielermaße und Kontrolle stabil sind. D14 beschreibt Preproduction und Encounter-Iteration; D13 Workshop zu vielen Levelabschnitten. Daraus leiten wir einen eigenen datenbasierten Ablauf ab.

1. Definiere die mechanische Frage der Stage: etwa Abstand halten unter Bewegung, Timing eines freien Weges, Boden-/Luftwechsel oder sichtbare Ausweichentscheidung.
2. Lege fest, mit welchem kleinsten Grundaktionssatz der Spieler sicher fortschreiten kann. Prüfe jede Missionsreihenfolge und leere Spezialenergie.
3. Definiere Abwechslung: ungefährliche Vorstellung, Einzelaufgabe, Variation, Kombination, kurzer Kompetenzmoment, neuer Belastungspeak, Entlastung vor Abschluss. Dies ist ein flexibles Rhythmusmodell, keine Sequenzpflicht. D11 beschreibt Rhythmus von 2D-Levelabschnitten; D12 berichtet durch Experiment erlernte Regeln und schnelle Wiederholung.
4. Dimensioniere einzelne Abschnitte nach real ermittelter Spielerreichweite und Kamerabudget. Die sichere Route muss von unterschiedlichen Ausgangspositionen aus beherrschbar sein.
5. Baue eine Graybox und instrumentiere Fehlerposition, Zeit, Schussversuche, Schaden und Neustart. Erst nach bestandener Wiederholung mit mehreren Spielertypen Art-Pass.

Ein Lernabschnitt darf nicht sofort zwei bisher unverständliche Mechaniken kombinieren. Der erste Boss kann den mechanischen Schwerpunkt in neuer Kombination prüfen, aber nicht voraussetzen, dass der Spieler erst eine spezifische spätere Fähigkeit eingesammelt hat. Optionaler Rückweg kann neue Entscheidungen eröffnen; klare Einbahnabschnitte sind zulässig, wenn angekündigt und kein Pflichtgegenstand verpasst werden kann. Der Spieler darf verweilen, ohne an einer unsichtbaren Kamerakante bestraft zu werden. Die Route muss sich flüssig anfühlen; getrennte Räume sind keine Verpflichtung.

## 3. Metriken vor Levelbau
Seitliche Spiele sind räumliche Tests. Verwende Zentimeter bzw. Sekunden im Engine-Projekt, aber keine pauschalen Classic-Originalmaße. Leite eine eigene Metrikbibliothek aus konsistenter Physik und echten Logs ab.

| Messgröße | Messmethode | Entscheidung |
|---|---|---|
| Charakterhülle (Breite/Höhe, Bodenpunkt) | sichtbare Debug-Capsule, Bounds an Stand-/Luftzuständen | Mindestdurchgänge, Kollisionssichtbarkeit |
| Geschwindigkeit, Anlauf und Stopp | Weg/Zeit ab definierter Eingabe, kurze/lange Richtungswechsel | Abstände, Ausweich- und Vorschauzeit |
| Sprungspitze, Flugzeit, maximale Reichweite | geskriptete Tests von still/mit Anlauf, kurzem/langem Halt, aufwärts/abwärts | sichere Grenzwerte pro Bewegungszustand |
| Zeitliche Landetoleranz | mehrere Startpositionen/Eingabezeiten, bewegte Plattform | Pflichtsprünge innerhalb verifizierter Hülle |
| Schuss- und Trefferbereich | Ursprung, Geschwindigkeit, Radius, Reichweite/TTL, Blockierregeln | Sichtbarkeit von Bedrohungen, Gegnerdistanz |
| Wiederanlauf | Tod bis erste sinnvolle Handlung nach Checkpoint | Checkpoint-Rhythmus |
| Vorschauzeit | erste klare sichtbare Warnung bis Gefahrkontakt bei relativer Annäherung | Kameravorlauf, Spawn, Telegraph |

Idealisierter ballistischer Plausibilitätscheck: bei konstanter negativer Beschleunigung a (Betrag g > 0) und Anfangsgeschwindigkeit vz > 0 gilt Höhe h = vz²/(2g), Luftzeit auf gleiche Höhe t = 2vz/g. Reichweite bei sofort konstanter Geschwindigkeit vx ist vx*t. Dies ist keine Charakterbewegungssimulation: Luftbeschleunigung, begrenzte Maximalgeschwindigkeit, veränderliche Sprunghöhe, Coyote, Bodenphysik, Anlauf, Decken und Plattformbewegung ändern die tatsächliche Hülle. Für Pflichtsprünge nutze **gemessene konservative** Reichweite bei garantierten Startbedingungen, mindestens zusätzlich Landebreite und Sicherheitsmarge. Bewegte Plattformen brauchen Test auf schlechteste Phase, nicht nur ideale Ankunft. Kein Tuningwert wird als übernommen behauptet.

D08 beschreibt tolerante Eingabefenster aus Celeste, nicht aus Mega Man. Eigene Variante: kurze Coyote-Time beim Verlassen einer Plattform, einmaliger Jump-Buffer vor Aufsetzen, optional frühes Loslassen. Timer und Verbrauch sind getrennte Zustände. Ein Sprung darf nicht gleichzeitig aus Grounded, Coyote und Buffer ausgeführt werden. Boden- und Wandsprünge nicht ungeplant kombinieren. Deaktivierte Komfortfunktionen müssen im angekündigten regulären Schwierigkeitsprofil einen weiterhin erreichbaren Pflichtweg besitzen. Prüfe an echter Bewegung, nicht allein über die theoretische Formel.

## 4. Gegnerarchitektur: von Rollen zu Begegnungen
D09 beschreibt Gegner als Fragen an den Spieler sowie benötigte Werkzeuge. D10 berichtet bei einem VR-Twin-Stick-Shooter von einzeln getesteten Gegnern, unterschiedlichen Bedrohungsbereichen und bewusster Gruppendichte. Der Transfer gilt als Hypothese, nicht als identische Genremechanik.

| Abstrakte Rolle | Lernfrage | Gegenprobe im Einzeltest |
|---|---|---|
| Annäherungsdruck | Wann Abstand schaffen, wann stehenbleiben und schießen? | Kann der Spieler sich mit Basisbewegung lösen? |
| Positionshalter | Wann ist der direkte Weg gefährlich? | Bleibt ein klarer Weg oder sichtbares Angriffsfenster? |
| Vertikaler Druck | Muss ich Höhe oder Ankunftszeit ändern? | Keine überraschend unzugängliche Landefläche |
| Flächenkontrolle | Wann/wo sicher durchqueren? | Freier Raum bleibt erreichbar, Effekt läuft sichtbar ab |
| Abschirmung | Welche Position oder Zeit eröffnet einen Treffer? | Basisangriff besitzt mindestens ein verständliches Fenster |
| Unterstützer | Welches Ziel ist wichtiger? | Unterstützung nicht stapelbar bis zur Unverwundbarkeit |

Eine Rolle ist keine Figur und kein Angriffsmuster. Der eigene Gegner erhält individuelle Silhouette, klaren Zustand, sichtbare Position, Angriffsrichtung und eine plausible Ursache. Jede Variante erhält eine neue Aufgabe oder eine bewusst leichtere Wiederholung, nicht bloß mehr HP. Pro Gegner Zustand: Dormant → aktiv/bereit → Telegraph → aktiv angreifend → Recovery → bereit; zusätzlich Stagger oder Defeated gemäß Prioritätsliste. Ein Kontakt-, Flächen- oder Projektilangriff führt nicht zu mehreren Schäden aus derselben Schadensinstanz. Telegraphiere auch Wechsel der Angriffsebene. Ein Gegner, der noch keine wahrnehmbare Warnung gegeben hat, darf nicht unvermeidbar treffen.

## 5. Begegnungsbau und Wellen
Eine Encounter-Zelle ist eine begrenzte Gameplay-Planungseinheit, keine feste Kamera-/Bildschirmseite. Sie kann eine offene Durchquerung oder eine begründete Arena sein. Angriffe dürfen zeitlich überlappen, wenn mindestens eine sichere Reaktion bleibt. Der SpawnDirector erhält Eingaben aus Position/Trigger, Progression und lokalen Zuständen; nicht aus FPS oder Render-Visibility. Wellen sollten ortsbezogen oder nach abgeschlossenen Ereignissen aktiviert werden, nicht durch totalen Respawn bei jeder Kamera-Wende.

Jede Zelle dokumentiert: eindeutige ID, Start-/Exit-Zone, erforderliche Grundfähigkeiten, Lernziel, Gegnerrollen, Aktivierungsbedingung, Warnweg, gültige Retreat-Zone, optionale Lock-Regeln, maximale simultane Drohungen, Reset-Policy und Belohnung. Dazu ein minimales Zeitdiagramm über Telegraph/Active/Recovery. Nicht nur Anzahl der Gegner zählen; fünf Gegner mit nicht gleichzeitig relevanter Exposition können leichter sein als zwei sich widersprechende Zwangsreaktionen. Ein rechnerisches Budget ist ein Screening, keine Garantie der geometrischen Lösbarkeit.

Ein Director verwaltet Drohungsplätze über logische Slots: frei, reserviert, warnend, aktiv, abgewickelt. Eine Reservierung ist an Encounter-ID und Epoch gebunden. Bei Checkpoint-Reset wird die alte Epoch ungültig, Resttimer und alte Projectile/Area Actors werden entfernt, neue Gegner dürfen erst nach legaler Initialisierung erscheinen. Eine Boss- oder Arena-Lock-Zelle darf nicht durch inaktive, verlorene oder ungecookte Gegner dauerhaft blockiert bleiben: Autorität über Sieg und Abschluss im Stage-Flow, nicht in der UI oder durch global Actor Count. Mehrere Wege zum gleichen Level-Trigger müssen denselben nicht-duplizierten Abschluss ergeben.

## 6. Kampfgeometrie und Schussmechanik
Erfasse für jede Waffe: Aim Policy, Start-/Ende-Ereignis, Rate, Mindestintervall, mögliche Aufladung, Kosten, maximale aktiven Objekte, Trefferform, Reichweite oder Lebensdauer, Verhalten beim Kontakt, Schaden pro Instanz, Knockback und Feedback. Lass Ausrichtung (Gameplay) und Mesh-Ausrichtung (Art) nicht unbemerkt auseinanderdriften. Für den ersten Prototyp bewusst ein horizontales Basisgeschoss; optionale diagonale Schüsse, Aim Lock oder Bewegungsangriff erst als explizite Entscheidung testen. Standardangriff ohne Spezialenergie, feuern bei Bewegungs-/Sprungzustand, sofern keine klar kommunizierte Unterbrechung. Event- und Zeitlogik dürfen nicht frameabhängig sein.

Schussraten bei 30/60/120 FPS über Zeit vergleichen; bei Hitch bewusst keine unkontrollierte Nachholsalve. Kontakt und Trigger für Schadenskollision trennen. Bei schnellen Geschossen reicht Abfrage nur am Endpunkt nicht, weil dünne Trefferhüllen übersprungen werden können; prüfe Sweeps bzw. Trace entlang der Bewegung und reale Engine-Grenztests. Trefferinstanz besitzt Sequenz-ID und Quell-ID. Ein Treffer wird validiert, dann Schaden, optionaler Status/Knockback und schließlich Feedback aus gültigem Ergebnis abgeleitet. Unverwundbarkeit muss sicht- oder fühlbar sein; unabhängige Cooldowns für Kontakt und Geschoss nur mit erklärter Regel. Kein Schaden aus rein visueller Partikelkollision. Lege fest, ob Pierce mehrfach verschiedene Ziele treffen darf, niemals denselben Treffer durch OnHit und Overlap doppelt zählen.

## 7. Tempo, Schwierigkeit und Boss
Leveldauer ist eine Folge interessanter Entscheidungen, keine Pflicht-Minutenanzahl. Erholungsstellen geben Vorschau, Ressourcen und Gelegenheit zum Verstehen. Teste einzeln: Sprungpräzision, Reaktion, Aufmerksamkeitsteilung, Ressourcen; erhöhe eine Hauptdimension pro Lernschritt. Schwierigkeitsangebote dürfen Tempo, Fenster, Dichte, Toleranz oder Checkpoint beeinflussen, nicht heimlich dieselbe Eingaberegel umkehren. P27 belegt unterschiedliche Schwierigkeits-/Challenge-Optionen als Genrebeispiel. Hilfen separat konfigurierbar machen. Für den Boss eigener Zustandsgraph, telegraphierte Phasenänderung, sicheres Ende/Fail-Reset und Belohnung genau einmal. In Phasenübergängen nicht gleichzeitig unverständliche Geschosse, Sperre und Kameraänderung; entweder eindeutige Übergänge oder eine gemessene faire Kombination.

## 8. Transferexperimente vor Skalierung auf acht Stages
- XR01 gleiche Spielgeometrie, kontinuierliches Scrolling, variationloser Encounter vs. Lernfolge. Erstversuchsfehler und Wiederanläufe vergleichen.
- XR02 zwei unterschiedliche Rollen solo, kombiniert sowie zeitlich gestaffelt. Sichere Ausweichroute mit Basisfähigkeiten. Bei Kollision gegenseitiger Pflichten Kombination verwerfen oder Telegraph/Welle anpassen.
- XR03 verschiedene Waffengeometrien bei identischem Schadensbudget, Ergebnisse nicht ausschließlich über DPS beurteilen.
- XR04 kurze und lange Wiederanlaufzeit bei identischer Herausforderung. Zeit im Lernbereich, Verständnis und Frustration erfassen.
- XR05 Pflichtsprünge mit gemessener Hülle unter mehreren FPS und Presets; Komforthilfe an/aus, Randfälle vorab festlegen.
- XR06 Crash-/Reset-Simulation, erneuter Eintritt und vollständige Stage bis Belohnung. Kein doppeltes Unlock oder blockiertes Arena-Ende.
- XR07 dieselben Gefahren unter mehreren Pixelierungs-/AA-Varianten und Viewports vergleichen, Blindtreffer sowie erkennbare Telegraphs erfassen.
- XR08 acht Bossrollen zunächst als eigene Fähigkeits-/Fragen-Matrix planen, dann nur einen Boss implementieren. Ausbau nach M1-Freigabe.

Die hier genannten Tests werden später im eigenen Spiel ausgeführt; keine Playerdaten oder Werte sind erfunden. Abstrakte Stage-Deklarationen mit scripts/check_shooter_contract.py prüfen; reale Geometrie mit Functional Tests und Erstspielern verifizieren. 
