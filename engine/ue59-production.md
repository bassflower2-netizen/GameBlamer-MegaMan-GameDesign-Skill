# UE 5.9 – Produktionsablauf, Pixel-Look, Profiling und echte Prüfungen

Gilt ergänzend zum Gameplay-Vertrag; Quellen P19/P20/P25, P36–P49. Projektentscheidung: modernes 2.5D-Rendering mit Pixeloptik statt originalgetreuer Serienassets, planare Welt- und physische Regeln, kontinuierliche Kamera. Alle FPS-/Speicherbudgets nach Zielhardware messen, nicht aus der GPU-Bezeichnung ableiten. Dennis verwendet lokal einen PC mit RTX 4090 und laut eigenem Hinweis UE unter H:\Epic Games\UE_5.9. Verfügbarkeit hier nicht nachgewiesen.

## 1. Lokaler Preflight (Windows, PowerShell)
Zuerst tatsächliche Projektwurzel und richtige .uproject auswählen. Kein automatisches Erstellen, Upgraden oder Überschreiben des bestehenden Projekts. Versionsprüfung des lokalen Editors, Build/Toolchain, freier Speicher, Git-Status, bestehende EngineAssociation. P47/P48 beschreiben offizielle Visual-Studio-/Windows-Anforderungen; benötigte Workloads/SDK-Versionen aus Engine/Doku und lokalem UBT-Output prüfen. Keine x86-Toolchain auf ARM-PC voraussetzen; lokaler RTX-4090-PC ist der erste Zielrechner. Kein Cloud-Agent kann H: allein durch einen Prompt erreichen.

Beispiel für einen sicheren, nur lesenden Preflight, nachdem der Agent den PC-Pfad wirklich über Shell erreicht; Platzhalter $Project durch ausgewählte vorhandene Datei ersetzen. Nicht blind kopieren, wenn anderer Pfad/Target gilt.

~~~powershell
$UE = 'H:\Epic Games\UE_5.9'
$Editor = Join-Path $UE 'Engine\Binaries\Win64\UnrealEditor.exe'
$EditorCmd = Join-Path $UE 'Engine\Binaries\Win64\UnrealEditor-Cmd.exe'
$Build = Join-Path $UE 'Engine\Build\BatchFiles\Build.bat'
$Version = Join-Path $UE 'Engine\Build\Build.version'
foreach ($p in @($Editor, $EditorCmd, $Build, $Version)) {
    if (-not (Test-Path -LiteralPath $p)) { throw "Fehlt: $p" }
}
Get-Content -LiteralPath $Version
# Danach $Project aus dem verifizierten Projektverzeichnis setzen.
# Test-Path -LiteralPath $Project; Get-Content -LiteralPath $Project
~~~

Bionic/Glimmer benötigt PC-Dateisystem-/Shellzugriff; lokale Installation des Modells und Skills allein reicht nicht. Bei fehlendem Zugriff Meldung: Pfad nicht zugänglich, Build nicht ausgeführt; nächster lokaler Befehl für Dennis. Keine installierten Komponenten automatisch entfernen oder Toolchains aktualisieren.

## 2. Projektorganisation und Reproduzierbarkeit
- Prüfe bestehende .uproject, Source-/Config-/Content-Struktur. Kleine C++-Core-Schicht (Input, Bewegung, Health, Angriff, Stage, Save); Blueprint-Kinder fürs Tuning, eigene Animation und Art. Blueprint-only möglich unter gleichen überprüfbaren Verträgen. Neue Klassen erhalten eigene Projektpräfixe; niemals eine vorhandene Engine-Template-Map oder Benutzerdateien überschreiben.
- Mögliche Struktur (keine erzwungene Migration): Source/Game/Player, Combat, Enemies, Stages, Tests; Content/Game/Characters, Weapons, Enemies, Stages, Data, UI, VFX; Content/Game/TestMaps. Trenne Graybox, Functional Tests und Produktionsmaps. Stable IDs nicht aus Actor Label, Ordnername oder Arrayposition generieren.
- Wichtige Git-Dateien: Source, Config, .uproject, eigene Content-Assets; Binärassets geeigneter Größe via bestehendem Git-LFS-Vertrag. Keine Secrets, DDC, Intermediate, Saved, Build-Caches oder ungeprüften massiven Exporte committen. Projektregeln vor Änderung lesen; .uasset nicht als Text bearbeiten oder mit erfundenem Binärformat bauen. Asset-Änderungen in Editor oder tatsächlich getesteter Editor-Automatisierung.
- Jede Datendefinition erhält eindeutige ID, SchemaVersion und Wertebereiche. Referenzvalidator (P46) prüft ungültige Distanzen/Timer/Schaden/TTL/Phasen, fehlende Klassen/Materialreferenzen, unerreichbare deklarierte Pflichtpfade und doppelte Reward/Checkpoint IDs. Im Commandlet laufen standardmäßig C++-Validierungen; Blueprint/Python-Regeln benötigen explizit eingerichtete und nachgewiesene Erweiterung. Meldung ohne ausgeführte Validatoren ist keine Abnahme.

## 3. Pixel-Look als Präsentationsschicht
Entscheidungsmatrix für geeignete visuelle Technik:

| Technik | Nutzen | Hauptrisiko / Prüfung |
|---|---|---|
| 3D Meshes/Skeletal Meshes, stilisierte Materialien, dezente pixelartige Textur | moderne Silhouetten und Animation, Tiefenstaffelung | zu kleine Details, flimmernde Kanten, unerwartete Tiefe/Schattierung |
| Screen-space-Pixelierung mittels PostProcess | Pixelraster unabhängig vom Modell | UV/Pipeline-Pass, TAA/TSR-Ghosting, wechselnde Pixelgröße, unlesbare UI |
| Rendering auf bewusst niedriger Zielauflösung mit scharfer Skalierung (falls implementiert) | konsistentes Raster | Format/letterbox, Widgetauflösung, Render-to-target-Kosten, Skalierung auf ungerade Pixelverhältnisse |
| Paper2D-Flipbooks oder Sprites als optionale Ebene (P40) | eigene 2D-Effekte/Props, klare Keyframes | Transluzenz-Sortierung, Maßstab, Animations- vs. Physikzeit |
| Keine Pixelierung (Debug/QA) | Vergleich von Kollision und Lesbarkeit | nicht endgültige Art Direction |

Für unsere 3D-Figuren ist Paper2D optional, nicht Voraussetzung. Erst Graybox ohne Effekt. Ein Originalmodell besitzt eigenständige Materialfarben und Formen; Hauptcharakter lila/pink, acht unterschiedliche eigene Boss-Silhouetten. Informationen nicht nur farblich: Form und Animation/Markierung für Gefahr, Treffer, Shield, Interaktion. Vordergrund dekorativ kann Einsatzräume verdecken; schalte ihn bei Verdeckungsproblemen aus oder nutze eine getestete Fade/Clipping-Lösung. Parallax visuell, niemals dieselbe Transformation wie Plattform-/Collision-Actors. UI/Schrift bei Gameplay-Pixelierung scharf halten und unabhängig von Spielauflösung skalieren.

### Kamera, Projection und Pixelraster
P20: orthografische Kamera ist möglich, einschl. Unterstützung mehrerer moderner Renderfeatures, doch die Dokumentation beweist nicht fehlerfreie Kombination in unserem Setup. P41/P42 nennen generelle Materialpass-/Temporal-Upscaling-Einschränkungen. Deshalb zwei A/B-Tests in identischer Szene: Orthographic CameraActor und feste perspektivische Seitenansicht (keine freie Kamerarotation). OrthoWidth in Welt-Einheiten, tatsächlicher Vertikalraum vom Seitenverhältnis. Für verschiedene Fensterformate entweder verbindliches Gameplay-View/letterbox oder dynamische Viewgrenzen mit neu nachgewiesener Vorschau. Kein automatischer Sichtbereichsvorteil bei einem Format, der die Spawn-/Reaction-Regeln unterläuft. P20 weist spezifisch auf fehlende orthografische Option bei Cinematic Cameras hin; gameplayseitig normale CameraComponent/Actor verwenden und lokal prüfen.

Pixelraster gröber/feiner per Vergleich bestimmen, nur Renderposition/Render-UV optional quantisieren. Physische Position, Sweeps, Trefferabstände, Camera Controller und Eingabe in kontinuierlichen Weltkoordinaten belassen. Keine quantisierte Kamera als alleinige Gameplay-Position. Wenn ein eigener PostProcess genutzt wird, Viewport- statt beliebige Texturgröße berücksichtigen, Pass vor/nach zeitlichem Upscaling bewusst wählen; nicht annehmen, alle SceneTexture-Lookups seien in jedem Pass gültig. Vergleich: temporale Verfahren (TSR/TAA, soweit im gewählten Renderer verfügbar), ggf. FXAA oder kein AA für bewusst harte Kante; bei Pixel-Look kein universelles Rezept. Bloom, Motion Blur, DOF, Camera Shake und intensive Transluzenz kontrolliert an/aus. Feste Kameraorientierung und Depth Layer, keine riesigen beweglichen Schatten als falsche Attacken.

## 4. Performance und Lebenszyklen
P44: Unreal Insights und Stat-Ausgaben; P43: Niagara Pooling und Skalierbarkeit, Priming kann bei ungeplant dynamischem Laden selbst Hitches erzeugen. Ziel erst definieren, z. B. 60 FPS als anfängliches Playtestziel (16,67 ms pro Frame), nicht als garantierte Leistung. Erhebung bei 30/60/120 FPS für Gameplay-Regression, sowie uncapped packaged Development build auf gewünschter Zielhardware fürs Profiling. 120 FPS entsprechen 8,33 ms, 30 FPS 33,33 ms. Durchschnitt alleine reicht nicht: aufgezeichnete 95./99. Perzentil der Framezeit, maximaler Hitch, CPU Game/Render/GPU, Speicher und aktive Enemies/Projectiles/Effects protokollieren. 60-FPS-Budget ist keine mathematische Summe aller parallelen Threads; identifiziere Engpass per Trace.

| Möglicher Engpass | Gegenprobe/Optimierungsreihenfolge |
|---|---|
| Viele Gegner-Ticks | inaktive Zustände nicht unnötig tickend, gezielte Intervalle für teure Entscheidungen; Physik noch korrekt |
| Projektil-/Effektsturm | aktives Limit und Lifetime, Profil von Spawn/Destroy/GC; zuerst begrenzen, Pool nur wenn messbar sinnvoll |
| Niagara-Asset erstmalig geladen | vorladen/primen im sicheren Bereich, Effect Types/Scalability; FX-LOD verändert kein Damage |
| Streaming/Sync Asset Loads | kleine Stage zuerst ohne Streaming; Insights auf Load-Hitch, Soft References + Warmup |
| Pixel/PostProcess/GPU | gleiche Szene mit/ohne Filter, AA-/Upscaling-Vergleich, ggf. einfachere Schatten/Beleuchtung |
| Chaos/Collision Query | benötigte einfache Kollisionshüllen, Profile, keine komplexe dekorative Kollision, Extremfall mit schnellen Geschossen |
| Shader-/Cook-/Start-Hitch | cooked Build prüfen, Warmup/erste Aktion getrennt vom stabilen Loop erfassen |

Keine pauschale Aktivierung von Lumen/Nanite, kein blindes Deaktivieren: Nutzen gegen Stil, GPU-Budget und tatsächliche Hardware prüfen. Auch High-End-PC kann unkontrollierte Actorzahlen, GameThread- oder Ladehitches haben. Im ersten Prototyp mit geringster benötigter Komplexität anfangen. Statische Szene, normale Stage, maximal deklarierter Encounter plus Boss/VFX und Wiederanläufe profilieren. Grafikeinstellung darf nur visuelle Qualität skalieren; gebundene Projektillimits oder Hitregeln dürfen nicht vom Grafikpreset variieren.

## 5. Produktionsmeilensteine

| Gate | Inhalt | Harte Voraussetzung für Weiterarbeit |
|---|---|---|
| G0 | Engine- und Projektzugriff, Quelle/Versions-/Git-Status | richtiger Pfad, Toolchain, kein Überschreiben |
| G1 | Charakter + Bewegung + Kamera + neutrale Kollisions-Testmap | Basisbewegung, Y-Ebene, Sprunghülle, Input, Rücklauf, SC01–SC04/SC09 |
| G2 | Basiswaffe + Ziel + Gegnerrollen + Treffer | Sweep/Trace, Rate, Team, Treffer-IDs, Warnung, Reset; SH01–SH10 passend |
| G3 | Original-Graybox + Checkpoint + Encounter + Boss + Belohnung | kompletter Loop, Basisfähigkeit genügt, Arena löst sich, Saves eindeutig |
| G4 | 2.5D-Visualpass + Pixel-Look + UI | Lesbarkeit und unveränderte Physik, Rendervergleich, SC12/SH17–SH19 |
| G5 | Packaged Development Build und Test auf Zielhardware | sämtliche anwendbaren SC/SH-Gates, echte Logs, erste Spielerfeedback-Runde |
| G6 | Ausbau auf acht originelle Bosskonzepte/Stages | G5 bestanden oder begründete dokumentierte Entscheidung; kein fehlerhafter Massenbau |

Jeder Gate-Block ist ein sinnvoller Meilenstein, kein automatisches Stoppen nach jeder kleinen Dateieditierung. Lokaler Agent kann innerhalb beauftragter Arbeitsschritte mehrere zusammenhängende Änderungen bis zum Gate implementieren, testen und protokollieren. Ein echter fehlender Engine-/Projektzugriff blockiert nur Build/Playtest, nicht dokumentierbare Entwurfsarbeit. Kein Erfolg erfinden.

## 6. Echte Tests in Windows UE 5.9 (erst wenn Testklassen existieren)
P25 Functional Tests für Levelintegration, P45 CLI-Ausführung, P46 Datenvalidierung, P49 Build/Cook/Stage/Package als getrennte Operationen. Die Beispiele setzen voraus, dass die richtigen Variablen aus G0 geprüft sind und das Projekt die entsprechenden Testklassen enthält. Kein Test- oder Targetname ist hier als existierend behauptet. Nicht automatisch Benutzerprojekt modifizieren.

~~~powershell
# Beispiel: Projekt-Editor-Target anhand vorhandener .Target.cs ermitteln.
# $Target = "<verifizierter EditorTargetName>"
# $Project = "<verifizierte absolute .uproject-Datei>"
& $Build $Target Win64 Development "-Project=$Project" -WaitMutex
if ($LASTEXITCODE -ne 0) { throw "Editor-Build failed: $LASTEXITCODE" }

# Data Validation: nur aussagekräftig, wenn eigene Validatoren registriert sind.
& $EditorCmd $Project '-run=DataValidation' '-unattended' '-log'
if ($LASTEXITCODE -ne 0) { throw "Data validation failed: $LASTEXITCODE" }

# Automation: Präfix muss tatsächlich im Projekt registrierte Tests auswählen.
# $TestGroup = "<verifiziertes Testpräfix>"
$Report = Join-Path (Split-Path -Parent $Project) 'Saved\AutomationReports\SideScroller'
& $EditorCmd $Project "-ExecCmds=Automation RunTest $TestGroup;Quit" "-ReportExportPath=$Report" '-unattended' '-log'
if ($LASTEXITCODE -ne 0) { throw "Automation process failed: $LASTEXITCODE" }
# Report auswerten: erwartete Test-IDs, tatsächliche Ausführungszahl,
# Failed/NotRun/Skipped, Timeouts und gegebenenfalls Logfehler kontrollieren.
~~~

Ein Exit-Code 0, eine leere Testliste oder „Editor startet“ belegen keine bestandene Suite. Testreport gegen erwartete Test-IDs validieren. Rendering-/Visualtests nicht mit NullRHI oder einem Modus ohne echte Bilder bewerten. Functional Test Actor in Testmap fixiert Inputfolge, Seed, Setup und Timeout. Beim Ende jeder Session Logs und Report ohne große Caches archivieren; Testresultat mit Commit/Build, FPS/Hardware/Settings und Testfall-ID. Danach bewusst Cook/Stage/Package (Editor Packaging oder lokaler, verifizierter UAT-Aufruf) für Win64 Development. Reale Standalone-/Packaged-Tests mappen zusätzliche Fehler, die PIE oder Editor-only Assets nicht entdecken. Keine EXE oder reale Engine-Prüfung in diesem Skill behauptet.

## 7. Minimaler Bericht für Glimmer
- Commit/Arbeitsstand, tatsächliche UE-Version und gewähltes Projekt.
- Welche Gate-Nr., Dateien/Assets und Regeln wurden geändert? Keine irrelevanten Massenänderungen.
- Welche Tests liefen, exaktes Ergebnis inkl. Anzahl, FPS/Build und offenen Grenzfällen?
- Welche Arbeit ist blockiert (kein Enginezugriff, kein Test registriert, Toolchainfehler, Cookfehler etc.)?
- Nächste zusammenhängende Aufgabe. Bei großen Projekten nur betroffene Module nachladen, nicht alle 11 historischen Einzelanalysen.
