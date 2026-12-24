# CL03 – Mega Man 3 (NES, 1990): Erweiterung des Bewegungswortschatzes
Status: **researched**, quellenbasierte Tiefenanalyse, kein eigener Playtest. Untersuchung 2026-12-24. Untersuche die NES-Fassung, nicht das separate Game-Boy-Spiel Mega Man III.

## 1. Belegte Änderungen und Einordnung
A: Capcom (P03) bestätigt das neue Rutschen, die Einführung eines Begleiters mit Mobilitätsfunktion und einer zusätzlichen wiederkehrenden Figur. Das NES-Handbuch (P06/P07) beschreibt fortgesetzte Angriffs-/Bewegungsaktionen, Lebensanzeigen, Sammelobjekte, Waffenbelohnungen und Passwortfunktion. Sekundärquellen R12/R13 beschreiben die acht frei wählbaren Anfangsmissionen, Bewegungsadapter und eine zusätzliche Kampagnenphase mit veränderten Missionen und Rückgriffen auf frühere Bossrollen. Für diesen dritten Teil überträgt man Kitamuras Designabsichten (D01) nicht ungeprüft auf eine andere Entwicklungsmannschaft.

## 2. Neue Bewegung als Systemänderung
Vorher war eine Gefahr im Wesentlichen durch Position, Sprung oder Angriff lösbar. Eine bodennahe Ausweichbewegung eröffnet eine andere Reaktion: schneller horizontaler Ortswechsel und niedrigerer Durchgang. A/P03 bestätigt nur die Einführung; die folgende Ausarbeitung ist eigener Systementwurf.
- Ein origineller Mobilitätszustand muss Eintritt, Ausschluss, Dauer, Kollisionsprofil, Richtungswechsel, Kantenverhalten, Unterbrechung durch Treffer und Rückkehr in den normalen Zustand definieren.
- Vergrößere die Kollisionsform am Ende nur bei ausreichend Platz. Wenn eine niedrige Fläche die Figur blockiert, bleibt der Zustand kontrollierbar, ohne Clipping oder unendliche Bewegung.
- Definiere die Interaktion mit Abgründen, Leitern, Schüssen und Wasser; gleichzeitige Eingaben brauchen deterministische Prioritäten.
- Miss mit künstlichen Hindernissen: neue Aktion gegen Sprung/Bremsen; Erfolgsrate, zusätzliche Entscheidungsräume, versehentliche Aktivierungen, Zeit bis zur normalen Kontrolle. Wenn sie fast immer klar überlegen ist, fehlt ein Tradeoff.
- Einführung: gefahrloses Beispiel, erkennbarer Anwendungsfall, kombinierte spätere Nutzung. Nicht annehmen, der Spieler kennt die neue Eingabe aus Vorgängern.

## 3. Begleiter und Traversalökonomie
R12/R14 beschreiben drei Formen mit unterschiedlichen Navigationszwecken, darunter vertikale Unterstützung, Bewegung im Wasser und Flug. Der erste Typ ist bereits zu Beginn vorhanden (R12/R14). Trenne das visuelle Motiv vom funktionalen Konzept. Eine original entworfene, ressourcengebundene Umgebungswirkung kann alternative Zugänge eröffnen, ohne als tierischer Begleiter oder gleich geformte Plattform umgesetzt zu werden.
 
Teste jeden Typ auf a) einzigartige Funktion, b) Sichtbarkeit seiner Dauer und Kosten, c) sinnvollen Einsatz außerhalb eines Einzelpuzzles, d) sichere Beendigung, e) Interaktion mit regulärer Bewegung. Kritische Hypothese: Ein frei einsetzbares Flugwerkzeug kann bei breiter Verfügbarkeit normale Parcours verdrängen. Prüfe diese Wirkung tatsächlich und entscheide dann über Grenzen – kein behaupteter Messwert.

## 4. Acht Hauptmissionen – funktionaler Vergleich
R15 (dokumentengestützte wissenschaftliche Beschreibung, S. 55–57) und R16/R17 stützen die qualitative Einordnung; die Transferfragen sind eigene Arbeit. Keine Karten, Raumfolgen oder originalen Muster reproduzieren.
| Referenz | Beobachteter Systemtyp | Übertragbare Frage |
|---|---|---|
| Magnet Man | Veränderliche Standflächen und Anziehung | Kann der Spieler die Kräfte vor Sprungbeginn erkennen und gegensteuern? |
| Hard Man | Nähe-/Kontakt-ausgelöste Gefahren | Ist der Auslöser lesbar, bleibt die gewählte Route abbrechbar? |
| Top Man | Bewegliche oder rotierende Flächen | Ist die Beziehung zwischen Figur und Fläche stabil bei Geschwindigkeit und Richtungswechsel? |
| Shadow Man | Einschränkung der Sichtbarkeit von Gefahren | Welche Information muss auch in einer Dunkelheitsmechanik sichtbar bleiben? |
| Spark Man | Durch Spieler ausgelöste vertikale Bewegung | Sind Aufstieg, Ausstieg und oben liegende Gefahren vor Aktivierung verständlich? |
| Gemini Man | Andere Bewegungseigenschaften im Wasser | Führen angepasste Sprung- und Fallbewegungen zu intentionalem Lernen? |
| Needle Man | Zeitgesteuerte Gefahren und neue bodennahe Mobilität | Wird der Alternativzustand in einem geeigneten Lernraum eingeführt? |
| Snake Man | Dynamische Standflächen und vertikale Erschließung | Sind Richtung, Tempo und sichere Landezeit sichtbar; ist Fehlentscheidung korrigierbar? |

## 5. Acht Spezialwaffen als Mechanikkategorien
R18 (Community-Referenz) und R16 unterstützen die funktionale Einordnung. Keine konkreten Schadenswerte oder Kombinationsrezepte.
| Referenz | Rolle | Designprüfung |
|---|---|---|
| Needle Cannon | Schnelle gerichtete Schüsse | Ist Feuerrate gegen Präzision, Reichweite oder Ressourcen abgewogen? |
| Magnet Missile | Zielnachführung | Eindeutige Zielwahl und begrenzte Abdeckung; kein unerklärlicher Zielwechsel. |
| Gemini Laser | Interaktion mit Wänden | Projektilbahn lesbar halten; Abprallregeln konsistent und vermeide unendliche Projektilzustände. |
| Hard Knuckle | Schwerer projektilbasierter Angriff | Vor- und Nachteil von Härte, Dauer, Präzision und Umgebungswirkung testen. |
| Top Spin | Körpernaher kontextabhängiger Angriff | Bedingungen für Treffer und Eigengefährdung offen zeigen; Kollisions- und Kostenfehler untersuchen. |
| Search Snake | Geländefolgender Angriff | Geometrische Sonderfälle an Kanten, Decken, Übergängen prüfen. |
| Spark Shock | Kontroll-/Betäubungseffekt | Effektende, erneute Anwendung und Immunität klar definieren; kein unbegrenzter Kontrollloop. |
| Shadow Blade | Mehrere Richtungsoptionen | Begrenzung der Abdeckung und Nutzen im Vergleich mit einfachen Distanzrollen prüfen. |

Der Vorteil gegenüber einem reinen linearen Schwächenkreis ist eine größere Möglichkeit für verschiedene Einstiege, sofern mehrere Pfade unter dem Basispaket lösbar sind. R14 berichtet mehrere Schwächenkreise; exakte Zuordnung und numerische Werte sind hier bewusst kein Entwicklungsrezept. Für eigene Systeme: graphische Erreichbarkeit mit mehreren Verbindungen prüfen, keine reale Boss-/Waffenmatrix kopieren.

## 6. Gegner, Finale und Zusatzphase
Nach der freien Eröffnungsphase folgt eine erweiterte Prüfung mit veränderten Missionen und Rückgriffen auf früher gelernte Gegnerrollen (R12/R13/R19). Eine gute Eskalation kombiniert bereits erworbenes Verständnis, statt neue Pflichtaktionen unvermittelt einzuführen. Zwei Sekundärrezensionen bewerten den Abschnitt unterschiedlich: Gefahr repetitiver Verlängerung und abrupter Schwierigkeit (R19) gegenüber positiv empfundener zusätzlicher Herausforderung (R13). Es ist deshalb keine allgemeingültige Feststellung, dass Wiederholung schlecht ist.
- Variiere den Zweck, nicht nur die Menge: Zusätzliche Begegnungen müssen mindestens eine neue Entscheidung pro Testsequenz liefern. Gleiche Begegnung bei größerer Lebensmenge ist keine neue Entscheidungsrolle.
- Trenne einen freiwilligen Meisterschaftsmodus von vorgeschriebenem Fortschritt. Bei wiederkehrenden Rivalen muss jeder Pflichtauftritt neue Information, neue Funktion oder erkennbaren Abschluss bringen.
- Endprüfung: für jede Kombination zuerst belegen, dass die Regeln einzeln bereits eingeführt wurden. Räumliche Bedingungen müssen das erforderliche Ausweichfenster erhalten.
- Fortschrittsdaten: speichere Phase, Inventar, Reserve, Abschluss und Freischaltungen atomar. Eine erweiterte Kampagne erhöht das Risiko widersprüchlicher Persistenzzustände.

## 7. Risiken und Gegenbeispiele
- Die neue Bewegung kann Sprungherausforderungen trivialisieren oder versehentlich andere Zustände auslösen. Dies ist eine eigene Hypothese, keine nachgewiesene Originalschwäche.
- Große Zahl von Spezialfähigkeiten kann Inventarreizung verursachen; eine flexible Auswahl oder Favoritenmechanik testen, ohne die konkrete Originaloberfläche zu kopieren.
- R17 berichtet technische Leistungseinbrüche in der NES-Fassung. Diese subjektive Beobachtung motiviert Test bei schwankender Bildrate, belegt aber keine gemessenen Framezeiten.
- Längere Kampagnen müssen zusätzlichen Spielwert gegenüber Wiederholungskosten liefern; nicht pauschal mehr Abschnitte einbauen.

## 8. Eigenständige Transferexperimente
| ID | Test | Gegenprobe und Messung |
|---|---|---|
| T301 | Neuartige bodennahe Mobilität in neutraler Testszene | Oben/unten genügend Platz, Kanten, Treffer, gleichzeitige Eingabe und Abbruch prüfen; Vergleich mit Basisaction. |
| T302 | Zwei unabhängige optionale Navigationswerkzeuge | Jede Aktion soll eigene Einsatzsituationen haben; Basispfad und sichere Entladung bei null Ressourcen prüfen. |
| T303 | Abstraktes Gegnersystem mit zwei offenen Startpfaden | Jeden Pfad vom Start erreichen; alternative Werkzeuge dürfen keinem Pflichtpfad unerreichbar sein. |
| T304 | Finale mit veränderter Wiederkehr einer vorherigen Gegnerrolle | Telemetrie für Neuheit, wiederverwendetes Wissen, Zeit ohne neue Entscheidung, Fehlversuche und Abbruch. |
| T305 | Schatten-, Physik- oder Kraftzustände als neutrale Systemtests | Vorhersage vor Betreten abfragen; Feedback muss auch bei Effektreduktion und Farbsehschwäche lesbar sein. |

## 9. Grenzen
Keine eigene Session und keine originalen numerischen Bewegungsparameter. In späteren Tests echte Version, Eingaben, FPS, Controller und Phase protokollieren. Kombinationen der Zustandsmaschine und besondere Inventar-/Fortschrittsbedingungen prüfen. Erst mit nachvollziehbarer eigener Evidenz auf verified setzen.

## Vertiefung v0.8.0 – Entscheidungs- und Engine-Labor (H)

**Entwurfsentscheidung: Zustandskomplexität als Preis neuer Bewegungsfreiheit.** P03 belegt den erweiterten Werkzeugkasten, R12/R14 seine Traversalvarianten. Eine zusätzliche Taste ist nicht unbedingt zusätzliche Tiefe, wenn dadurch zehn Übergänge unsauber werden. Entwerfe ein eigenes Action-Transition-Spreadsheet: Ground/Air/LowClearance/Hurt/Dead/Paused × Jump/Move/Fire/Special; jede Zeile bekommt Allow/Reject/Buffer und eine eindeutige Rückkehrregel. Speziell prüfen: Verlassen einer Plattform im Impuls, gehaltenes Feuern während Treffer, blockiertes Zurückkehren zur großen Collision-Hülle. Neben guter Animation müssen dieselben Inputfolgen gleiche Gameplayzustände erzeugen. 
UE: ein funktionales Testlevel mit neutralen niedrigen Durchgängen und offenen sicheren Endzonen; Blueprint/CMC Zustände protokollieren, Capsule vor und nach Wechsel messen. Vergleiche zunächst Basis und genau eine Ergänzung, ohne alle späteren Systeme einzubauen. Der Agent soll jede neue Aktion auch wieder entfernen können, wenn sie alle Grundrätsel trivialisieren würde.
