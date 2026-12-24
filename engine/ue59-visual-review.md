# Visual Review Lab – vom spielbaren Blockout zur eigenen Bildsprache

Status: Produktionsvorschlag und Abnahmevertrag, keine gerenderte oder spielgetestete Referenz. Quellen D27/D28 (übertragbare Silhouetten-/Lesbarkeitsprinzipien), P111 (Game Accessibility Contrast), D19 (Hintergrundbehandlung). Engine-Pipeline: art-pipeline, shooter-build, performance-budget. Keine fremden Figuren, Screens, Umrisse oder Stage-Kompositionen nachbauen.

## 1. Art Direction – projektbezogene Startentscheidung
GameBlamer Pixel Protocol soll eine eigenständige 2.5D-Actionwelt sein, nicht ein Würfelprototyp mit Pixel-Filter. Die Figuren stehen auf klaren Bodenformen; Umgebung aus bewusst komponierten 3D-Schichten, Grafik mit pixelig stilisierten Oberflächen, Formen und kontrollierter Lichtführung. Eigene Designmerkmale: Hauptfigur anhand autorisierter Dennis-Referenz, eigene lila/pinke Rüstung, lesbares Gesicht und eigenständige Silhouette; acht originelle Antagonisten. Für Conky, Frank, Stephie und Finan nur jeweils korrekt zugeordnete, freigegebene persönliche Referenzen verwenden. Keine Ersatzperson oder doppelte Identität als fertig melden. Keine anderen erkennbaren Spielfiguren nachbilden. Die restlichen vier erhalten eigene Motive. Das kann später durch Nutzerfeedback geändert werden; keine Figuren- oder Portraitbilder in diesem Skill behauptet.

- Hierarchie: Spieler und akute Gefahr zuerst, Boden-/Sprungkanten zweitens, interaktive Elemente drittens, Atmosphäre zuletzt. Charakterkontur bei normalem Spielzoom muss erkennbar sein; eine Konzept-Nahaufnahme beweist nichts.
- Pro Figur drei eigene Formmotive und ein eindeutiges Bewegungsmotiv. Zwei Silhouetten nicht nur umfarben. Zu schwere Feindform signalisiert nicht zwingend viel HP; Angriff zeigt mechanisch ehrliche Reichweite.
- Palette: lila/pinkes Spielersignal bleibt wiedererkennbar, auch nach Waffenwechsel; neutrale entsättigte Umgebungsflächen, gezielte helle/warme Gefahrensignale als Vorschlag. Farbe allein signalisiert nie Schaden, Fokus, Cooldown, Immunität oder Ziel.
- Hintergrundparallaxe mit Tiefenabstand und reduziertem Detail, Vordergrund darf keine Trefferfläche verdecken. Sprungkanten nicht mit Dekor-Schatten verwechselbar machen. Keine optischen Wände ohne Kollision im Hauptpfad.
- Schattierung: wenige deutlich getrennte Wertstufen, definierte Materialfamilien, klare Fläche statt flächigem Rauschen. Pixel-Look als bewusst einheitlicher Render-/Texturstandard, nicht zufällig niedrig aufgelöste Texturen.
- UI: eigene Typografie, Levelwahl und Statussymbole; lesbares HUD bei Couch-Distanz, Fokusfeedback per Umriss und Symbol. Menü und Gameplay müssen dieselbe Art Direction sprechen, aber UI darf für Lesbarkeit mit nativer Auflösung laufen.
- Kein geschütztes Bild oder Musikmaterial als Platzhalter aus fremden Spielen. Eigene Platzhalter klar kennzeichnen; an einem Releasegate nicht still stehen lassen.

## 2. Pipeline und Stopps
1. Freeze G1–G3: funktionierende Bewegung, Treffer, Kamera und Stage. Vor visuellen Änderungen Capture und Settings sichern.
2. Graybox → gestalterischer Blockout: Modulbibliothek aus eigenständigen Boden-, Kanten-, Stütz-, Hintergrund- und Gefahrenformen. Material-IDs, Pivot, metrische Maße und Collision separat verwalten. Nicht jede Box durch eine detailreiche Box ersetzen.
3. Hero und genau ein Boss: Modell/Rig, Skelett, neutrale Pose, Gameplay-Animationen für idle, run, start/stop, jump/fall, land, fire, hurt, death und gewählte Fähigkeit. Angriffsgrafik und HitResolver koppeln, niemals Schaden in reinem visuellen Effekt entscheiden.
4. Eine vertikale Slice-Zone gestalten: zwei unterschiedliche Räume mit selbst entworfener Raumkomposition, Rhythmus und beleuchteter Landmarke. 3D-Kamera-/Layer-Test an allen relevanten Positionen. Animations- und Collider-Ausdehnung gegeneinander prüfen.
5. Pixelprofil festlegen: tatsächlich verwendete Kamera, Zielauflösung/Skalierung, effektive Pixelgröße bei normalem Zoom, Texel-/UV-Dichte, Mips, Texture-Filter, temporale AA/Upscaler und eventuelle Post-Process-Einstellungen dokumentieren. Getrennte Render- und Physikkoordinaten; niemals die Kapsel pro Frame auf Pixelgrenzen teleportieren. Orthografisch versus perspektivisch als bewusste eigene Entscheidung testen. Geometrie, Texel und Screen-Sampling sind verschiedene Probleme. Minimaler Zustand und stabilere Kanten vor zusätzlichen Shader-Effekten. UMG nicht versehentlich unscharf mit herunterskalieren.
6. Visuelles G4-Gate und Performance/G5, erst danach alle weiteren sieben Bosse und Stages ausbauen. Eigene konsistente Material-/Animationsbibliothek wiederverwenden, nicht sieben generische Farbvarianten des ersten Bosses.
7. Assetmanifest, Herkunft, Cooked Map, reale Screens und Clips im Projekt archivieren. Nutzerkorrektur kann gezielt pro Figur oder Lookprofil erfolgen; keine pauschale Neuimplementierung der funktionierenden Physik.

## 3. Capture und Auswertung
Verwende einen tatsächlichen Gameplay-Build mit Identität/Commit, Map, Checkpoint, Kamera- und Pixelprofil, Zielauflösung, Scalability, AA/Upscaling, Plattform, Controller, Spielzustand und Assetrevision. Vergleich A/B: möglichst derselbe Commit bis auf untersuchte Änderung, gleicher Seed, Ort, Zustand, Bildausschnitt und Eingabesequenz. Unterschiede explizit dokumentieren. Feste Kamera- und Frameratenvarianten nach Motion Lab, damit ein hübsches Standbild nicht temporale Artefakte verschleiert.

Mindestens Screen-Capture: normaler Idle, Lauf links/rechts, Sprung und Schuss, Landung/Hurt, Gefahrwarnung vs. Trefferphase, Boss in Arena, maximale realistische VFX-Last, Checkpoint, Pause/Settings/Fokus, Levelwahl. Mindestens zwei optisch unterschiedliche Bildebenen/Orte. Nur eigene beziehungsweise autorisierte Assets. Erzeuge reale 5–10-s-Ausschnitte normaler Steuerung mit horizontaler Kamerafahrt, Eingabe, Angriff und Landung; keine cineastischen Standbilder als Ersatz. Video und Screenshot sind Nachweis zum manuellen Review, nicht automatisch ein bestandener Test. Nutzbare Sichtprüfung bei normaler Spielgröße, zusätzlich Vollbild und reduzierte Größe; Pixelqualität mit 1:1-Pixelansicht kontrollieren.

Schreibe pro Fall: Build, Testfall-ID, Status PASS/FAIL/BLOCKED/NOT_RUN, beobachtbares Problem, Bild/Clip/Frame, erwartetes Verhalten, Ursache/Hypothese, Fix, Regression. Keine Durchschnittspunktzahl darf einen kritischen Fehler ausgleichen. Kritisch: unsichtbare Kollision/Gefahr, falsche Identität, unlesbarer Fokus, verdeckte Playerkontur, Timing-Mismatch, kaputtes Rendering. Ästhetik separat durch menschlichen Review; ein Agent kann sichtbare Hinweise dokumentieren, aber keine menschliche Zustimmung erfinden. Wenn ausschließlich Graybox verfügbar, bleibt G4 BLOCKED statt PASS.

## 4. Farb- und Kontrastvertrag
P111: Ziel für normale wichtige visuelle Texte/Elemente 4,5:1; für große Elemente und inaktive Elemente 3:1 nach anwendbarer XAG-Kategorie. Keine pauschale Behauptung, dass jeder Pixel einer Figur 4,5:1 braucht. Diese Richtwerte werden als Ziel für kritische HUD-Inhalte übernommen; Levelkontrast als gesonderte projektinterne Vorschläge. Der tatsächliche Kontrast hängt von Bildhintergrund, Tonemapping, Transparenz, Postprocess, Gradienten und Bewegung ab. Sample tatsächliche effektive opake sRGB-Farben im finalen Frame und dokumentiere die ungünstigsten Fälle, statt rohe Materialparameter zu vergleichen. Bei wechselndem Hintergrund ausreichend deckenden Backplate/Umriss benutzen.

scripts/check_visual_palette.py prüft deklarierte opake sRGB-Farben, Luminanzkontrast, Mindestschwellen und Signalredundanz; Beispiele in examples/neutral-palette.json. Swatch-Proposal ist Designhilfe; render_sample ist eine Deklaration mit Metadaten, keine Bildauswertung oder Echtheitsprüfung. Reale Pixelmessung und Lesbarkeit, Color-Vision-Profile, Motion Sensitivity und Hardwaretest bleiben separat. Die neutrale Palette ist weder ein finaler Look noch ein Accessibility-Zertifikat. Kritisches Signal besitzt mindestens zwei verschiedene Kanäle, mindestens einen sichtbaren nichtfarblichen (Form, Umriss, Text, Icon oder Bewegung); Motion allein darf nicht bei aktiviertem Reduced Motion verloren gehen. Signalgestaltung in Spielszene und Accessibility-Profilen prüfen.

## 5. Abnahmefälle
| ID | Fall | Erwartung / reale Prüfung |
|---|---|---|
| VR01 | Spielersilhouette | Normaler Zoom, Leerlauf/Lauf/Sprung, dunkler/heller Hintergrund; eigenes Design klar, kein loses Deko-Mesh über Kapsel; autorisiertes Gesicht richtig zugeordnet. |
| VR02 | Gegner-Identität | Einzigartige Silhouette, Pose/Telegraph; Boss-Auswahl und Ingame stimmen; keine Doppelperson. |
| VR03 | Raumlesen | Boden, Kanten, Gefahren, sichere Wege im Spieltempo; Frontlayer verdeckt keinen kritischen Bereich. |
| VR04 | Pixelprofil | Farbkanten über Kamerafahrt und wechselnde Frame-/Bildgrößen prüfen; kein unvertretbares Flimmern/Moiré oder Physiksnapping. |
| VR05 | Hitbox und VFX | Trace/Debugoverlay und tatsächlicher normaler Frame gegeneinander; lesbare Warnphase, aktive Fläche und Recovery. |
| VR06 | Animation | Links/rechts, Start/Stop, Sprung, Schuss, Hurt; keine fehlenden Posen, falsche Ausrichtung oder Root-Motion-Verschiebung der Physik. |
| VR07 | HUD und Menüs | Reale Samples bei Kontrastschlechtestfall, Controllerfokus/Schrift auf Zielauflösung; reduzierte Motion und Farbsignale. |
| VR08 | VFX-Spitzen | Maximale legitime Attackkombination; Player, Gefahr, HP und Fluchtweg bleiben sichtbar, Frame-Budget separat belegen. |
| VR09 | Visuelle Kohärenz | Zwei eigene Orte, Boss, UI; gleiche Material-, Pixel- und Farblogik; manuelle dokumentierte Rückmeldung zu Qualität und Identität. |
| VR10 | Cooked Regression | Gleiche Abnahme im tatsächlichen packaged Build; keine fehlenden Meshes, Animationsassets, Texturen, Materialinstanzen oder UI-Fonts. |

Abschluss: VR01–VR10 belegen, keine kritischen offenen Fehler. G4 ist getrennt von Build-Erfolg und synthetischer Palette. Für G5 echte Cook-/Launch-Evidenz, für G6 manuelle Hardware-/Spielabnahme.
