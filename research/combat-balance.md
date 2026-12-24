# Combat Balance Lab – eigenständige Action-Plattformer

**Status:** Synthese aus Classic 1–11, Genre-Vergleich und Entwicklererfahrung, ergänzt um eigene hypothetische Modelle. Keine nachgemessenen Originalwerte. Grundlagen: D01, D05, D09, D18, D26; Regeln C01–C08, DD01–DD20 und SP05–SP18. Der eigene Boss ist ein Test gelernter Fähigkeiten, kein HP-Schwamm. Stout (D26) schlägt vor, zuerst Fähigkeiten, dann Herausforderungen, zuletzt die thematische Form zu bestimmen. Das ist eine Heuristik, kein vorgeschriebener Ablauf für jeden Boss.

## 1. Vom Gegner zum Raum und zurück
Entwerfe Gegner zuerst als räumliches Verb und nicht als kosmetischen Archetyp: Druck aus der Ferne, Annäherung, Wege einschränken, Positionswechsel provozieren, kontrollierbare Erholung. Ein Rolle-zu-Raum-Entwurf enthält:
- Positionsband und Sichtbereich beim Eintritt; Signalbeginn, Projektilentstehung und tatsächliches Trefferfenster (Millisekunden getrennt).
- Zielressource: Raum, Zeit, Aufmerksamkeit, Gesundheit, Munition; pro Einführung nur eine neue Regel.
- Eine sichere Grundantwort ohne Zusatzwaffe und mindestens eine alternative, schnellere oder ressourcenschonendere Antwort.
- Aktionsbudget pro Gruppe, nicht pro Gegner: Wenn unabhängige Angriffe denselben Ausweg schließen, muss der Scheduler sperren, warten oder ein anderes Muster wählen.
- Metriken: erster Schaden nach Eintritt, vermeidbare Treffer, benötigte Positionswechsel, Schuss-/Trefferquote, Zeit unter Druck, Gesundheit nach Begegnung, Abbruch/Reload.

Baue zuerst isolierte Begegnung, dann Kombination mit bekanntem Gelände und zuletzt Variation. Bei False Positives: Kollisionsansicht, Eventzeit und Sichtbarkeit zusammen auswerten. Kein Boost der Gegner-HP als Ausgleich für ausbleibende Gefahr.

## 2. Boss als lesbarer Zeitvertrag
Designkarte pro Boss: eigenes Thema; Hauptfähigkeit der Stage; kontrollierte Arena; Grundantwort; alternative Spezialwaffe; erwartete Distanz; sichere Zielzonen; Angriffsgruppen; HP- und Phasenverteilung; Tod/Reward; Wiederanlauf. Planung eines Angriffs:
- Phase: Ready → Telegraph → Active → Recover, plus echter Interrupt-/Death-Pfad. Keine wiederholten Events nach Zustandswechsel; AttackId/RunEpoch prüfen.
- Telegraph muss vor der ersten Gefahr aus dem schlechtesten erlaubten Startzustand ausreichend Zeit zur Antwort lassen. Nicht nur Animation, auch sichtbare Boden-/Richtungsinformation. Die sichere Zone bleibt bis zur angekündigten Auflösung gültig.
- Reaktion + Weg zur Sicherheit + Unsicherheitspuffer muss in den verfügbaren Vorwarnzeitraum passen. Wenn Startposition unrealistisch, zuerst Gameplay-Messungen der tatsächlichen Startverteilung erheben. Keine einzelne vermeintlich universelle Reaktionszeit für alle Menschen.
- Counter-Fenster als tatsächliche Schadensannahme, nicht nur Animation. Distanz, Bewegung, Eingabepuffer, Waffenwindup und Projektilflug abziehen.
- Escalation kombiniert bereits verständliche Regeln: z.B. kürzerer Erholungsweg ODER neue Kombination; nicht gleichzeitig unklare Signale, kürzere Vorwarnzeit, mehr Schaden und verdeckte Hitbox.
- Phasenwechsel darf Spielerprojektil, Tod, Arena-Tor oder Save nicht in einen widersprüchlichen Zustand bringen. Schwellenüberschreitung mit großem Schaden genau einmal verarbeiten. Keine HP-Wiederherstellung durch unnötigen Phasenwechsel.
- Bossabschluss: genau eine Belohnung, Zugang freigeben, weiterführende UI erreichbar, keine nachträglichen Treffer im gleichen Lauf. Nicht automatisch aus Checkpoint neu belohnen.

## 3. Analytisches Gegenmodell statt willkürlicher HP
Zeitfenster in ganzzahligen ms für reproduzierbare Rechnungen. Für eine statische Zielentfernung d (cm) und konstante Projektilgeschwindigkeit v (cm/s) ist die konservativ gerundete Flugzeit ceil(1000*d/v). Modell: Schuss kann erst bei Öffnung beginnen, trifft **vor** Schließung; Vorbereitungszeit a umfasst angenommene Eingabe/Positionierung sowie Waffenwindup. Für Fenster W, Gesamtverzögerung L=a+flight und Schussintervall I>0:
- Trefferobergrenze n = max(0, 1 + floor((W-1-L)/I)); projizierter Schaden n × Schaden pro Treffer.
- Für jede Phase p: Fenster-Cycles = ceil(HP_p / (n_p × Schaden)), wenn n_p > 0. Zeitspanne als Zyklen × deklarierte Zyklusdauer, nicht tatsächliche Kampfdauer.
- Das Modell vereinfacht: keine Bewegung nach Schuss, Schüsse starten nicht vor Öffnung, kein kritischer Treffer, kein Miss, keine weitere Invulnerability, keine Überrestdamage zwischen Phasen. Reale Messwerte können besser oder schlechter sein; es ist **keine garantierte DPS, kein Erreichbarkeitsbeweis und keine Zielspielzeit**.
- Separat deklarieren: perfekte Modellantwort, erster Playtest, stabiler Testspieler, Controller vs Tastatur, Assistenzprofil. Median und Streuung nachweisen; bei kleinen Stichproben Einzelwerte nennen. Keine Bot-Zeiten als menschliche Balance melden.

## 4. Waffenmatrix: Vorteil ist nicht gleich mehr Schaden
Grundwaffe unendlich nutzbar und ohne Zwangsressource. Jede Zusatzwaffe besitzt eine abgrenzbare Rolle: Reichweite/Fläche, Risiko, Zeitfenster, Ressourcen, Raumveränderung, Rückstoß/Unterbrechung. Nicht alle Effekte in eine Zahl verschmelzen. Beispiel für eine eigene Rollenmatrix (synthetische, ordinale Entwurfsbewertungen 0–3, keine Messwerte):

| Waffe | Ferne | Nahbereich | Gruppe | Schutzfenster | Energie | Nachteil |
|---|---:|---:|---:|---:|---|---|
| Grundimpuls | 2 | 2 | 1 | 2 | unbegrenzt | keine ausgeprägte Nische |
| Streufächer | 1 | 3 | 3 | 1 | endlich | kurze Reichweite |
| Ankerpuls | 3 | 1 | 0 | 3 | endlich | lange Vorbereitung |

Vergleiche bei jedem Loadout Schaden je Fenster, Zeit bis Wirkung, Energie je Wirkung sowie Risiken in derselben Situation. Eine durchgängig mindestens so gute Zusatzwaffe mit strikt besserer Rolle ist ein **Review-Alarm**, kein mathematischer Beweis der Dominanz: Kosten/Bedienung/Risiko können den Vorteil begrenzen. Keine Tauschkosten, die jede Verwendung unattraktiv machen. Energieknappheit darf eine optionale Effizienzroute begrenzen, aber keinen normalen Boss blockieren. Teste leere/volle Munition, letzte Einheit, negative oder doppelte Verbrauchsevents, Umschalten, Tode direkt vor/nach Belohnung, Sieg mit Grundwaffe.

## 5. Difficulty und Belohnungsökonomie
Spielerschwierigkeit mindestens getrennt auswerten nach Reaktionszeit, Präzision, Multitasking, Erholungsdistanz, Strafhöhe und Wiederholungsstrecke. Assistenz darf diese Achsen gezielt und erklärbar verändern, statt bloß HP zu skalieren. Standard bleibt faires Timing. Optionale Einstellmöglichkeiten: längere Signale, geringere Schadensstrafe, Input neu belegen, Toggle/Hold für Lademechanik, Screen-Shake/Flash reduzieren. Kein zwingender Wettbewerbsvorteil aus höherer Bildrate. 
Belohnungen sind neue Handlungsoptionen. Signalisiere, wo eine Fähigkeit sinnvoll sein könnte, ohne unverzichtbare Reihenfolge. Prüfe jede freigegebene Stageauswahl und Rematch mit leerer Spezialenergie. Kein infinites farmbares Reward-Event. Bosswaffe in Folgeraum sicher erproben lassen, aber keinen Lernzwang in tödlicher Kombination.

## 6. Messblatt pro Boss / Build
Speichere Commit, Engine, StageId, BossId, Phase-/Attack-/WeaponId, Setup, Seed/Variante, Framerateprofil, Inputgerät, Assistenz, Startressourcen. Erfasse Zeit von Sichtsignal bis Gefahr, Zeit von Eingabe bis erster Bewegung, tatsächliche Treffer während Recover, Schaden pro Phase, Phasezeit, fehlgeschlagene Versuche und Reload-Zeit. Separiere Ursachen: Signal nicht gesehen, Regel falsch verstanden, Ausführung verfehlt, technischer Fehler, unbekannt. Samples nicht wegfiltern, nur Kriterien offenlegen. Variiere jeweils **einen** primären Regler; A/B identisch sonst. 
Eine Stufe künstlich nach unten zu skalieren, nur weil der Agent nicht spielen kann, ist kein Erfolg. Wenn keine interaktive Probe: Status MODEL_ONLY; wenn Engine-Automation, ENGINE_TESTED (nur genannte IDs); wenn Mensch gespielt, PLAYTESTED mit Evidenz; keine darüber hinausgehende Aussage.
