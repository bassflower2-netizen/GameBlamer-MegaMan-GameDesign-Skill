# Classic Design-DNA: Warum die Formel trägt, ohne sie zu kopieren
Forschungsstand 2026-12-24. Gelesene Entwicklerpassagen D01, D05, D15, D16, D18, D19, D20, D21, D23; weitere Quellen P01–P18, P50. Die elf Titelberichte bleiben maßgeblich für titelbezogene Fakten. Dieses Modul ist eine vergleichende **Entwurfssynthese**, keine eigene Spielerhebung. Belege A/D/C und Hypothese/Entscheidung H/E getrennt halten.

## 1. Was ist der Kern?
H: Nicht der spezielle Helm, die Zahl der Bosse, ein konkretes Raster, eine feste Waffenschwäche oder ein bestimmter Sprungwert macht das Spielgefühl. Es ist eine wiederholte Wechselwirkung aus **räumlicher Positionierung, zeitlicher Entscheidung, lesbarer Gefahr, neuer Handlungsoption und messbarem Kompetenzzuwachs**. Einfachheit der Eingabe darf mit komplexen Situationen zusammengehen. Schwierigkeit ist kein Selbstzweck.

| Ebene | Spielerfrage | Regelmäßiges Feedback | Möglicher Fehlentwurf |
|---|---|---|---|
| 0–1 s | Treffe ich gerade, bin ich sicher, kann ich landen? | eindeutiges Schuss-, Kontakt-, Schadens-, Landungsfeedback | Kollision unsichtbar, Input wirkt verzögert |
| 1–8 s | Welche Aktion passt zu dieser Situation? | Vorzeichen, Raum, Timingfenster, Angriffserholung | Schießen oder Dash ist immer optimal |
| 8–45 s | Verstehe ich das Muster, kann ich es variieren? | erkennbare Verbesserung und Abschluss | Wiederholung ohne neue Frage |
| einige Minuten | Lohnt die nächste Herausforderung, was habe ich gelernt? | Checkpoint, optionale Entdeckung, Boss | lange Pflichtwiederholung, unlesbare Abzweigung |
| Kampagne | Was ermöglicht der Gewinn, wohin gehe ich danach? | Werkzeug sichtbar freigeschaltet und sinnvoll einsetzbar | bloßer Nummernfortschritt oder Sackgasse |

Zeitbereiche sind **eigene Analysefenster**, keine aus Mega Man gemessenen Intervalle. Prüfe jede Ebene separat: Eine schlechte Mikroaktion zerstört die Makroschleife; ein schöner Boss rettet kein schlechtes Laufgefühl.

## 2. Die historische Entwicklung als sieben Designfragen
Quellenanker siehe full-comparison.md und Einzelberichte. Keine absoluten Designranglisten.

**CL01 – Freiheit versus Erreichbarkeit (P01/P04).** Missionen frei anwählbar, neue Waffen nach Siegen. Die wichtigste Frage ist nicht, wie viele Ausgänge es gibt, sondern ob jede angebotene Wahl eine verständliche, lösbare Handlungskette eröffnet. Stelle eine potenziell nützliche Fähigkeit dar, aber zwinge nicht zum Erraten von Abhängigkeiten. Jedes Werkzeug braucht einen erreichbaren ersten Test. Gegenprobe: Spieler startet mit ungünstigster plausibler Auswahl, null Spezialenergie, ohne Wiki. Kann er normal gewinnen oder sicher zurück?

**CL02 – Wiederholbarkeit und Waffenökonomie (D01/P02/P05).** Kitamura berichtet, Gegnergruppen mit abgestufter Schwierigkeit und einem leichteren Abschluss konzipiert zu haben. Er maß Bewegungsdauer für die Umfangsplanung. Das inspiriert einen Rhythmus, bei dem Abschluss und Erinnerung an Kompetenz wichtiger sind als konstante Steigerung. Nicht starr exakt dieselbe Wellenanzahl kopieren. Eigener Versuch: zwei Varianten derselben Originalbegegnung, gleiche Gegnerart und Gesamtzahl, A stetig steigend, B nach schwierigerem Moment kurze souveräne Anwendung; vergleiche Abbrüche, Neustarts und Wiederholungswunsch. Für Spezialwaffen separate Tests mit engen Ressourcen und mehreren Rollen; eine omnipotente Waffe entwertet den Erwerb der übrigen.

**CL03 – Horizontaler Raum als Aktion (P03/P06).** Eine schneller/anders dimensionierte Bewegung ändert die Bedeutung von Abstand und Angriff. Beim Entwurf eines Dashs oder anderen Manövers ist deshalb zu prüfen, ob er Kampf überspringt, Durchgänge oder Kamera-Sichtweiten entwertet oder neue reaktive Lösungen eröffnet. Eigene Variante nur mit deutlich erkennbarem Zustand, getrenntem Bewegungs- und Kollisionsmodell, Abbruch an Wand, Kante und Treffer. Pflichtsprünge ohne Dash. Konterprobe: die gleiche neutrale Arena mit und ohne Zusatzaktion; untersuche freiwillige Nutzung statt vorgeschriebener Tastenfolgen.

**CL04–06 – Komplexität muss sich amortisieren (P08/P50/P11).** Aufladen, Hilfen und Transformationszustände erweitern den Werkzeugkasten in unterschiedlichen Dimensionen: Angriffszeit, autonome Unterstützung, räumliche Reichweite. Ein neuer Zustand verändert nicht nur das Zahlenblatt; er verdoppelt zumindest bestimmte Input-/Collision-/Reset-Kombinationen. Das begründet ein Featurebudget. Berechne nicht die Zahl aller theoretischen Kombinationen als tatsächliche Arbeit: Eine Coverage-Matrix identifiziert erreichbare Kombinationen. Ein nicht erreichbarer Zustand wird als absichtlich verboten getestet. CL05s Sammel-/Hilfsmechanik zeigt eine sekundäre Motivation; CL06s Einschränkungen bei alternativer Körperform dienen als Gegenbeispiel zur pauschalen Verbesserung aller Eigenschaften. Im eigenen Spiel zuerst genau eine ergänzende Mechanik nach stabiler Basis freigeben.
 
**CL07–08 – Präsentation, Ökonomie und Modi (P12/13/14/R29/30).** Shop und außergewöhnliche Passagen verschieben die Aufmerksamkeit. Eine schöne Inszenierung darf aber nicht plötzlich andere physische Regeln verstecken. Trenne Hauptweg, optionale Ressourcenwege und Modi. Klare Ein-/Ausgangszustände, unveränderte Kernsteuerung soweit möglich; kein Pflichtkauf. Eine optionale Fähigkeit darf nicht nur in einer unklaren Geheimkammer relevant sein. Versuche ein identisches, originelles Level mit und ohne Shop/optionalen Bonus; beobachte, ob der nächste Start schneller verständlich und abwechslungsreicher wird. Shop erst nach bewiesenem Kernloop.

**CL09–10 – Reduktion und Zugänglichkeit (D04/D15/D16/P15/P16).** Der bewusst reduzierte Aktionsumfang ist ein relevantes Gegenbeispiel zu Featureaddition. Entwicklerzeugnisse von MM10 beschreiben Anpassungen am Schaden, an Gegnern und Hilfen, nachdem die Zielsetzung von MM9 auch Rückkehrer überfordert hatte. Das ist keine statistische Untersuchung. Konsequenz: Ein anspruchsvoller Standardmodus und unabhängige Lernhilfen können nebeneinander bestehen. Gib praktisch wirksame Hilfen (Reaktion, Wiederholung, Wahrnehmung, Eingabe) statt allein HP zu ändern. Keine schlechtere Erzählung oder Pflicht-Belohnung für leichtere Einstellungen.

**CL11 – Moderne Darstellung ohne visuelle Überlastung (D05/D23/D24/P18).** Oda/Tsuchiya beschreiben die Verbindung verständlicher Bossidee und thematischem Arbeitsplatz, dazu die Entscheidung gegen zu komplexe Kombinationen von temporären Gear- und Spezialeffekten. Die Kunst sollte die Grundaktionen stützen. Unsere Schlussfolgerung: Bossprinzip → glaubwürdige Funktion der eigenen Welt → Fehlzustand → sichtbare Gefahr → erneute Anwendung → eigene Belohnung. Visuelle oder mechanische Erweiterungen brauchen ein nachweisbares Problem, Einsatzgelegenheiten, Eingabe- und Testbudget. Keine Gear-Kopie. Ein optionaler langsamerer Assist-Modus oder anderes eigenes System muss Simulation, Kamera, Audio und Input bewusst behandeln.

## 3. Werkzeuge als Verben statt als Schadensliste
Entwurfsraum (abstrakt, keine Originalwaffenmatrix):
- gerade, schnelle Basislinie: sichere Distanz, keine knappe Spezialressource;
- Richtung/Fläche: löst Konstellationen, nicht jeden Einzelgegner;
- zeitversetzte Wirkung: Planung statt Sofortreaktion;
- kontrollierende Wirkung: verändert Angriffspausen, die Kontrolle selbst ist begrenzt;
- Bewegung/Geometrie: eröffnet optionale Route ohne unverzichtbare Basissprünge zu entwerten;
- defensive Wirkung: kostet Aktivzeit/Energie oder lässt eine andere Gefahr offen.

Jede neue Fähigkeit erhält ein kurzes eigenes Demonstrationsfenster nach Erwerb; Spieler muss ihre Wirkung und Grenze erkennen. Prüfe freiwilligen Einsatz mindestens in Einzelziel, Gruppe, Deckung, entfernter/hoch positionierter Bedrohung und Boss. Eine positive Eigenschaft (z.B. geringere Zielarbeit) ist ein echter Vorteil auch ohne höheren Schaden. Gegenprobe null Spezialenergie und Entleerung mitten im Bosskampf. Eine Basiswaffe, die beim Wechsel verloren geht, führt zu einem Designfehler, nicht zu Schwierigkeit.

## 4. Gegner gestalten Raum, nicht bloß HP
Eine Gegnerrolle stellt eine präzise Frage: Stehen bleiben oder springen, vorgreifen oder warten, auf derselben Ebene bleiben oder Höhe wechseln? Ein einzelnes Verhalten kann bei anderer Standflächenbreite, Sichtlinie, Startdistanz oder Bewegungsphase eine neue Frage stellen.
- Bedrohungselemente getrennt parametrisieren: Standort, Aktivierungsbedingung, Warnung, aktive Hülle, Recovery und Ausstieg.
- Eine Veränderung am Terrain ist ein anderes Experiment als eine schnellere Attacke. Nicht beides gleichzeitig bis der Grund klar ist.
- Nach schwieriger Kombination eine leicht lesbare Anwendung anbieten. Dieser Abschnitt ist ein eigenes Kompetenzsignal, kein belangloser Leerlauf.
- Gefahrenbudget nicht nur zählen: zwei gleichzeitig sichere Gegenaktionen können unvereinbar sein (z. B. springen und ducken). Eine echte freie zeitliche Route nachweisen.
- In einer flüssig scrollenden Kamera ist eine Encounter-Grenze keine harte Bildgrenze. Aktive Gegner und Projektile folgen einer bewusst definierten Lebenszyklusregel.

## 5. Boss als lesbare Prüfung und Belohnung
Ein Boss macht vorher geübte Entscheidungen relevant, aber darf überraschend sein. Überraschung = Kombination bekannter Signale, kein erstmalig unsichtbarer Schaden. Definiere ein eigenes Motiv, zwei oder drei Kernfragen, die Gegenreaktion, ein verständliches Trefferfenster und eine sichtbare Phase.
Beispiel für einen *beliebigen* Originalboss: Industrieller Lastregler trägt sichtbare Energieplatten und versperrt bei Überlastung Bereiche seitlich. Vorwarnung über gerichtete Bewegung und Formsignal; Spieler entscheidet zwischen sicherer Position und kurzes Schussfenster. Das Motiv ist Anlass, keine Vorgabe für genaue Angriffsmuster. Der zugehörige Level vermittelt räumliche Umordnung ohne identisches Bossablauftraining. Belohnung bietet z. B. situationsgebundenen Raumgewinn; keine Pflichtschwäche im nächsten Level.
- Setze HP aus gemessener Anzahl beabsichtigter Bosszyklen ab; nicht aus einem willkürlich hohen Wert.
- Nutzbare Trefferzeit / Zykluszeit (duty cycle) und Projektilreisezeit berücksichtigen. Prüfe tatsächliche offene Fenster am weitesten legalen Standort.
- Bei Phasewechsel keine aktive Attacke überraschend abbrechen und sofort neue Gefahr erzeugen. Priorität und Schutzfenster deklarieren.
- Nach Tod: sofortiger verständlicher Wiederanlauf. Nach Sieg: genau eine dauerhafte Belohnung, klare neue Wahl. Keine Lost-Pickup-Situation.

## 6. Reproduzierbare Lernkurven statt Nostalgie
Messblatt je eigener Stage: Hypothese, Commit, Inputgerät, Profil, Erst-/Wiederholung, Abschnitt-ID, Zeit bis erster Entscheidung, Todesursache, Zeit bis nächster Entscheidung, HP/Energie am Ausgang, Waffennutzung, Pfad, beobachtete Missverständnisse, HUD-/Gefahrenlesbarkeit. Keine nachträgliche Auswahl nur erfolgreicher Läufe.
Vergleichspaare:
- Basisbewegung gegen Basis + Extraaktion; gleiche Lernaufgaben.
- Unbekannter gegen bekannter Encounter; wiederkehrender Spieler darf effizienter werden, Anfänger darf trotzdem erkennen, was zu tun ist.
- Niedrige gegen hohe Spezialressource; Hauptpfad lösbar.
- Farb-/Pixel-Look aus gegen an; identische Physik, Sicht-/Reaktionsprobe.
- Normalprofil und ein Hilfsprofil; Timing-Schwelle und Assistenz separat dokumentiert.
- Boss mit W01 und situativ nützlichem Werkzeug; Basisloop nicht trivial, Belohnung nicht dominant.

Wenn subjektiver Spielspaß bewertet werden soll, braucht es freiwillige Menschen. Agenten werden für reproduzierbare Zustände, Regression und offensichtliche visuelle Mängel eingesetzt; sie können nicht menschliche Zufriedenheit messen.

## 7. Originalität als Gestaltungsmotor
Abstrakte Funktionsfamilien und Genres sind Ausgangspunkt, nie konkrete Serienfiguren, Levelgeometrien, Namen, Angriffschoreografien, Musik, UI oder exakte Daten. Neuheit kommt aus eigenem Motiv, neuem Raum, eigenen Regeln, eigener visueller Form und eigenen Messwerten. Kein ROM, keine extrahierten Sprites, kein Nachbau per Screenshot. Die Designentscheidung bleibt im eigenen Projekt dokumentiert.
