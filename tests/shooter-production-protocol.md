# 24 UE5.9-Abnahmefälle für den Side-Shooter (SH01–SH24)
Zusätzlich SC01–SC16 und bestehende Akzeptanzregeln. In dieser Wissensbasis sind nur synthetische Python-Modelle ausgeführt. Vor Engine-Tests definieren: Commit, Build, Testmap, Device, Preset, Framebudget, Toleranzen, erwartete Test-IDs und Artefaktpfade. Keine behaupteten Messwerte; fehlende Funktion als nicht anwendbar (mit Begründung) kennzeichnen, nicht bestanden. SH23/24 sind tatsächliche Build-/Playtest-Gates.

| Fall | Reproduzierbare Aktion | Erwartete Auswertung |
|---|---|---|
| SH01 | Charakter auf Stand- und Laufstart setzen; kurz/lang Jump, Wechsel, gleiche/erhöhte/tiefere Landung | gemessene, konservative Sprunghülle; Pflichtabstände inkl. Marge; keine Abschneidung durch Kamera |
| SH02 | Coyote/Buffer an Grenzzeit, Loslassen, Landung und erneuter Sprung | genau ein gültiger Sprung; keine Doppelverwendung dieser Fenster; Komfort aus/an separat |
| SH03 | One-way von unten/oben, Drop-through, angrenzende bewegte Plattform, Rückstoß | nur gewünschte Richtung, Wiederaktivierung lokal, kein Feststecken; falls Feature vorgesehen |
| SH04 | Tastatur/Controller: Fire halten, tippen, loslassen, gleichzeitig laufen/springen; Wechsel des Mapping Contexts | exakt definierter Attack State, kein Fire aus UI, kein klemmen |
| SH05 | identische zeitbasierte Fire-Folge bei 30/60/120 FPS, Hitch, Pause, Limit | Rate/Toleranz vorab, kein Burst-Nachholen ohne Vertrag; Limit respektiert |
| SH06 | schnelles Projektil gegen schmale Welt-/Zielhülle, Schuss am Rand/in Wand, rechter/linker Facing | Treffer per Sweep/Trace, korrekter Ursprung, kein Tunneling im geprüften Bereich |
| SH07 | teste jede Profilpaarung, Owner/Team, mehrere Collider eines Ziels, Kontakt + Projektil im selben Zeitraum | eindeutiges Block/Overlap/Ignore und beabsichtigte getrennte Events; keine Doppel-ID |
| SH08 | Damage mehrfach einliefern, i-frame, Null-/Negativwerte, Pierce und HP nahe Null | identische ID max. einmal, i-frame gemäß Policy, HP begrenzt, genau ein Tod |
| SH09 | TTL/Range erreichen, Projektil offscreen, Kamera wenden, optional Pool Checkout nach Treffer | konsistente Lebensdauer; keine alten Owner/HitSets/Timer; kein Blindtreffer |
| SH10 | einzelner Gegner: Windup, Active, Recovery, Unterbrechung/Tod | ausreichend sichtbarer Warnzeitraum, legale Überleitung, kein verspäteter Angriff |
| SH11 | zwei Rollen: Warn-/Aktivintervalle überlagern und variieren; freie Route beobachten | max. reservierte Bedrohungen, mindestens eine real erreichbare sichere Reaktion, nicht bloß numerischer Slotcount |
| SH12 | Encounter hin/rück passieren, Spawnbereich verlassen, erneut betreten, Streamingfalls vorgesehen | eine Initialisierung je Attempt/ID, festgelegte Aktivierung und Persistenz |
| SH13 | einmal normale Stage, optionale Abzweigung und Zurück; Basisfähigkeiten/leere Spezialenergie | kein Softlock, Lernfolge, Pflichtfortschritt und Exit; keine Originallevel |
| SH14 | Boss beginnt, Niederlage, Respawn, Alter Timer/Callback, neuer Sieg | Epoch invalidiert; Arena einmalig öffnet; kein Damage vor Reset-Ende |
| SH15 | Reward mehrfach triggern, speichern/laden, Shader/Assetload unterbrechen, erneut starten | RewardLedger/Unlock genau einmal, definierte Save-Migration/Rückkehr, Fehlersignal |
| SH16 | zwei Presets, gleiche Tasten, unterschiedliche Fenster/Fehlertoleranz; leere Ressource | beide Pflichtfortschritte lösbar, Accessibility unabhängig, keine versteckten Pflichtupgrades |
| SH17 | 16:9/21:9/ggf. 4:3 mit Optik an/aus, Pixelraster und AA-Verfahren A/B | Vorwarnzeit und Landeflächen innerhalb Budget, HUD klar, keine Gameplayveränderung |
| SH18 | orthografisch vs fixe perspektivische Kamera in gleicher Szene, dekorativer Vorder-/Hintergrund | Sicht-/Ebenenvertrag erhalten, kein falscher Collider/dekoration verdeckt zwingenden Telegraph |
| SH19 | Flash, ScreenShake, Transparenz, Niagara-Scalability und reduzierte Effekte | Autorität/Schaden unverändert, Gefahren über mindestens zwei Kanäle erkennbar |
| SH20 | Maximal deklarierter Encounter plus Boss/VFX und 10 eigene Neustarts | Insights/stat-Profile, P95/P99, Max-Hitch, Memory/GPU/Actorcounts, keine wachsenden Altzustände |
| SH21 | fehlerhafte Data Asset ID, ungültige Phasen/TTL, fehlende Referenz und doppelte Reward-ID injizieren | tatsächliche registrierte UE-Validatoren melden je Fehler; Daten anschließend restaurieren |
| SH22 | erwartete Engine Test-IDs in Report abgleichen, bewusst fehlende Testmap simulieren | fehlender/abgebrochener/0-Test-Lauf ist Fehler, kein grünes Resultat aus nur Exit 0 |
| SH23 | vollständigen Win64 Development Build cook/stage/package; standalone laden und G1–G4-Smoke wiederholen | kein fehlendes Asset/Input, vollständiger Loop bis Belohnung, dokumentierte Engine-Version/Zielhardware |
| SH24 | freiwillige Erstspieler, eigener Parcours ohne Vorwissen, mindestens zwei klar getrennte Spielprofile | Verständlichkeit, Fehlerursache, Restart-Zeit, Reaktionszeit, Selbstbericht; Stichprobe und Streuung dokumentieren |

## Synthetische Vorprüfung
JSON-Deklaration: examples/neutral-shooter-stage.json. Zahlen sind erfundene Testwerte, keine aus Originalspielen oder UE5 gemessenen Maße. Testet nur Beziehungen zwischen deklarierten Werten: erreichbare Basisroute, Unterrichts-/Checkpoint-Abhängigkeit, konservative Sprunghülle, Sichtbudget, gleichzeitige Threat-Slots, Ressourcenfreiheit, eindeutige IDs. Skript testet zusätzlich Cooldown, Projektilsegment, Damage-Deduplikation, stale Epoch und Reward. Physische sichere Reaktion ist **nie** allein durch diese Berechnung bewiesen. Daten dürfen grundsätzlich erst nach realem Messen als Produktionswerte ausgewiesen werden.
