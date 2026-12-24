"""Select required Markdown modules for a local agent; no network or dependencies."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = {
    "classic": ["research/classic.md"],
    "cl01": ["research/classic/CL01-mega-man.md"],
    "cl02": ["research/classic/CL02-mega-man-2.md"],
    "cl03": ["research/classic/CL03-mega-man-3.md"],
    "classic-early": ["research/classic/early-comparison.md", "rules/classic-early.md", "tests/classic-early-protocol.md"],
    "x": ["research/x-series.md"],
    "zero": ["research/zero-zx.md"],
    "zx": ["research/zero-zx.md"],
    "legends": ["research/legends.md"],
    "network": ["research/network-starforce.md"],
    "starforce": ["research/network-starforce.md"],
    "spinoffs": ["research/spinoffs.md"],
    "research": ["research/methodology.md", "research/catalog.tsv", "research/catalog-notes.md", "research/sources.md"],
    "movement": ["rules/movement.md"],
    "combat": ["rules/combat-boss.md"],
    "boss": ["rules/combat-boss.md"],
    "levels": ["rules/levels-progression.md"],
    "presentation": ["rules/presentation.md"],
    "ue5": ["engine/unreal-engine-5.md"],
    "qa": ["tests/acceptance.md"],
    "qwen": ["exports/qwen-lm-studio.md"],
}
SERIES = {"cl01", "cl02", "cl03", "classic-early", "classic", "x", "zero", "zx", "legends", "network", "starforce", "spinoffs"}

def select(topics):
    invalid = set(topics) - MODULES.keys()
    if invalid:
        raise ValueError("Unknown topic(s): " + ", ".join(sorted(invalid)))
    paths = ["SKILL.md"]
    if set(topics) & SERIES:
        paths.extend(["research/sources.md", "research/methodology.md"])
    for topic in topics:
        paths.extend(MODULES[topic])
    paths = list(dict.fromkeys(paths))
    for p in paths:
        if not (ROOT / p).is_file():
            raise FileNotFoundError(p)
    return paths

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topics", nargs="+", choices=sorted(MODULES))
    args = parser.parse_args()
    print(json.dumps(select(args.topics), indent=2))
