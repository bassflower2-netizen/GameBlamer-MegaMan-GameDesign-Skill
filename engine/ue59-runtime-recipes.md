# UE 5.9 Runtime-Rezepte: von der Regel zum belastbaren Code
Anwenden zusammen mit ue59-gameplay.md und ue59-production.md. P28–P39, P53–P68. **API-nahe Entwurfsskizzen, nicht kompiliert.** Vor Umsetzen lokale Header, Build.cs, EngineAssociation, Projektklassen und vorhandene Regeln lesen. Nie blind als Patch einfügen. X/Z als Spielebene, Y als Tiefe für Art; kein fremdes Spiel nachbauen. Begriffe, Klassen- und Feldnamen sind illustrative Vorschläge.

## A. Architektur und Migration – keine Totalneuschreibung
1. Bestehende Implementierung einer Single-Responsibility-Matrix zuordnen. Suche zuerst nach direktem SetActorLocation, Overlap/Hit doppelt, statischen Tabellenindizes, hardcodierten Actor-Namen, Start-/Respawn-Duplikaten, Tick- und Timer-Abhängigkeiten. Je Fund: beobachteter Code, vermutete Auswirkung, Gegenprobe/Test-ID, Patch. Ein beobachteter Codefehler ist nicht automatisch ein nachgewiesener Laufzeitfehler.
2. Kleine, kompatible Änderungen auf Arbeitsbranch. Versionsmarke, Build vor Änderung und nach Änderung, Tests mit einzelnem Startzustand. Projekt darf nicht gleichzeitig aus einer alten Kopie gebaut werden.
3. Behalte CMC solange es die gewünschten Zustände erfüllt. Mover (P56) ist experimentell und kann zusätzliche Migrations-/Testkosten verursachen; für Einzelspieler ist kein Rollback-Framework Voraussetzung.
4. Eine Autorität pro Regel. C++-Komponenten für testbare Policies; Data Assets für Tuning/Roster; Blueprint für Platzierung, Art, AnimGraph, UI. Funktionsnamen/Interfaces an ein bestehendes Projekt anpassen. Kein zweiter Damage-Resolver oder zweites Reward-Ledger im UI.

| Objekt-Lebenszeit | Welche Daten dort wohnen | Was nicht dort gespeichert wird |
|---|---|---|
| GameInstance/Subsystem (über Maps) | gewähltes Save-Profil, Unlock-Ledger, Einstellungen, Ladeoperationen | raw Actor-Pointer alter Welt |
| GameMode/StageDirector (Map/Attempt) | Sieg-/Reset-Orchestrierung, Spawn-/Reward-Policy, Regeln | als einzige dauerhaft gespeicherte Freischaltung |
| GameState oder vorhandene RunState-Komponente | beobachtbarer Run-/HUD-Status, Arena-Phase | Grafik als Autorität |
| PlayerController/LocalPlayer | aktive Input-Kontexte, UI-Fokus, Kamera-Auswahl | Gegner-HP oder dauerhafte Belohnungslogik |
| Character + Komponenten | Bewegung, Health/Attack, transienter Waffenzustand | Level-Layout und globale Save-Migration |
| Actor/Data Asset | Instance-Zustand / unveränderliche Definition | Data Asset als global veränderlicher HP-Speicher |

P57 beschreibt Lebensdauern. Für M1 reicht eine kleine, explizite RunState-Komponente. Keine verpflichtenden GameInstanceSubsystems, GAS, StateTree, World Partition oder komplexes Online-System. Bei mehr Rollen kann StateTree (P68) evaluiert werden, erst wenn der einfache FSM nachweisbar zu unübersichtlich wird.

## B. Eingaben: ein Ereignis genau einmal
**Aktionen:** Move (Axis1D), Jump (Bool), Fire (Bool), optionale Ability/Dash, WeaponNext/Prev/Toggle, Pause. UI: Navigate, Confirm, Back, Pause/Resume separat. Tasten zunächst klar dokumentieren, Rebinding später ohne Änderung des Zustandsautomaten.
- Controller-Stick analog, D-Pad in Menü; Keyboard-A/D und Pfeilalternativen. Negative/positive Achsenwerte auf Welt-X, keine Camera-Yaw-Projektion. Gleiche Aktion auf mehreren Tasten: definieren, ob Gegenrichtungen sich aufheben und ob eine losgelassene Fire-Taste andere weiterhin gehaltene aus Versehen beendet. Input Layer aggregiert Aktion, nicht jede physische Taste eigenständig.
- Plain Bool Action mit einem passenden Trigger: InputStarted setzt Wunsch, InputReleased bzw. Cancel löscht ihn; Continuous Move verarbeitet ActionValue. Für Enhanced Input genau dokumentieren, welche Trigger-Konfiguration Started/Triggered/Completed/Canceled erzeugt. Nicht mit Legacy Action-Mapping desselben Buttons kombinieren.
- Raten-/Cooldown-Entscheidung ausschließlich im WeaponState, nicht parallel in Triggered und Timer. Dash darf nicht pro Tick erneut auslösen, selbst wenn Taste gehalten bleibt.
- UI-Fokuswechsel: bereits gehaltene Aktionen explizit löschen, MovementInput verbrauchen, Fire/Charge/Buffer zurücksetzen; Gameplay erst nach Freigabe und eindeutiger neuer Eingabe. P61 dokumentiert einen älteren Kontext-Rebuild-Parameter; lokale 5.9-Signatur prüfen. Die Regel muss auch funktionieren, wenn ein Cancel-Callback beim Kontextwechsel ausbleibt.
- UMG einfaches Fokus- und Input-Mode-Management zunächst ausreichend. CommonUI (P63/P64) ist leistungsfähiger, aber 5.9-Routing-Neuerungen sind als Beta gekennzeichnet; Integrationsaufwand begründen. Das aktive Widget hat genau eine Confirm-Reaktion; eine A-Taste im Titel springt nie zugleich.

### Zustands- und Konsumvertrag (Pseudocode)
```
OnActionEdge(action, newValue, time):
    if !RunState.Accepts(action): clear gameplay wishes; return
    update current intent and one pending press (unique input sequence)
TickController:
    if state is Dead/Loading/Paused/Clear: clear combat/movement wishes; return
    dispatch one valid Jump or Ability edge
    update Move intention
    if Fire is pressed and firePolicy == hold: try_fire(now)
    if pending Fire edge and firePolicy == tap: try_fire(now); consume edge
OnLeaveGameplay:
    clear held inputs, release jump, discard buffered edges
    invalidate transient attack epoch if state transition requires reset
```
Abnahme: halten, loslassen, Fokusverlust (Alt-Tab), Pause, Save-Load, Controller unplug/replug, Mappingwechsel, Taste beim Titelübergang gehalten, beide Richtungen. Automatische Action-Injection prüft Engine-Action-Schicht, nicht physische Hardware-Mappings (P62).

## C. Bewegungsgefühl, Maßstab, Jump-Hülle
### Tuning zuerst messbar machen
Wähle eigene Ziele in cm/s und Sekunden, nicht in Frames oder Originalwerten. Analytischer Start bei konstanter Gravitation ohne Input-Hold/CMC-Sonderfälle: Höhe h = v_z²/(2g), Zeit bis Apex = v_z/g, Flugzeit auf gleichhoher Plattform = 2v_z/g, maximaler X-Weg bei voller konstanter Geschwindigkeit = v_x * Flugzeit. Rückwärts: v_z = sqrt(2gh) oder v_z = 2h/t_apex und g=2h/t_apex². Anlaufzeit bei konstanter Beschleunigung a ≈ v_x/a; Bremsweg bei konstanter Verzögerung ≈ v_x²/(2a). **Nur Startschätzung**; CMC, Bodenreibung, Luftkontrolle, Sprunghalt, Kollision, Perch, Moving Base und TimeStep beeinflussen den tatsächlichen Weg. Vektorrichtungen, Einheiten und Vorzeichen dokumentieren. Leiter-/One-way-Unterstützung nur bei echter Notwendigkeit.

Beispiel erfunden: gewünschte h=180 cm und Apex-Zeit=0,38 s; analytische Anfangsschätzung v_z≈947 cm/s, g≈2493 cm/s². Daraus kein finaler GravityScale ableitbar ohne gemessene WorldGravity und CMC-Hold-Policy. Teste statt sofort anzunehmen, ein 180-cm-Vorsprung sei erreichbar. Für Pflichtsprung konservativ unter der real gemessenen Hülle bleiben. Größere Lücken mit höherem Ziel verlangen gemeinsame Hülle (GAP/Rise), nicht separate Maxima addieren.

### Planarer Charakter
P53, P54/P55: übliche Setup-Elemente (C++-Skizze, lokal Namen prüfen):
```cpp
// im Character-Konstruktor; keine fertige Klasse
auto* M = GetCharacterMovement();
M->SetPlaneConstraintNormal(FVector(0, 1, 0));
M->SetPlaneConstraintOrigin(FVector(0, GameplayY, 0));
M->SetPlaneConstraintEnabled(true);
M->bSnapToPlaneAtStart = true;
M->bOrientRotationToMovement = false;
bUseControllerRotationYaw = false;
// JumpMaxHoldTime bewusst tunen. Jump() beim akzeptierten Press,
// StopJumping() beim Release, Cancel und Reset.
```
Kollisions-Capsule physisch auf Ebene, ArtRoot darf Y-Offset und Facing besitzen. Kamera gehört nicht an einen drehenden Mesh-Bone. Knockback auf Ebene projizieren; Teleport- und Spawnpositionen autoritativ planar. Debug-invariant max(abs(Y-GameplayY)) und Kamerayaw aufzeichnen. Physics-Actor darf nicht unkontrolliert Y-Bewegung auf Spieler übertragen.

### Komfort und Sonderbewegung
- Coyote: nur wenn letzte **echte** Bodenunterstützung kürzlich verloren ging und kein Sprung für diesen Bodenzyklus verbraucht wurde. Nicht nach ausgeführtem Sprung erneut erlauben. Buffer: neuer eindeutiger Press vor nächster gültiger Landung; definierte Lebensdauer, bei Verbrauch löschen. Zeitbasis GameTime. Deadline-Vergleiche an Grenzen und Pause testen. Frühes Release eines gebufferten Sprungs hat dokumentierte Policy (z.B. kurzer Sprung, nicht volles Halten).
- Dash: eigenes State/MovementMode oder kontrollierter Impuls. Eingang legal, Dauer, Geschwindigkeit, MaxTravel, Kante, Wand, Fall, Schaden, Pause, Ausstieg und Wiederaufladung. Kein Grounded-Tick, der während aktiver Dashstate bereits wieder freischaltet. Kein dauerhafter Godmode durch Invulnerability-Boolean: I-Frame-Gründe oder eigene Endzeiten getrennt verwalten. Dash-Ende darf Treffer-I-Frames nicht löschen.
- Run/Jump/Fire parallel, State-Priorität Death/Loading > Pause > HitStun (falls beschlossen) > Dash > normale Bewegungs-/Fire-Intention. Keine willkürliche Reihenfolge mehrerer Tick-Callbacks. Ein Movement-CustomMode erst bei Bedarf, kein Physics-SetActorLocation pro Frame für physikrelevante Strecke.

## D. Kamera getrennt steuern
Ziel aus post-movement Position, horizontaler Deadzone, stabilisierter Facing-Richtung, maximalem LookAhead, vertikalem Landefenster und Stage/Arena-Bounds berechnen. Nicht an jede kleine Sprungbewegung binden. Smoothing frame-rate-unabhängig, z.B. alpha=1-exp(-k*dt), danach Clamp an gültige Bounds; Smoothing niemals das Sichtbudget verletzen lassen. OrthoWidth oder FOV/Abstand gibt sichtbaren Weltumfang; bei Seitenverhältnisänderung Vorwarnwege neu prüfen. Für ein zu kleines Gebiet, das schmaler als Viewport ist, Bounding-Policy (zentrieren oder letterbox) ausdrücklich definieren, keine umgedrehte Clamp. Getrennte Kamera-Impulse nur kosmetisch und begrenzt. Teleport/Respawn setzt target/current und filter state in gleichem Übergang, kein Flug quer durch Level. A/B-Ortho und feste perspektivische Seitenansicht. Teste schnellste Ankunft, Richtungswechsel, hohe Plattform, Falle, freie Rückkehr und Boss-Lock.

## E. ProjectileMovement oder manueller Sweep – bewusst genau eine Strategie
P29/P30/P31/P58/P59. Grundproblem: Bewegung ohne Sweep kann dünne Kollisionen überspringen, Block-Setup plus ausschließlich Overlap-Handler kann Events verlieren. Ein animiertes Schussmodell ist kein Collider.

**Pfad A (empfohlen für normale Geschosse):**
1. CollisionRoot mit Sphere- oder geeigneter einfacher Form; Query-/Movement-Profil für World und Feind. Visual und Trail sind collision-frei. ProjectileMovement.UpdatedComponent auf CollisionRoot, nicht auf dekoratives Child; keine gleichzeitige Physiksimulation der Root für kinematischen Pfad.
2. Owner/Instigator, TeamId, AttemptEpoch und AttackId vor aktiver Kollision setzen, z.B. deferred spawn und Finalisierung. Spawnpoint auf legalen Muzzle transform projizieren. Muzzle-Sweep vom Körper zur Mündung: blockierte Wand verhindert Schuss oder definiert sofortigen Weltkontakt. Kein Schuss hinter der Wand erzeugen.
3. Set velocity, radius, TTL/Range, bSweepCollision und ggf. Substep/Iterationstuning gegen lokale 5.9-Header prüfen. Bei Kurve, Homing, Rückprall zusätzliche Genauigkeit testen. OnHit/OnStop/OnBounce bewusst auswählen. Alle drei niemals unabhängig Schaden anrechnen.
4. Single-hit: Root blockt World und autorisierten Feind, Owner ignoriert. Resolver entscheidet. Pierce braucht eine andere, ausdrücklich getestete Strategie (z.B. Pfad B); ein blockendes erstes Ziel verhindert dahinterliegende Treffer.
5. Lifetime/Distanz/Reset verwerfen. Ein offscreen Projektil darf keine unvorhersehbare Gefahr sein; Despawn durch klare Regel, nicht Renderflag.

**Pfad B (expliziter Trace für Pierce, Spezial, kontrollierte Ballistik):**
- Bestimme pro Schritt start/end, Shape, Trace-Kanal, Team-/Owner-Filter. Sortiere/wähle Treffer entlang Segment, nur bis zum nächsten World-Block. Dedupliziere pro Ziel/Attacke und verarbeite Treffer in stabiler Reihenfolge (Time/ID, World gewinnt bei Gleichstand nach expliziter Policy). Keine Durchdringung von WorldSolid. Initiale Überlappung eigener Quelle ignorieren, fremde Startüberlappung gemäß Spawnregel. Art positionieren nach autoritativem Ergebnis.
- P60 beschreibt bei UE 5.5 SweepMultiByChannel bis erstem Block; Rückgabebool bezieht sich auf Block und kann trotz Overlap-Hits false sein. 5.9 lokal bestätigen. Für Pierce die World blockend, Hurtboxes überlappend abfragen, Array prüfen unabhängig vom Bool. Falls Signatur/Policy anders, dokumentieren und testen. Kein mehrfacher Sweep mit unterschiedlicher Ergebnisautorität.
- Bei Bounce Restzeit/Restweg und Normalen behandeln, Rückpralllimit und epsilon gegen Wiederkontakt am selben Ort. Bei Frame-Hitch definierte Schrittgröße und Iterationslimit; bei Überschreiten Restweg begrenzen oder sicher stoppen, niemals unswept teleportieren. Gegentest bewegliches Ziel und dünne Wand bei 30/60/120 FPS/Hitch.
- Bei instant Beam/Area nur Query-Ergebnis autoritativ; klare Def-Dauer, Range, Line-of-Sight, Hold/Release, HitSet. Treffer-Feedback unterscheidet blockiert, immun, gültig.

### Damage-Resolver
Eigene Datenstruktur: AttackId (unique je Auslösung), HitId (AttackId + Ziel-ID + legalem Pulsindex), SourceTeam, SourceActor weak, TargetId, Epoch, DamageAmount finite, HitKind, Direction. Eintrittsbedingungen:
- aktuelle RunState erlaubt Damage, Epoch stimmt, gültige Gegenseite, Ziel lebt, Damage > 0;
- gültige, bisher unverarbeitete HitId; auch Iframe-abgewiesene Events entsprechend Policy verbrauchen, damit ein alter Treffer später nicht nachträglich Schaden macht;
- Health clampen, Status/Knockback nur bei akzeptiertem Hit, Tod genau einmal auslösen;
- UI/FX publizieren Ergebnis, kein eigenständiges Health-Write oder Reward.
Test: simultane Kontakte, zwei Collider desselben Ziels, zwei getrennte Burst-Schüsse, nach Iframes erneuter legaler Angriff, 0/NaN/negativ, Death/Respawn, Pierce und Owner.

## F. Gegenstände, Bosszustand, Waffentabelle und Saves
- ID != Arrayindex. Stabile Namen/FName oder explizit validierte IDs und Maps statt numerischer Namenssuffixe als Index. Design-JSON/CSV importieren oder DataAsset als eine autoritative Quelle nutzen; duplizierte Tabellen nur Übergang mit statischer Invariante. Waffenwerte strikt endlich und positiv, Basis kostet null. Reward verweist auf registrierte Waffe. Alle freigeschalteten Waffen bleiben auswählbar. Kein Fallback falsche Waffe ohne Fehler.
- Enemy FSM Dormant → Ready → Telegraph → Active → Recover → Ready; Defeated/Reset unterbricht alles. Arena nutzt expliziten RunState, nicht globale Position in Title. Ein AttackRequest hat AttemptEpoch, Warnzeit, aktives Fenster, Recovery. AttackSlot schon bei Warnung reservieren, bei Abbruch freigeben. Bewegliche Attacke kollisionssweepen, visuelles Telegraph und tatsächliches Hitfenster vergleichen.
- Phase-Wechsel aufgrund HP: neue Phase nach expliziter Priorität und abgeschlossener/abgebrochener aktiver Attacke. Letzter Schlag kann Sieg während Phasewechsel auslösen; keine weitere Warnung. Schaden im Boss-Clear und Titel aus. BossClear öffnet Arena genau einmal und Award direkt oder garantiert sichere Abholung. Optionale Drop-Visuals sind kein einziger Nachweis für Unlock.
- Checkpoint-Trigger: X und Z beziehungsweise BoxOverlap mit Spielerfilter und sicherer Spawn-Capsule, nicht nur XY-Dist2D. Spawnpoint darf nicht innerhalb Collider, auf feindlicher Spawnzone oder gefährlicher dynamischer Geometrie liegen. Vor Wiederaufnahme safe floor prüfen; bei Fehler auf vorherigen sicheren Punkt zurück und Log.
- Reset-Orchestrierung: Phase Resetting, Epoch++ invalidiert Timer/Callbacks, Movement.StopMovementImmediately + StopJumping + input buffer, gravity/knockback/dash, unregister active hazards and projectiles, clear enemy reservations, restore encounter snapshot, respawn planar + safe, set camera cut, HUD exact health/energy, input re-arm. Death und StageTransition nutzen gleiche zentralisierte Funktion; kein bloßer Teleport.
- Save (P39/P57): versioned Snapshot mit IDs und Generation, Ledger als Set, daraus Unlocks berechnen oder Konsistenz prüfen. Eine autoritative Schreibwarteschlange; älterer Async-Callback kann neueres Save nicht überschreiben oder UI fälschlich freigeben. Bei Fehler Retry/Fehlerzustand und Backup; atomare Transaktion nicht allein durch SaveGameToSlot behaupten. Für lokale QA getrennte Slots/Tests (Testnamen prefix), niemals den realen Spielersave löschen. Laden kaputter/alter/unbekannter Version: kontrollierte Recovery, keine stillen Datenverluste, Migration nur bekannter Versionen.
- Assets (P65–P67): Game Default Map auf eigenes Spiellevel und Cook-Einschluss; Editor-Entry-Map ist kein fertiges Stage-Asset. Maps + referenzierte Assets, dynamische SoftPaths, notwendige DataAssets mit AssetManager-/Cook-Regel überprüfen. String LoadObject kann Editor-Erfolg und packaged Missing verursachen; auf Assets mit nachvollziehbarer Referenz umstellen. Keine reflexhafte Komplett-Cook-Option zur Verdeckung fehlender Referenzen.

## G. Fertig bedeutet reproduzierbar
Zu jeder Funktion eine Engine-Prüfung mit erwarteter Test-ID, korrekter Engine-Version, Commit, Eingabesequenz und Report. Siehe ue59-verification.md. Teste bestehendes Projekt zuerst; die Rezepte sind **nicht** als ungeprüft laufender UE-Code zu bezeichnen. Ersetze doppelte Logik schrittweise, Gelb wenn tatsächlicher Build/Playtest aussteht.
