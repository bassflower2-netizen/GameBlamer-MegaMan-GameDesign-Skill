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
    "cl04": ["research/classic/CL04-mega-man-4.md"],
    "cl05": ["research/classic/CL05-mega-man-5.md"],
    "cl06": ["research/classic/CL06-mega-man-6.md"],
    "cl07": ["research/classic/CL07-mega-man-7.md"],
    "cl08": ["research/classic/CL08-mega-man-8.md"],
    "cl09": ["research/classic/CL09-mega-man-9.md"],
    "cl10": ["research/classic/CL10-mega-man-10.md"],
    "cl11": ["research/classic/CL11-mega-man-11.md"],
    "classic-full": ["research/classic/full-comparison.md", "rules/classic-full.md", "rules/classic-early.md"],
    "classic-depth": ["research/classic/design-dna.md", "rules/design-depth.md"],
    "genre-design": ["research/genre-comparison.md", "rules/design-depth.md"],
    "ue-runtime": ["engine/ue59-runtime-recipes.md", "rules/design-depth.md"],
    "ue-verify": ["engine/ue59-verification.md", "tests/shooter-production-protocol.md"],
    "combat-depth": ["research/combat-balance.md", "rules/combat-depth.md", "examples/neutral-balance.json"],
    "art-pipeline": ["engine/ue59-art-pipeline.md", "rules/presentation.md"],
    "stage-authoring": ["engine/ue59-stage-authoring.md", "rules/shooter-production.md"],
    "accessibility": ["rules/accessibility.md"],
    "autonomous-production": ["exports/autonomous-production.md"],
    "performance-budget": ["engine/ue59-runtime-budget.md", "examples/neutral-art-manifest.json"],
    "agent-eval": ["tests/agent-evaluation.md"],
    "production-depth": ["rules/design-depth.md"],
    "slice-movement": ["rules/movement.md", "rules/sidescrolling.md", "tests/sidescrolling-protocol.md"],
    "slice-combat": ["rules/combat-boss.md", "rules/combat-depth.md", "rules/shooter-production.md"],
    "slice-stage": ["rules/levels-progression.md", "rules/design-depth.md", "engine/ue59-stage-authoring.md"],
    "slice-art": ["rules/presentation.md", "engine/ue59-art-pipeline.md"],
    "prototype": ["rules/classic-early.md", "rules/classic-full.md", "rules/sidescrolling.md", "rules/shooter-production.md", "rules/design-depth.md", "engine/unreal-engine-5.md", "tests/sidescrolling-protocol.md"],
    "shooter-level": ["research/sidescroller-encounters.md", "rules/shooter-production.md"],
    "shooter-gameplay": ["engine/ue59-gameplay.md", "rules/shooter-production.md"],
    "shooter-build": ["engine/ue59-production.md", "rules/shooter-production.md"],
    "shooter-qa": ["tests/shooter-production-protocol.md", "rules/shooter-production.md", "examples/neutral-shooter-stage.json"],
    "sidescroll": ["research/sidescrolling.md", "rules/sidescrolling.md", "tests/sidescrolling-protocol.md"],
    "classic-early": ["research/classic/early-comparison.md", "rules/classic-early.md", "tests/classic-early-protocol.md"],
    "x": ["research/x-series.md"],
    "zero": ["research/zero-zx.md"],
    "zx": ["research/zero-zx.md"],
    "legends": ["research/legends.md"],
    "network": ["research/network-starforce.md"],
    "starforce": ["research/network-starforce.md"],
    "spinoffs": ["research/spinoffs.md"],
    "research": ["research/methodology.md", "research/catalog.tsv", "research/catalog-notes.md", "research/sources.md"],
    "encounter-workshop": ["research/classic/encounter-workshop.md"],
    "enemy-implementation": ["engine/ue59-enemy-implementation.md"],
    "encounter-routes": ["engine/ue59-encounter-routes.md"],
    "stage-box-probe": ["engine/ue59-stage-box-probe.md"],
    "moving-platforms": ["engine/ue59-ferry.md"],
    "cue-visibility": ["engine/ue59-cue-visibility.md"],
    "boss-decisions": ["engine/ue59-boss-decisions.md"],
    "crossing-lab": ["engine/ue59-crossing.md"],
    "enemy-return": ["engine/ue59-enemy-return.md"],
    "stage-portfolio": ["rules/stage-portfolio.md"],
    "playtest-lab": ["research/playtest-iteration.md", "examples/neutral-playtest.json"],
    "release-evidence": ["engine/ue59-release-evidence.md", "examples/neutral-release-evidence.json"],
    "visual-review": ["engine/ue59-visual-review.md", "rules/presentation.md", "examples/neutral-palette.json"],
    "layout-lab": ["engine/ue59-layout-lab.md", "rules/levels-progression.md", "examples/neutral-layout.json"],
    "combat-runtime": ["engine/ue59-combat-runtime-lab.md", "rules/combat-depth.md", "examples/neutral-combat-policy.json"],
    "campaign-save": ["engine/ue59-campaign-save.md", "rules/levels-progression.md", "examples/neutral-campaign.json"],
    "motion-lab": ["engine/ue59-motion-lab.md", "rules/movement.md", "examples/neutral-motion-policy.json"],
    "movement": ["rules/movement.md"],
    "combat": ["rules/combat-boss.md", "rules/combat-depth.md"],
    "boss": ["rules/combat-boss.md", "rules/combat-depth.md"],
    "levels": ["rules/levels-progression.md"],
    "presentation": ["rules/presentation.md"],
    "ue5": ["engine/unreal-engine-5.md"],
    "qa": ["tests/acceptance.md"],
    "qwen": ["exports/qwen-lm-studio.md"],
}
SERIES = {"classic-depth", "genre-design", "combat-depth"} | {f"cl{i:02d}" for i in range(1, 12)} | {"classic-full", "sidescroll", "classic-early", "classic", "x", "zero", "zx", "legends", "network", "starforce", "spinoffs"}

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
