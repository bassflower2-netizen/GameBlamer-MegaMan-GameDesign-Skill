# Verbindliche Qualitätsregeln aus Classic 1–3
Die Regeln E01–E16 werden bei Entwicklung eines originellen Action-Plattformspiels als Prüfaufträge angewandt. Quellensynthese: research/classic/early-comparison.md. Nicht alle Regeln sind universell; dokumentierte Abweichung ist zulässig, wenn ein klarer Designzweck und bestandene Gegenprobe vorliegen. P0 bedeutet Freigabeblocker, nicht festgelegte Engine.

| ID/Priorität | Regel | Mess-/Prüfverfahren | Gegenprobe |
|---|---|---|---|
| E01 P0 | Jedes als frei zugängliche Ziel ist grundsätzlich mit Startinventar lösbar. | Erreichbarkeit und normaler Abschluss je Startwahl. | Ziel bewusst mit leerem Spezialinventar betreten. |
| E02 P0 | Pflichtschlüssel nicht spät als scheinbar optionalen Fund bestrafen. | Alle Eintrittsbedingungen deklarieren; Pflichtbesitz oder Rückkehr beweisen. | Fehlenden Schlüssel simulieren. |
| E03 P0 | Kein irreversibles Aufbrauchen einer Pflichtressource. | Erreichbare Zustände auf Rückkehr/Sieg prüfen. | Nullenergie, Fehleinsatz und Neustart erzwingen. |
| E04 P0 | Gefahren müssen vor der verpflichtenden Eingabe wahrnehmbar sein. | Kamera- und Warnungstest mit verschiedenen Geschwindigkeiten. | Effekte reduziert, Erstversuch ohne Hinweise von außen. |
| E05 P0 | Angriff und Collider bilden auch im Spezialzustand dieselbe sichtbare Logik. | Start/Ende, Blockierung, Kante, Treffer und gleichzeitige Eingaben prüfen. | Rückkehr zur großen Kollisionsform unter einer niedrigen Decke. |
| E06 P0 | Zufällige/wechselnde Gefahren geben ausreichend Reaktions- bzw. Ausweichmöglichkeit. | Szenarien mit minimaler/maximaler Geschwindigkeit und Sicht prüfen. | Schlimmste erlaubte Überlagerung von Gefahren. |
| E07 P1 | Ein primäres Lernziel pro neuem Modul. | Designkarte benennt Aktion, Feedback, Auswirkung und Variante. | Kann Testperson Ziel nach erstem Durchgang beschreiben? |
| E08 P1 | Variation durch Umgebung und Zustand, nicht nur durch Gegnerzahl. | Vergleich gleicher Rolle in zwei originellen Kontexten. | Tatsächlich freie Ausweichfläche nachweisen. |
| E09 P1 | Entlastung nach hoher Anforderung, ohne routinemäßige Streckung. | Versuchszahl und Kompetenzgefühl im A/B-Test. | Gruppe mit anderer Druckkurve vergleichen. |
| E10 P1 | Keine globale Dominanz einer besonderen Waffe. | Rollenmatrix und reale Nutzung auswerten. | Mutwillig nur die stärkste Option nutzen und prüfen, ob fast überall gleich sinnvoll. |
| E11 P1 | Eine Fähigkeit besitzt nachvollziehbaren situativen Nutzen und Aufwand. | Projektilbahn, Trefferfenster, Verbrauch, Zugriff und Gegenmaßnahmen testen. | Spezialfähigkeit gegenüber Basisaktion vergleichen. |
| E12 P1 | Regulärer Bossfortschritt ist nicht an eine heimliche einzige Lösung gebunden. | Basisweg bzw. ausdrücklich erklärtes, erholbares Rätsel prüfen. | Inventar ohne Spezialwerkzeug und neutraler Einstieg. |
| E13 P1 | Zusatzbewegung eröffnet eine andere Strategie und endet sicher. | Zustandsautomat, Priorität und Abbruch prüfen. | Alternative Basiseingabe und Randfälle durchführen. |
| E14 P1 | Finale baut auf bereits vermittelt/erlernbaren Regeln auf. | Abhängigkeitsgraph aus Lernzielen und Prüfungen. | Unbekanntes Pflichtkonzept vor Abschluss einspeisen; muss erkannt werden. |
| E15 P1 | Wiederkehrende Pflichtinhalte erfordern eine neue Entscheidung oder neue Information. | Vergleich der vorherigen und neuen Aufgabe; Abbruch-/Lernzeit messen. | Reiner Gesundheitsmultiplikator zählt nicht als neue Rolle. |
| E16 P1 | Komfort, Schwierigkeit und Fortschritt nicht vermischen. | Save/Load, Wiedereinstieg, Hilfen und Basissituation getrennt testen. | Ressourcenverbrauch und Besitz über Reload prüfen. |

## Testdaten
Keine Messschwellen aus den Referenzspielen übernehmen. Projekt legt vor der Messung Zielwerte und akzeptable Abweichungen offen fest, je nach Zielgruppe. Bei jeder Regel dokumentiere Ergebnis, verwendete Szene, Parameter, Version und Fehlerursache. Nicht ausgeführte Tests kennzeichnen.
