# CL01 – Mega Man (NES, 1987): Begründung der Formel
Status: **researched** (intensive dokumentengestützte Einzeltitelanalyse, kein eigener Playtest). Untersuchung 2026-12-24. Gemeint ist die ursprüngliche NES-Fassung; die Jahresangabe bezeichnet die japanische Erstausgabe. Regionale Details und spätere Sammlungsfunktionen nicht vermischen.

## 1. Befunde und Bezugsrahmen
- A: Capcom beschreibt freie Levelwahl und Belohnungen durch gegnerspezifische Fähigkeiten (P01). Das US-Handbuch beschreibt Lebens-/Waffenenergie, zusätzliche Leben und eine separat erhältliche temporäre Plattformfähigkeit (P04).
- C: Sechs anfänglich offene Missionen, daran anschließende Finalkampagne; absolvierte Missionen können erneut betreten werden und enthalten erneut den Boss (R01, R02). Spezialwaffen werden während des Levels über Energievorräte begrenzt (R01).
- A/C: Punktesystem im Handbuch (P04), aber kein aus den Quellen belegter persistenter Fortschritt wie in Teil 2. Die fehlende Passwortfunktion ist im Vergleichsrahmen eine Eigenschaft der Originalfassung, nicht der Legacy Collection.
- D: Das Design sollte wiederholbare, kompakte Action ermöglichen; Kitamuras rückblickendes Interview beschreibt Schwierigkeitsgestaltung über Positionierung und Geländeeinwirkung (D01). Das ist eine dokumentierte Absicht, keine Messung realer Schwierigkeit jedes Levels.

## 2. Kernschleife und Entscheidungen
Spielwahl → Bewegungs-/Kampfaufgabe → Prüfung durch Endgegner → neues Werkzeug → neue Wahl. Diese Schleife verknüpft zwei Formen des Fortschritts: der Spielcharakter bekommt Handlungsmöglichkeiten, der Spieler erwirbt Wissen. Das Spiel erlaubt früh einen Versuch in einer anderen Mission, falls eine zu schwer erscheint. Diese Freiheit funktioniert nur, wenn zumindest einige Startwege ohne Vorwissen realistisch und die Alternativen erkennbar sind. Ein Anfänger kann die Stärke eines Gegners anhand seines Designs nicht zwingend ableiten.

Die Basisaktion setzt auf Positionierung und Timing statt komplexe Befehlsketten. Keine Aussage über konkrete Sprungkurven, Geschwindigkeit, Latenz, Pixelgrößen oder Kollisionsfenster: nicht gemessen. Niedrige Eingabekomplexität kann hohe räumliche Komplexität tragen, vorausgesetzt dass Gefahren vor der Entscheidung sichtbar werden.

## 3. Bewegungs- und Gefahrenanalyse
- Horizontale Bewegung, Sprung, Leiter und Schuss bilden unterschiedliche Zustände. Kanten und Übergänge sind eigenständige Fehlerquellen; ein korrekt geplanter Sprung kann durch Kontakt oder Bewegungsplattformen scheitern.
- Eine sichere Zone sollte notwendige Distanz und Zeitpunkt einer Aktion vermitteln. Bei beweglichen Flächen und periodisch verfügbaren Standflächen sollte man mindestens einen vollständigen Zyklus ansehen können, ohne bestraft zu werden; das ist eine eigene Designfolgerung, keine Behauptung über alle Originalräume.
- Sekundäre Spielbeobachtungen nennen Stacheln als sofort tödlich, auch während kurzer Trefferunverwundbarkeit (R03); hier ist das zu prüfende Problem die Abweichung von einer sonst erlernten Schutzregel. Moderne Variante: tödliche Umgebungsgefahren ausdrücklich visuell und mechanisch abgrenzen und Konsistenz innerhalb derselben Gefahrenfamilie sicherstellen.

## 4. Sechs Missionen und Boss-/Waffenrollen (Faktenanker R01, R02, R04, P04)
Keine originalen Raumfolgen, Trefferwerte oder Bossabläufe. Die letzte Spalte ist unsere eigene analytische Übertragung.

| Referenz | Dokumentierter Systemschwerpunkt / Belohnung | Designfrage |
|---|---|---|
| Cut Man | Fliegende und stationäre Gefahren, vertikale Elemente; Rolling Cutter | Trifft ein zurückkehrender Angriff zuverlässig und ist der Rückweg für den Spieler nachvollziehbar? |
| Guts Man | Bewegliche Träger als Timing-Aufgabe; Super Arm interagiert mit bestimmten Objekten | Kann eine reine Traversal-Herausforderung zunächst gefahrlos erlernt werden? Haben umgebungsabhängige Werkzeuge eine sinnvolle zweite Funktion? |
| Ice Man | Zeitlich wechselnde Standflächen; Ice Slasher | Muss ein Spieler die Phase auswendig verstehen oder kann er sie beobachten und sicher reagieren? Kontrolleffekte müssen einen sichtbaren Zustand erzeugen. |
| Bomb Man | Projektil- und Explosionsgefahren; Hyper Bomb | Verzögerte Wirkung: lohnt sich Vorplanung gegen sich bewegende Ziele? Ist der erwartete Wirkbereich verständlich? |
| Fire Man | Feuer als thematische Gefahrenfamilie; Fire Storm | Kann eine defensive/angreifende Kombination lesbar sein, ohne andere Waffen überflüssig zu machen? |
| Elec Man | Vertikales Traversal, Separatfund Magnet Beam, Thunder Beam | Gezielte Fern- und Richtungsabdeckung als Rollenoption; vertikale Räume brauchen faire Sichtbarkeit und Rückwege. |

Die sechs Belohnungen haben nicht nur unterschiedliche Schadensrollen; einige ändern auch den Umgang mit Umgebung oder Gegnerzuständen. Die genauen Einzelinteraktionen sind nicht vollständig durch Primärquellen bestätigt (R01–R04); keine exakten Werte in den Designregeln verwenden.

## 5. Bossdesign und Ressourcensystem
Ein Endgegner verdichtet Bewegung, Angriffsbeobachtung und Ressourcenentscheidung. Ausrüstungsvorteile erleichtern Wiederholung, können aber bei zu hohem Multiplikator das gesamte Erlernen des Gegners ersetzen. R01/R02 dokumentieren unterschiedliche Waffenwirksamkeit; dies ist keine Begründung für eine verpflichtende perfekte Lösung. Das eigene Projekt braucht einen regulären Basispfad für den Kampffortschritt und wegweisendes Feedback über resistente Ziele. Gestalte potentielle Statuswirkungen separat von Schaden. Eine Angriffswirkung ist nur dann vollwertig, wenn sie in normalen Räumen und in mindestens einer besonderen Herausforderung eine Rolle besitzt.

P04 dokumentiert zwei getrennte Energieanzeigen und Auffüllobjekte. Daraus folgt nicht, dass jeder Spezialangriff eine Munition besitzen muss; ein Abklingmodell ist ebenfalls möglich. Erstelle eine Testmatrix (Bedrohungsrolle × Werkzeugwirkung × verfügbare Ressourcen). Betrachte Nutzungsbreite, Fehlertoleranz und Erholbarkeit nach Fehlschüssen getrennt von maximalem Schaden.

## 6. Kritische Befunde
- **Verdeckte Voraussetzung:** Magnet Beam muss für den regulären Abschluss vorhanden sein (R05, R03). Er kann grundsätzlich beim Besuch einer Mission übersehen werden, obwohl alle Endgegner bereits erledigt sind. Rückkehr ist möglich, aber die Konsequenz wird spät sichtbar. Das ist ein Progressionsproblem, kein dauerhaftes globales Softlock-Urteil. Eigene Regel: benötigtes Werkzeug garantieren, vor Eintritt prüfen oder einen verständlichen Rückweg anbieten.
- **Wiederholungskosten:** Bei erneuten Besuchen kann ein bereits besiegter Endgegner erneut zu bewältigen sein (R01). Das kann als Meisterschaftsprüfung sinnvoll sein, für das Nachholen eines Pflichtobjekts jedoch Reibung erzeugen. Trenne freiwillige Wiederholung von notwendiger Inventarkorrektur.
- **Strafe:** Punktesystem und Leben erzeugen Arcade-Druck. Für längere moderne Kampagnen sind nachvollziehbare Checkpoints und Persistenz bessere Kandidaten als unreflektierte Übernahme. Punktwertung kann optional mit Medaillen und Wiederholungsmodus verbunden werden.
- **Kontext:** Hardwaregrenzen und damalige Konsolenkonventionen dürfen nicht mit modernen Designzielen verwechselt werden (D01).

## 7. Originale Transferexperimente
| ID | Entwurf (nicht aus dem Spiel kopiert) | Messung und Gegenprobe |
|---|---|---|
| T101 | Drei neutrale Challenge-Module mit frei wählbarem Beginn und universellem Basiswerkzeug | Jede Startoption mit Startinventar durchlaufen; Abbruchursache kodieren. Kontrollvariante mit fixer Auswahl vergleichen. |
| T102 | Ein Werkzeug, das ein neutrales bewegliches Objekt zeitweise stabilisiert | Test im optionalen und verpflichtenden Kontext. Fehlende Energie, Fehleinsatz und fehlendes Inventar simulieren; immer Rückweg. |
| T103 | Eine Kontaktgefahr in zwei deutlich unterscheidbaren Gefahrenklassen | Test mit/ohne Trefferunverwundbarkeit; Spieler benennt erwartete Konsequenz, bevor er den Bereich betritt. |
| T104 | Challenge mit optionaler alternativer Fernwirkung | Miss Trefferquote, Einsatzvielfalt und Basiserfolgsrate; ein stärkeres Werkzeug darf nicht alle Rollen dominieren. |

## 8. Grenzen und nächster Prüfschritt
Keine echte Spielsession, keine Frame-/Timing-Messung, keine genaue Schwierigkeitsrangliste. Bitte später Original-NES oder eindeutig spezifizierte lizenzierte Fassung mit Controller spielen; Eingabegerät, Displayfrequenz und Variante dokumentieren. Alle sechs Missionen mit Basiswerkzeug stichprobenartig prüfen; Pflichterwerb, Ressourcenfehler und Rückkehr bewusst testen. Erst dann den verified-Status prüfen.

## Vertiefung v0.8.0 – Entscheidungs- und Engine-Labor (H)

**Entwurfsentscheidung: Freiheit muss echte Ausweichbarkeit sein.** P01 belegt die Grundschleife; D01 belegt den Schwerpunkt auf Position und Gelände. Unterscheide graphische Erreichbarkeit von praktisch angenehmer Startauswahl. Wenn sämtliche zuerst sichtbaren Wege für Anfänger technisch möglich, aber ähnlich schwierig sind, ist die Wahl nur formal frei. In einem eigenen Testbuild zunächst drei neutral benannte Starts mit unterschiedlicher Anforderung (Timing, Raumlesen, Zielpriorität) erproben, ohne stärkere Pflichtausrüstung. Beobachte, ob ein Spieler nach Misserfolg freiwillig einen anderen Weg probiert und mit neu erworbenem Wissen zurückkehrt. Erfasse erste Wahl, Zeit bis zur ersten verständlichen Niederlage, Rückkehr und Zielerreichung, nicht nur Clear-Rate. Ein optionaler Weg soll eine neue Entscheidung eröffnen statt ein verstecktes Pflichtwerkzeug zu enthalten. Übertrage das Experiment auf acht eigene Missionen erst bei stabiler Slice.
UE: StageId plus klar definierte prerequisites und reward IDs; Reentry darf Score/Reward nicht duplizieren. Stufe A: leere Spezialenergie; Stufe B: bereits bekannte Waffe; Stufe C: neue Session/Save. Die Hauptmission bleibt in allen angekündigten Startlagen verfügbar. Keine historischen Originalwerte oder Layouts.
