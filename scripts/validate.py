"""Validate repository structure, source keys, catalog IDs, and context routing."""
import csv
import re
from collections import Counter
from pathlib import Path
from select_context import MODULES, select

ROOT = Path(__file__).resolve().parents[1]
def main():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert re.match(r"^---\nname: gameblamer-megaman-gamedesign\ndescription: .+\n---\n", skill)
    for path in ["README.md", "CHANGELOG.md", "research/catalog.tsv", "research/catalog-notes.md",
                 "research/sources.md", "research/methodology.md", "exports/qwen-lm-studio.md"]:
        assert (ROOT / path).is_file(), path
    for asset in ("ue59/StageBoxProbe.h", "ue59/StageBoxProbe.cpp", "cpp/AttackWindow.h", "cpp/TestAttackWindow.cpp", "cpp/EncounterSlot.h", "cpp/TestEncounterSlot.cpp"):
        assert (ROOT / "examples" / asset).is_file(), asset
    for name in MODULES:
        assert select([name])[0] == "SKILL.md"
    assert "research/classic/CL02-mega-man-2.md" in select(["cl02"])
    assert "research/classic/CL01-mega-man.md" not in select(["cl02"])
    assert "research/classic/CL03-mega-man-3.md" not in select(["cl02"])
    assert "rules/classic-early.md" in select(["classic-early"])
    paths = select(["classic", "movement", "boss", "combat", "qa"])
    assert paths.count("rules/combat-boss.md") == 1
    assert "research/x-series.md" not in paths
    try:
        select(["not-a-topic"])
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid selector accepted")
    for i in range(1, 12):
        topic = f"cl{i:02d}"
        own = [p for p in select([topic]) if p.startswith("research/classic/CL")]
        assert len(own) == 1 and f"CL{i:02d}-" in own[0], own
    prototype = select(["prototype"])
    assert "rules/sidescrolling.md" in prototype
    assert "engine/unreal-engine-5.md" in prototype
    assert "tests/sidescrolling-protocol.md" in prototype
    assert "rules/shooter-production.md" in prototype
    assert "rules/design-depth.md" in prototype
    assert "research/classic/design-dna.md" in select(["classic-depth"])
    assert "research/genre-comparison.md" in select(["genre-design"])
    assert "rules/design-depth.md" in select(["production-depth"])
    assert "engine/ue59-runtime-recipes.md" in select(["ue-runtime"])
    assert "engine/ue59-verification.md" in select(["ue-verify"])
    assert (ROOT / "scripts/check_ue_test_log.py").is_file()
    assert "rules/stage-portfolio.md" in select(["stage-portfolio"])
    assert "research/playtest-iteration.md" in select(["playtest-lab"])
    assert (ROOT / "scripts/analyze_playtest.py").is_file()
    assert "engine/ue59-release-evidence.md" in select(["release-evidence"])
    assert (ROOT / "scripts/check_release_evidence.py").is_file()
    assert (ROOT / "scripts/run_skill_checks.py").is_file()
    assert "engine/ue59-visual-review.md" in select(["visual-review"])
    assert (ROOT / "scripts/check_visual_palette.py").is_file()
    assert "engine/ue59-layout-lab.md" in select(["layout-lab"])
    assert (ROOT / "scripts/check_layout.py").is_file()
    assert "engine/ue59-combat-runtime-lab.md" in select(["combat-runtime"])
    assert (ROOT / "scripts/check_combat_trace.py").is_file()
    assert "engine/ue59-campaign-save.md" in select(["campaign-save"])
    assert (ROOT / "scripts/check_campaign.py").is_file()
    assert "engine/ue59-motion-lab.md" in select(["motion-lab"])
    assert (ROOT / "scripts/check_motion_trace.py").is_file()
    assert "tests/agent-evaluation.md" in select(["agent-eval"])
    assert (ROOT / "scripts/prepare_context.py").is_file()
    for topic in ["slice-movement", "slice-combat", "slice-stage", "slice-art"]:
        assert len(select([topic])) >= 3
    assert "exports/autonomous-production.md" in select(["autonomous-production"])
    assert "engine/ue59-runtime-budget.md" in select(["performance-budget"])
    assert (ROOT / "scripts/check_art_manifest.py").is_file()
    assert "engine/ue59-stage-authoring.md" in select(["stage-authoring"])
    assert "rules/accessibility.md" in select(["accessibility"])
    assert "research/combat-balance.md" in select(["combat-depth"])
    assert "engine/ue59-art-pipeline.md" in select(["art-pipeline"])
    assert (ROOT / "scripts/check_balance_contract.py").is_file()
    assert not any(p.startswith("research/") for p in prototype)
    for topic, mandatory in {
        "shooter-level": "research/sidescroller-encounters.md",
        "shooter-gameplay": "engine/ue59-gameplay.md",
        "shooter-build": "engine/ue59-production.md",
        "shooter-qa": "tests/shooter-production-protocol.md",
    }.items():
        paths = select([topic])
        assert mandatory in paths and "rules/shooter-production.md" in paths, topic
        assert not any(p.startswith("research/classic/CL") for p in paths), paths
    assert "examples/neutral-shooter-stage.json" in select(["shooter-qa"])
    full = select(["classic-full", "sidescroll", "ue5", "qa"])
    for p in ["rules/classic-full.md", "rules/classic-early.md", "rules/sidescrolling.md",
              "research/sidescrolling.md", "tests/sidescrolling-protocol.md", "engine/unreal-engine-5.md"]:
        assert p in full, p
    assert not any(p.startswith("research/classic/CL") for p in full)
    for path, prefix, count in [("engine/ue59-enemy-return.md", "RS", 8), ("engine/ue59-crossing.md", "CX", 8), ("engine/ue59-boss-decisions.md", "BD", 10), ("engine/ue59-cue-visibility.md", "CV", 8), ("engine/ue59-ferry.md", "FM", 8), ("engine/ue59-stage-box-probe.md", "BX", 8), ("engine/ue59-encounter-routes.md", "ER", 8), ("engine/ue59-enemy-implementation.md", "EI", 10), ("research/classic/encounter-workshop.md", "EW", 8), ("rules/stage-portfolio.md", "PF", 10),
                                ("research/playtest-iteration.md", "PT", 8),
                                ("engine/ue59-visual-review.md", "VR", 10),
                                ("engine/ue59-layout-lab.md", "LY", 8),
                                ("engine/ue59-combat-runtime-lab.md", "RT", 10),
                                ("engine/ue59-campaign-save.md", "CP", 12),
                                ("engine/ue59-motion-lab.md", "ML", 8),
                                ("tests/agent-evaluation.md", "AE", 12),
                                ("rules/accessibility.md", "AC", 12),
                                ("rules/combat-depth.md", "CB", 12),
                                ("rules/design-depth.md", "DD", 20),
                                ("rules/classic-full.md", "F", 16),
                                ("rules/sidescrolling.md", "S", 18),
                                ("tests/sidescrolling-protocol.md", "SC", 16),
                                ("rules/shooter-production.md", "SP", 24),
                                ("tests/shooter-production-protocol.md", "SH", 24)]:
        keys = re.findall(r"^\| (" + prefix + r"\d{2}) \|", (ROOT / path).read_text(encoding="utf-8"), re.M)
        assert keys == [f"{prefix}{i:02d}" for i in range(1, count + 1)], (path, keys)
    source_keys = re.findall(r"^\| ([CSPDR]\d+) \|", (ROOT / "research/sources.md").read_text(encoding="utf-8"), re.M)
    sources = set(source_keys)
    assert len(source_keys) == len(sources), "Duplicate source ID"
    for path in ["engine/ue59-encounter-routes.md", "engine/ue59-enemy-implementation.md", "research/classic/encounter-workshop.md", "engine/ue59-stage-box-probe.md", "engine/ue59-ferry.md", "engine/ue59-cue-visibility.md", "engine/ue59-boss-decisions.md", "engine/ue59-crossing.md", "engine/ue59-enemy-return.md", "rules/stage-portfolio.md", "research/playtest-iteration.md", "engine/ue59-release-evidence.md", "engine/ue59-visual-review.md", "engine/ue59-layout-lab.md", "engine/ue59-combat-runtime-lab.md", "engine/ue59-campaign-save.md", "engine/ue59-motion-lab.md", "exports/autonomous-production.md", "engine/ue59-runtime-budget.md", "rules/accessibility.md", "engine/ue59-stage-authoring.md", "research/combat-balance.md", "engine/ue59-art-pipeline.md", "engine/ue59-runtime-recipes.md", "engine/ue59-verification.md", "research/classic/design-dna.md", "research/genre-comparison.md", "research/sidescroller-encounters.md", "engine/ue59-gameplay.md", "engine/ue59-production.md"]:
        source_mentions = set(re.findall(r"\b[PDR]\d{2,3}\b", (ROOT / path).read_text(encoding="utf-8")))
        assert source_mentions <= sources and len(source_mentions) >= 3, (path, source_mentions)
    with (ROOT / "research/catalog.tsv").open(encoding="utf-8", newline="") as fp:
        rows = list(csv.DictReader(fp, delimiter="\t"))
    ids=set()
    for r in rows:
        assert all(r.values()), r
        assert re.fullmatch(r"[A-Z]+\d{2,}", r["id"]) and r["id"] not in ids, r
        ids.add(r["id"])
        assert r["status"] in {"queued", "preliminary", "researched", "verified"}, r
        assert set(r["sources"].split(";")) <= sources, r
        if r["status"] == "researched":
            reports = list((ROOT / "research").rglob(r["id"] + "-*.md"))
            assert len(reports) == 1, (r, reports)
            report = reports[0].read_text(encoding="utf-8")
            assert "researched" in report and len(report) > 4000, r
            if r["id"].startswith("CL"):
                assert "Entscheidungs- und Engine-Labor" in report, r
            assert len(set(re.findall(r"\b[PDR]\d{2,3}\b", report)) & sources) >= 3, r
        if r["status"] == "verified":
            assert (ROOT / "research" / "verified" / (r["id"] + ".md")).is_file(), r
    for i in range(1, 12):
        matches = [r for r in rows if r["id"] == f"CL{i:02d}"]
        assert len(matches) == 1 and matches[0]["status"] in {"researched", "verified"}, matches
    for p in re.findall(r"\b(?:research|rules|engine|tests|exports|examples)/[a-zA-Z0-9._/-]+", skill + "\n" + (ROOT / "exports/module-index.md").read_text(encoding="utf-8")):
        assert (ROOT / p.rstrip(".")).is_file(), p
    print("PASS frontmatter, module paths, context routing, unique catalog IDs and source references")
    print("Catalog:", len(rows), dict(Counter(r["status"] for r in rows)))
    print("No game build or playtest executed.")

if __name__ == "__main__":
    main()
