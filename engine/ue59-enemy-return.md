# Gegner bei Rückkehr, Streaming und Neustart

## Designentscheidung für den ersten Testabschnitt

In einem frei scrollenden Abschnitt kann der Spieler häufig die Richtung wechseln. D01 regt bewusste Gegnerplatzierung an. D07 motiviert eine Kamera, die den aktuellen Spielzustand berücksichtigt. Die konkrete Regel hier ist ein Projektvorschlag. Verwundete Standardgegner behalten ihre HP beim Zurücklaufen. Besiegte Gegner bleiben bis zum nächsten Versuch besiegt. Ein echter Checkpoint-Neustart setzt diese normalen Gegner zurück. Die Kampagnenlogik entscheidet separat über dauerhafte Bossbelohnungen und bereits gesammelte Gegenstände. Dieses Modell beschreibt keine gemessenen Wiederkehrregeln eines Classic-Titels.

Für eine Prüfung der früheren Entscheidung aus der Prüfbrücke bietet sich ein kleiner Umweg an. Der Prüfer steht vor einer Abzweigung. Auf dem Nebenpfad kann der Spieler ein optionales Werkzeug testen. Bei der Rückkehr soll verständlich sein, warum der Prüfer noch fehlt oder mit weniger HP zurückkommt. Ein auf dem Rückweg erneut aktiver Gegner braucht wieder eine sichtbare Vorwarnung. Das Zwischenstück darf keine kostenlose Quelle unendlich vieler Belohnungen werden.

Alternative für eine bewusst wiederkehrende Patrouille. Gib ihr eine erkennbare Rückkehrbedingung in der Spielwelt, etwa sichtbare Ablösung nach Umlegen eines Schalters. Behandle sie als eigene Begegnung mit nachvollziehbarer ID. Ein wackelnder Kamerarand ist eine schlechte Ursache für die Rückkehr. Vergleiche beide Varianten hinsichtlich Rückwegzeit, wahrgenommener Wirkung des ersten Sieges, unerwartetem Schaden und Wiederholungswunsch.

## UE-Aufteilung

P124 weist darauf hin, dass EndPlay beim Entladen eines Streaming-Levels ausgeführt werden kann und bei schneller Rückkehr unter bestimmten Bedingungen dieselbe Instanz mitsamt alten Variablen wiederverwendet werden kann. P33 und P117 behandeln Timer. Daraus folgt für diesen Entwurf eine explizite Rücknahme und erneute Bindung.

- **Dauerhafter Zustand im laufenden Abschnitt.** Der vorhandene EncounterDirector oder vergleichbare Besitzer bleibt außerhalb des entladbaren Gegnerabschnitts. Schlüssel aus Stage-ID und platzierter Gegner-ID. Keine Schlüssel aus flüchtigen Arraypositionen oder Speicheradressen. Der Besitzer verwaltet Rest-HP, Besiegt-Status und Versuch. Bei vollständigem Mapwechsel erforderliche Regeln im übergeordneten Spielablauf sichern. Ein Besitzer innerhalb der entladenen Map würde selbst verschwinden.
- **Kurzlebige Darstellung.** Der Actor hält Animation, lokale Trefferformen, Materialinstanzen und Referenzen auf laufende Aktionen. Bei Rücknahme zuerst Schadensberechtigung sperren. Timer, Delegates, Angriffsplätze, aktive Trefferflächen, Zielreferenzen, Audio und VFX kontrolliert entfernen. Gepoolte Instanzen benötigen denselben Weg beim Deaktivieren. Beim erneuten Binden die aktuellen HP des Besitzers verwenden und Darstellungszustand, Animation, Ausrichtung, Geschwindigkeit und Warnung explizit initialisieren.
- **Veraltete Aufrufe.** Jede Ladeanfrage erhält ein unveränderliches Ticket aus Slot, Versuch und Generation. Ein erneuter Spawn im selben Versuch hat dieselbe Platz-ID, aber eine neue Generation. Beim Angriffsstart zusätzlich die lokale AttackSerial speichern. Bei jedem verzögerten Aufruf beide Identitäten vor jeder Wirkung gegen den aktuellen Besitzer prüfen. Ein Angriffsobjekt kann intern immer noch gültig wirken, obwohl sein Besitzer längst zurückgegeben wurde.
- **Timing.** Das Beispiel nutzt die Entfernung des festen Ankers zur spielbaren Sichtfläche. Für ein X-Intervall [L,R] und Anker X ist sie max(L−X, 0, X−R). Bei vertikalen Abzweigungen zusätzlich Höhenband und zugehörigen Raum prüfen. Ab 100 cm oder näher anfordern, erst ab 170 cm Entfernung freigeben. Die Werte sind Testannahmen. Echte Vorlaufstrecke aus schnellster Annäherung, Ladezeit und Reserve kalibrieren. Auf Sichtprüfung und sicheren Eintritt bestehen, auch wenn ein Asset verspätet eintrifft.

## C++17-Beispiel und Blueprint-Übertragung

examples/cpp/EncounterSlot.h bildet vier Zustände für genau einen normalen Gegner ab. Beispiele nur innerhalb des Game Threads ohne parallele Änderungen verwenden. Testprogramm examples/cpp/TestEncounterSlot.cpp verwendet zusätzlich AttackWindow.h. Keine Datei mit main in ein UE-Modul kopieren.

    g++ -std=c++17 -Wall -Wextra -Werror -pedantic examples/cpp/TestEncounterSlot.cpp -o /tmp/slot && /tmp/slot

| Vorgang | Wirkung und Rückgabewert |
|---|---|
| Observe(Attempt, Distance) | true ausschließlich bei neu anzustoßender Anforderung. Beim Überschreiten der äußeren Schwelle kann der Zustand trotz false auf Away wechseln. Vorherigen Zustand und Ticket für die Rücknahme sichern. |
| Complete(Ticket, Success) | true bedeutet, dass die Antwort zur offenen Anforderung gehörte. Bei Success=false geht der Slot wieder auf Away. Erst bei Present die Instanz spielbereit schalten. |
| Owns(Ticket) | true nur für die aktuelle gebundene Instanz. Vor Angriff, Schadensannahme und Belohnungsereignissen prüfen. |
| Retire(Ticket) | Beendet nur die exakt passende laufende Anfrage oder Bindung. Ein alter EndPlay-Aufruf darf keinen Nachfolger entfernen. |
| ApplyResolvedDamage(Ticket, Amount) | true ausschließlich beim erstmaligen Besiegen. Auch bei false kann HP gesunken sein. Nur bereits bestätigten, deduplizierten Schaden übergeben. |
| Restart(Next) | Erfordert größeren Versuchszähler. Setzt Standard-HP und lokale Generation zurück. Alte Tickets bleiben wegen der neuen Versuchsnummer gesperrt. |

### Ablauf im Projekt

1. Vor Observe das frühere Ticket, die zugehörige schwache Actorreferenz und den Zustand sichern. Bei Übergang auf Away ausschließlich diese Referenz zurücknehmen. Eine fehlende Instanz kann eine noch ausstehende Ladung bedeuten. Nach erfolgter Rücknahme dieselbe Freigabe über EndPlay ohne zusätzliche Wirkung zulassen.
2. Bei neuer Anforderung das soeben erzeugte Ticket als Wert in die asynchrone Anfrage übernehmen. Das Laden von Klassen oder Assets darf noch keinen Schaden oder automatischen Belohnungs-Trigger erzeugen. Bei Fehlschlag eine begrenzte Wartezeit und Diagnose vor erneutem Versuch vorsehen. Der portable Kern enthält keinen Backoff. Endlose neue Anfragen pro Frame vermeiden.
3. Bei erfolgreicher Rückmeldung erst die Gültigkeit des übergeordneten Besitzers und den zugehörigen Weltkontext prüfen. Nur die zum Ticket gehörende Instanz binden. Bei veralteter Antwort den alten Vorgang bereinigen. Eine bereits anderweitig gebundene Poolinstanz darf dabei nicht versehentlich zurückgegeben werden. Bei fehlgeschlagener Initialisierung Bindung wieder lösen.
4. Eine neue Figur benötigt freien Platz. Wenn der Spieler bereits auf dem Anker steht, Aktivierung verschieben oder einen geprüften Ausweichanker wählen. Dieses Verhalten separat von der Vorladeentfernung führen. Die vorgeschaltete Warnung mit cue-visibility prüfen.
5. Schaden in einer Richtung verbuchen. Wenn das Projekt bereits eine zuständige HealthComponent hat, die Slot-Logik an deren bestätigte Ereignisse anpassen. Einen zweiten HP-Abzug vermeiden. Besiegt-Status vor dem Entfernen der Figur speichern. Das einmalige Ereignis kann den Auftrag zur Belohnung auslösen. Dauerhafte Vergabe bleibt durch das bestehende Kampagnensystem abgesichert.
6. Bei Neustart zuerst alte Anfragen und Wirkungen logisch sperren, danach konkrete Instanzen aufräumen und erst dann den neuen Versuch anfordern. Bei vollständigem Neubau des Besitzers zusätzlich eine übergeordnete Lauf-ID oder eine schwache Bindung an den alten Besitzer nutzen. Die Zahlenkombination allein ist nicht über zerstörte und neu erstellte Register hinweg eindeutig.

Der portable Test pendelt hundertmal zwischen zwei Abständen, entfernt und bindet einen verletzten Gegner neu und simuliert dann ein verspätetes Angriffsereignis mit intern gültigem Ticket. Er prüft weder die echten Streamzeiten noch die korrekte Darstellung des Gegners.

| ID | Versuch | Ergebnis im Spiel |
|---|---|---|
| RS01 | Kamerarand bei 99 und 160 cm wechseln | Eine Bindung, konstante HP, keine neue Belohnung |
| RS02 | Entfernung während der Ladeanfrage über 170 cm | Verspätete Antwort erzeugt keinen aktiven Gegner |
| RS03 | Alte Szene schnell entladen und wieder laden | Nur die aktuelle Bindung darf Gameplay auslösen |
| RS04 | Verletzten Gegner verlassen und erneut betreten | Alte Rest-HP und neue vollständige Warnung |
| RS05 | Besiegten Gegner auf dem Rückweg passieren | Bis zum neuen Versuch keine Wiederbelebung |
| RS06 | Checkpoint-Retry mit ausstehendem Treffer | Frischer Standardgegner, alter Treffer verworfen |
| RS07 | Spieler auf verspätet geladenem Anker | Kein unmittelbarer Kontaktschaden |
| RS08 | Actor-Recycling nach Kartenwechsel | Keine alten Slots, Markierungen oder doppelten Delegates |
