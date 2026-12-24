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
    sources = set(re.findall(r"^\| ([CSPDR]\d+) \|", (ROOT / "research/sources.md").read_text(encoding="utf-8"), re.M))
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
            assert len(set(re.findall(r"\b[PDR]\d{2}\b", report)) & sources) >= 3, r
        if r["status"] == "verified":
            assert (ROOT / "research" / "verified" / (r["id"] + ".md")).is_file(), r
    for p in re.findall(r"\b(?:research|rules|engine|tests|exports)/[a-zA-Z0-9._/-]+", skill):
        assert (ROOT / p).is_file(), p
    print("PASS frontmatter, module paths, context routing, unique catalog IDs and source references")
    print("Catalog:", len(rows), dict(Counter(r["status"] for r in rows)))
    print("No game build or playtest executed.")

if __name__ == "__main__":
    main()
