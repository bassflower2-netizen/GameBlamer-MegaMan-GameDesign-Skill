# Kampagne, Missionswahl, Bossbelohnung und robuste Save-Recovery
Eigenständige Kampagnenarchitektur, keine Originalkarte, Bossreihenfolge oder Spielinhalte. Offene Missionswahl ist ein übertragbares abstraktes Prinzip. Erst G3/G5 mit einer Stage und einem Boss; Ausbau auf acht eigene Bosse nach G6. P39 (SaveGame), P57 (Gameplay Framework), P66 (Asset Management), P104 (Subsystems) und P105 (Project Settings) sind technische Grundlagen.

## 1. Zuständigkeiten und Grenzen
| Schicht | Daten | Lebenszeit |
|---|---|---|
| Catalog / Primary Data Asset | stabile StageID, Map-Asset-Referenz, Requirements, optionale RewardID, BossID, Startprofil, UI-Texte | unveränderlich pro Build |
| Profile State / GameInstanceSubsystem oder vorhandene Instanz | bestätigte ClearIDs, daraus Unlocks, Generation, aktives ProfileID und Schreiboperation | über World-Travel hinweg |
| Stage Director | aktueller RunAttempt, Checkpoint-ID, Arena, einmaliger Sieg-Event | aktuelle Welt bzw. Versuch |
| Player / Waffe | Health, Energie, Zustände, aktuelle Auswahl nur aus bestätigten Unlocks | Versuch |
| UI / Confirmation | lesbare View von Gates/Besitz/Save-Status, Auswahlabsicht | Menü, keine eigene Wahrheit |

P104: Subsystems sind verwaltete Lebenszeitobjekte; in einem bestehenden kleinen Projekt genügt auch eine bereits autoritative GameInstance-Komponente. P66/P105: Softrefs können beim Cook fehlen, falls Regeln nicht stimmen. Eine ID ist keine Asset-Ladegarantie. Paket-Test für **jede** freigegebene Map und ihren Boss/Reward. Keine Raw Actor Pointer aus alter World in persistenten Daten.

### ID-Vertrag
Stabile symbolische IDs unabhängig von Array-Reihenfolge, Displayname, Lokalisierung, Kartenname oder Boss-Actor. Reorder darf kein Save ändern. Neue Definitionen niemals still alte IDs wiederverwenden. Erweiterung mit expliziter Catalog-Version / Migrationsmapping; unbekannte alte IDs nicht löschen. Neue IDs erzeugen, wenn semantisch andere Inhalte. Pro bestehender Stage vor Patch klären, wie alte Clears zur neuen Struktur passen. Index als UI-Anzeige, nicht Save-Schlüssel. Map- und Asset-Validierung im Editor plus Cook.

## 2. Kampagnenvertrag und Modell
Beispiel für das eigene Spiel: acht normale Hauptmissionen in offener Auswahl, optionaler Nebenpfad, eigenständige finale Mission/Story-Auflösung. Kein originaler Spielgraph übernommen. Projekt kann bewusst weniger oder anders wählen. Für die erste Slice nur eine Hauptmission plus klare Rückkehr; keine leeren Menükacheln als "fertige Stages" markieren.
- Jede notwendige Aufgabe mit Grundfähigkeiten erfüllbar, unabhängig von Besitz anderer optionaler Belohnungen. Neue Waffe schafft Vorteil, kein unerwartetes Progressions-Gate. Optionale Stage nicht Voraussetzung für reguläres Finale.
- Missionen haben explizite Voraussetzungen, Boss- und klare Exit-Bedingung. Finalfreigabe aus bestätigten ClearIDs ableiten, kein gesondertes driftanfälliges Bool. Replay jederzeit nach Unlock, Rewards einmalig. Für andere Währungen und XP separate idempotente Ledger-IDs, hier nicht modelliert.
- Die Missionswahl zeigt Locked/Available/Clear; gesperrte Stage hat Grund (nicht zwingend Spoiler); Fokus beim Zurückkehren auf vorherige gültige Stage, keine unbedienbare Kachel.
- Ein Boss Clear entsteht nur bei tatsächlichem terminalen Sieg des aktiven RunAttempts mit gültiger Epoch. Death/Reset erzeugen neue Attempt-ID. Alte Timer, Treffer-, Animations- und Reward-Callbacks invalidieren. Gleichzeitiger Tod/Sieg hat **vorab dokumentierte, getestete Priorität**; nie zufälliger Tick-Reihenfolge überlassen. Replays erzeugen keinen Clear-Duplikat.
- Campaign-Modell berechnet abstrakte Erreichbarkeit auf monotoner Clear-Menge. Jeder Übergang = hinzugefügte ClearID einer legal verfügbaren Stage, Replay als Stutter. Keine Physik, kein Schaden, kein Ressourcenverbrauch, kein Route-Feedback. Deshalb zusätzlich scripts/check_progression.py mit realen Ressourcen-Graphen und Engine-Playtest für Stage-Abschluss.

scripts/check_campaign.py --campaign examples/neutral-campaign.json prüft die absichtlich neutrale 8+Bonus+Final-Deklaration (max 14 Stages in diesem endlichen Modell). Jede erforderliche Stage muss vor Final verfügbar/abschließbar sein; Optionals sperren Required nicht; alle deklarierten Stages erreichbar; jede erreichbare Clear-Menge hat einen Finalpfad. Die Fixture hat 386 mögliche Clear-Mengen und zwei Zielmengen; das sind keine 386 gespielten Stages. Ein größeres Projekt benötigt einen angepassten Graph-Checker, keine stillen Abkürzungen.

## 3. Transaktionsdesign: zwei gültige Generationen, eine Autorität
Epic P39 dokumentiert SaveGameToSlot/AsyncSaveGameToSlot und den bool-Callback. **Nicht** dokumentiert ist damit allein eine universelle atomare/Crash-sichere Transaktion. Das folgende A/B-Protokoll ist ein eigener Entwurf, der mit tatsächlichem IO und Failure Injection getestet werden muss.
1. Profile A/B sind getrennte Slots; je Save: Schema, CatalogID, ProfileID, Generation, stabile sortierte ClearIDs, optionale separate Versionen anderer Felder und Prüfdigest des genau serialisierten Payloads (kein Cheat-Schutz).
2. Nach Sieg wird ein unveränderlicher Kandidat vom letzten committed Snapshot erzeugt und der RunAttempt geschlossen. UI meldet "Speichere…" und bleibt in definiertem Commit-/Retry-Zustand. Kein Fortschrittsversprechen vor Erfolg. Replay ohne neue ClearID braucht keine neue persistente Belohnung.
3. **Nur ein aktiver Writer pro Profil**, unveränderlicher RequestSnapshot, Unique RequestID (zusätzlich Session-/Profile/Epoch). In inaktiven Slot schreiben, letzten gültigen nicht überschreiben. Nie zwei Async-Schreiboperationen ins selbe Ziel starten, selbst wenn UI die erste als Timeout behandelt. Timeout bedeutet unbekannter IO-Status, erst Abschluss, sichere Prüfung oder Recovery abwarten; keine überlappende Wiederholung und keine Slot-Reuse vor Abschluss.
4. Save-Erfolg durch validierten Readback ergänzen: richtige Generation, Profil, Catalog, Schema, Checksum/kanonische Daten und erwarteter Kandidat. Erst dann autoritativen In-Memory-Zustand und Reward-View freigeben. Gerät/Dateisystemverhalten kann zusätzliche Grenzen haben; echter Stromausfalltest nur in sicherer Testumgebung. Kein unkontrolliertes Beenden von Editor/System.
5. Fehler: vorherige gültige Generation halten, Kandidat nicht als committed anzeigen. Retry nur nach eindeutiger Auflösung des vorherigen IO; Status und Fehlermeldung. Bei Restart beide Slots prüfen, den jüngsten gültigen Snapshot wählen. Ein tatsächlich vollständig gespeicherter Kandidat kann nach Crash vor UI-Callback bereits gültig sein. Korrupter jüngster Slot → älterer intakter Slot mit ausdrücklichem Recovery-Hinweis. Kein gültiger Slot → nicht automatisch überschreiben/Neustart; explizite neue Spielwahl oder Recovery.
6. Gültig checksummtes zukünftiges Schema oder fremdes Profil/Catalog, widersprüchliche gleiche Generationen oder unerklärliche Rückschritte → **blockieren, bewahren, Migration/Recovery anbieten**, nicht alten Stand laden und neueres Format vernichten. Bei neuer Catalog-Version nur getestete Transformation aus bekannter Vorgängerversion, mit unverändertem Backup.
7. Settings, Accessibility, Input-Remaps, Metaprogression und laufender Checkpoint können andere Lebenszeiten haben. Initiale Slice speichert nur bestätigte Stage-Clears. In-Mission-Resume optional, kein ungeprüftes Speichern transienter Actor Pointer. Checkpoint ist Versuchszustand, nicht zwangsläufig persistentes Save. Nicht jedes Health-Update als großes Save auf GameThread.

### Modellgrenzen
Der Checker implementiert eine reine In-Memory-Referenz; kein tatsächlicher File-/UE-Slotzugriff, kein IO-Lock, keine Abbruchgarantie, kein Betriebssystem-Sync, keine sichere Verschlüsselung, kein Schutz gegen absichtliche Manipulation. Die Modell-RequestIDs gelten in einem Prozess; UE-Implementierung muss auch Session/Profile-Wechsel und echte Delta-Operationen absichern. Bei inkonsistentem Readback ggf. Recovery aus beiden realen Slots; erfolgreiche Wiederherstellung nicht aus dem Modell ableiten. Kein automatischer Zugriff auf existierende Nutzersaves.

## 4. Umsetzungsschritte
- CampaignCatalog (Data Asset), ProfileSave (USaveGame), CampaignService (eine Autorität), StageDirector (Welt) und StageSelectView (Presentation) zunächst gegen Projektklassen abgleichen. Wenn bestehende Klassen diese Rollen erfüllen, erweitern und testen statt zweite Architektur bauen.
- CampaignService stellt AvailableStages, UnlockedWeapons, TryStart, CommitVictory, RetrySave und bestätigte View-Events bereit (Namen illustrativ). CommitVictory nur über StageDirector-/AttemptToken, kein Widget-Button zur Belohnung. Save-Daten nicht per Tick erzeugen.
- Ladeziel zuerst validieren, dann genau eine Übergangsphase (Loading), Input- und Angriffsepochen invalidieren, in Zielwelt spawn/setup prüfen, erst danach Eingabe freigeben. Wenn Asset-/Travel-Fehler, stabile Rückkehr zur vorherigen Menüansicht, keine Reward-Duplikation. World/Map-Lifecycle nach Engine-Vertrag testen.
- Abgespielte Save-Slots ausschließlich QA-Präfix mit eindeutigem Test-ProfileID; keine produktiven Spielstände löschen. Migrations-/Crash-Fixtures lokal anlegen, keine realen persönlichen Dateien in Repo.

| ID | Echte Projektabnahme (nicht vom Python-Modell ausgeführt) |
|---|---|
| CP01 | Neues Profil, jeder veröffentlichte Startpfad mit Grundwaffe; keine Auswahl nur als Platzhalter |
| CP02 | Boss-Sieg → tatsächliche Slotbestätigung → Menü → Reward auswählbar und HUD korrekt |
| CP03 | Replay und duplizierter Sieg-Callback, gleichzeitiger Tod/Sieg sowie alter Callback nach Attempt-Reset |
| CP04 | Lade-/Travel-Fehler mit weiterhin bedienbarer Menüansicht und erneuter Auswahl |
| CP05 | Profilwechsel, Save-Operation noch aktiv, zeitversetzte/duplizierte Callbacks, kein falsches Profil |
| CP06 | Failure Injection: write failed, readback mismatch, Retry nach Abschluss, kein Reward vor bestätigtem Save |
| CP07 | App-Neustart nach geschriebenem Kandidat vor UI-Callback; jüngste gültige Generation |
| CP08 | Korrupter jüngster Slot / beide defekt, eindeutig kommunizierte Recovery ohne stillen Datenverlust |
| CP09 | Bekannte Schema-/Catalog-Migration, unbekanntes zukünftiges Format, fremdes Profil bewahren |
| CP10 | Alle erforderlichen Stages / Finale mit leerer optionaler Ressource; optionale Aufgaben sperren nicht |
| CP11 | Controller-/Keyboard-Navigation, Fokus Rückkehr, Pause/Clear/Loading blockiert unerwünschte Eingaben |
| CP12 | Frisches packaged Build-Verzeichnis: alle freigegebenen Soft-Maps tatsächlich laden, Save nach Neustart lesen |

    python scripts/check_campaign.py --self-test
    python scripts/check_campaign.py --campaign examples/neutral-campaign.json

Ein PASS bestätigt Modellparameter und Testfälle. Echte Tests laufen im UE-Projekt, mit Report, Build-ID, tatsächlichem Slot, IO-Fehlerursprung und dokumentiertem Spielergebnis.
