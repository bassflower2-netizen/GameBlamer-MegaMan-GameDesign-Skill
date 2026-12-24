# Combat Runtime Lab – nachvollziehbarer Ablauf statt Boss-HP-Wert
Für CB01–CB12, SH-Fälle und Combat-Balance. Dies ist ein eigener, begrenzter Testvertrag für ein 2.5D-Action-Plattformspiel, kein konkret übernommenes Bossmuster. Keine fertigen UE-Klassen, keine Originalassets. Offizielle technische Bezüge P30 (Collision), P33 (Timer), P35/P106 (Animation Notifies), P68 (StateTree), P102/P103 (Trace), P107 (Random Streams).

## 1. Kampfautorität und Wahl der Gegnerlogik
Einfache FSM in einer überschaubaren Komponente, solange eine bedeutungsvolle Entscheidung pro Gegner genügt. Beispiel unabhängiger Zustände: Inaktiv / Bereit / Warnung / Aktiv / Erholung / Unterbrochen / Tot. Bei größerer Hierarchie StateTree erwägen (P68), wobei Eltern und Blatt gleichzeitig aktiv sein können: nicht mehrere Tasks unkoordiniert denselben Angriff auslösen lassen. Nicht allein für acht geplante Bosse jetzt ein umfangreiches Framework bauen. Animation, Collider, Audio/FX, Lebensanzeige und KI lesen dasselbe angekündigte Angriffsergebnis. Zeitbasierte Zustände durch dokumentierten GameTime-Clock steuern, nicht durch Framezähler.

| Daten | Verantwortlich | Fehler vermeiden |
|---|---|---|
| EnemyDefinition, AttackDefinition | unveränderte Data Asset/Struct | keine Shared HP oder Cooldown im Data Asset |
| Entity/Attempt/Epoch, AttackSerial | Ausführungsinstanz | stabile ID nicht allein aus Actor-Name oder Array-Index |
| Budgetplätze, ThreatSlots | EncounterDirector | Gegner reserviert nicht mehrfach durch Timer + Tick |
| Entscheidung und Zustandsübergang | EnemyController/FSM | Notify erzeugt nicht heimlich neues Angriffstoken |
| Treffer und HP | einziger DamageResolver | sowohl Hit als auch Overlap nicht separat abziehen |
| Sicht-/Tonwarnung | Presentation | Warnung folgt Entscheidung, nicht umgekehrt; stumme Warnung bleibt verständlich |
| Sieg / Reward | RunController/Campaign | generische EnemyDeath darf nicht global BossReward auslösen |

### Auswahlstrategie: einfache Regeln vor Zufall
- Kontext aus autoritativer Spieler- und Gegnerposition im X/Z-Raum, Distanzband, Reachability, Front-/Back- und Höhenband, tatsächlicher Sicht-/Freiraum, letzter eigener Angriff, aktiver ThreatSlot und aktuelle Phase.
- Kandidaten filtern: illegal, Cooldown, keine sichere Gegenantwort, nicht ausreichend sichtbares Ziel, nicht geladene Assets oder Budget belegt. Bei keinem Kandidaten warten, sichtbar repositionieren oder kündbaren Alternativangriff; nie als Fallback untelegraphierter Schaden.
- Unter legalen Kandidaten einfache Gewichtung oder Rotation. Begrenze Wiederholung identischer oder gleich ausweichbarer Folge, dokumentiere Regel. Eine optionale Seed-Quelle (P107) reproduziert Zufallszahlen; gleiche Seeds garantieren keine identische Gesamtphysik, wenn Call-Reihenfolge/Events variieren. Eigenen RNG für kosmetische Effekte, Gameplay-Seed und ausgewählte AttackIDs getrennt dokumentieren.
- Phasenschwellen beim tatsächlichen DamageResolver berechnen, nicht aus interpoliertem UI-Balken. Umgang mit großem Schaden über mehrere Schwellen definieren (priorisierte nächste Phase oder explizit übersprungene Phasen). Nicht unkontrolliert während eines aktiven Angriffs in zweite Phase starten. Tod beendet weitere Übergänge.
- Bossarenadesign: ein kontrollierter Lernraum, sichere Startposition, angekündigtes Gate, visuelle Grenzen, Rückkehr-/Abbruchweg. Boss-Moves in eigenen Räumen einzeln testen; erst dann Attack-Pairings und Schwellenlogik. Einen Boss mit zwei klar unterschiedlichen Antworten zuerst vollständig testen, nicht acht Bosse mit identischem Grundangriff und unterschiedlichen Farben.

## 2. Zeit, Kollision und Abbruch
- Reserviere ThreatSlot beim Begin, zeige Warnung, erfasse den beobachteten Warning-Event. Min. Vorwarnzeit läuft erst ab Warnungsbeginn, nicht ab unsichtbarem internen DecisionTick. Prüfe Sichtbarkeit durch echte Kamerafahrt, nicht durch die existence einer FX-Komponente.
- Active schaltet exakt die autorisierte Trefferquelle frei. Für das neutrale Lab ist die Obergrenze des aktiven Fensters exklusiv; bei exakt gleichem Zeitstempel entscheidet die erfasste Ereignisreihenfolge (Seq). Hit vor Active oder nach EndActive/Cancel wird abgewiesen. Deaktivierung gehört logisch vor Recycle. Delay, LOD oder Hitch dürfen nicht beliebig eine Warnung verkürzen.
- Recovery beginnt bei EndActive, Owner kann erst nach Recovery oder explizit definiertem Cancel-Fallback neuen Begin auslösen. ThreatSlot im Modell endet bei EndActive/Cancel, nicht erst nach Recovery. Wenn Projekt während Erholung neue Gefahren zulässt, separaten Slot buchen. 
- DamageResolver: OwnerID+AttackID+TargetID, AttemptEpoch und eindeutige Contact/Event-ID. Für ein einfaches Single-contact-Attack-Modell gilt: gültiger Kontakt verbraucht eine Ziel-ID auch bei aktiver Unverwundbarkeit. Bei Multi-Hit- oder Dauereffekten separate autorisierte Hit-Phasen und Mindestintervall (nicht Bestandteil dieses Checkers).
- Hit-/Overlap-/Trace-Kollision gemäß P30 explizit konfigurieren und mit dünnen Flächen, schneller Bewegung, Startpenetration, Capsule-/Hitboxgrößen und Teamfilter testen. Ein Event nur bei korrekt aktiviertem Actor und autorisierter Attack-ID. Treffererkennung und tatsächlicher sichtbarer Attackenraum unabhängig debuggen.
- Timer-Handles (P33) und Async-/Notify-Callbacks bei Cancel, Death, EndPlay, Reset und Pool-Release invalidieren. UE Montage Notifies können queued oder branching-point getickt werden (P106); keines ersetzt logische Epoch-Prüfung. Bei Animationsunterbrechung, Section-Sprung, PlayRate-/LOD-Wechsel Test. Ein schwach referenzierter Actor kann noch existieren, aber bereits einen neuen Pool-Durchlauf haben; Existenz allein ist kein Token.
- Death: HP clamp auf null, fortlaufende Angriffe grundsätzlich Cancel, ein Death-Event genau einmal. Das Lab erlaubt **keine** persistenten Projektile nach Owner-Tod; ein Projekt mit bewusst weiterfliegenden Projektilen benötigt explizit abweichenden Lebensdauervertrag und Tests, statt diese Regel still zu umgehen.
- Pause und Time Dilation gehören zur Clock-Policy. Gameplay-Trace in GameTime, UI separat. Reale Animations-/Kamera-Effektzeiten im Vergleich messen. Bei Hit-Stop keine Zeitbasis unbeabsichtigt wechseln.

## 3. Ereignis-Capture und numerische Prüfung
Neben statischem check_balance_contract.py und deklarativer Stage-Fixture einen geordneten Ledger aus echten Runtime-Transitionen und **allen** Resolver-Entscheidungen (einschließlich abgelehnter) ausgeben. Nicht handschriftlich erwartete Outcomes exportieren. Minimaler Envelope: schema=1, source=ue_capture/synthetic, engine_version, build_id, capture_id, clock=game_ms, events. Zeit ganzzahlig ms seit capture start, nicht bei Attempt zurücksetzen; ties über lückenlose seq ab 1 auflösen. Trace-Länge muss mindestens komplette Szenarien enthalten.

| kind | Felder zusätzlich zu seq,t,epoch,kind | Regel |
|---|---|---|
| start / reset / end | – | neuer Epoch nach reset oder Anfang; Reset/End erst nach Cancel/Close und Death-Protokoll |
| entity | id,team,hp,iframe_ms | initialer positiver Gesundheitswert, eindeutige Entity pro Epoch |
| begin | id,owner,attack | eigenes Token pro Epoch, attack verweist auf Policy-Definition |
| warning | id | aufgezeichnete Warnung, bei Gegnerangriff verpflichtend |
| active / end_active / recover / cancel | id | Fenster und Erholung anhand definierter Millisekunden |
| hit | id,target,event,outcome,hp_after | tatsächliche Resolver-Antwort und tatsächliche HP; altes Epoch wird abgewiesen |
| death | id | HP=0, laufende Owner-Attacken bereits geschlossen/cancelled |

Policy enthält ThreatLimit, AttackDefinitions (Team, telegraph_ms, active_min/max_ms, recovery_ms, damage), erwartete Outcomes für definierte Test-Szenarien, minimale Epoch-/Death-Coverage; vor Test versionieren.
Ergebnispriorität dieses begrenzten Labors: ungültiges altes Epoch → unbekanntes Ziel → nicht aktiver Angriff oder toter Owner → Friendly → totes Ziel → bereits gesehenes Event (gleiches Event darf nicht anderen gültigen Attack/Target identifizieren) → bereits verbrauchte Attack/Target-Kontakt-ID → IFrame → applied. Für jedes Ergebnis wird tatsächliche HP geprüft. Kontakt bei IFrame zählt als verbrauchte Ziel-ID, Treffer exakt ab iframe_until wieder erlaubt. Falls Projekt bewusst andere Priorität hat, Policy/Tools mit eigenen Fixtures dokumentiert ändern. Heal/Armor/Status/Spam-/Multihit/Dynamic Damage außerhalb dieses Modells; diese nicht als geprüfte Fälle ausgeben.
- Neutraler Test: python scripts/check_combat_trace.py --self-test
- Fixture: python scripts/check_combat_trace.py --trace examples/neutral-combat-trace.json --policy examples/neutral-combat-policy.json
- Echte kontrollierte Testcapture: gleiche Syntax mit realen Pfaden und --require-ue. Dieser Schalter prüft Labels, nicht Echtheit.
- Kein Capture-PASS bei leerer oder lückenhafter Sequenz, fehlender Outcome-Coverage oder offenem Angriff am Ende. Auch vollständiges Ledger beweist nicht, dass die sichtbare Telegraph-Geometrie korrekt war (FOV, Verdeckung, Animation, Sound-Off, Capture-Verlust); gegen tatsächliche Visual/Human/Physics-Tests halten. Unabhängige Build-/Run-ID, Trace-Speicherort, Test-ID, Settings und Datenherkunft sind erforderlich.

| ID | Echte Projektabnahme für Combat Runtime |
|---|---|
| RT01 | einzelner Gegner: sichere Startposition, echte sichtbare Warnung, aktive Zone, Erholung |
| RT02 | zweiter Gegner mit Budgetkonflikt, Warten und Freigabe |
| RT03 | Schuss / Overlap / Hit-Duplikat; identischer Token zieht nicht mehrfach ab |
| RT04 | Unverwundbarkeit: vor/auf/nach Deadline bei verschiedenen Framerates |
| RT05 | Reset/Death/Checkpoint, noch laufende Timer, Notify und verzögerter Projectile-Callback |
| RT06 | Warnung bei Hitch/Low-FPS/LOD, sichtbare Dauer und passende Collision |
| RT07 | Bossphasenschwelle, Überspringen mehrerer Schwellen, eindeutige Todespriorität |
| RT08 | Replay / Reward / Arena-Ausgang mit CampaignService; keine duplizierten Clears |
| RT09 | Projektil bei schneller Bewegung, dünner Blocker, Spawnüberlappung, Teamwechsel soweit erlaubt |
| RT10 | wiederholter Seed bei gleichen Inputs, dokumentierte Attack-Sequenz; kein deterministischer Gesamtspielbeweis |

Diese zehn Fälle sind Abnahmeaufgaben, hier nicht real ausgeführt. Eine synthetische Ledger-Fixture ist keine Engine-Messung, auch wenn sie alle Regeln erfüllt.
