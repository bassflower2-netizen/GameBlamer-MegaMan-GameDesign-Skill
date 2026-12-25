"""Run the skill's deterministic validation, not Unreal or Glimmer.

Use --json-out to save the transcript summary locally. No network or dependency
installation. Every command uses the current interpreter and repository root.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]
SUITES = (
    "check_crossing",
    "check_boss",
    "check_cue",
    "check_ferry",
    "check_progression", "check_camera_contract", "check_shooter_contract",
    "check_ue_test_log", "check_balance_contract", "check_art_manifest",
    "prepare_context", "check_motion_trace", "check_campaign", "check_combat_trace",
    "check_stage_boxes", "check_encounter_routes", "check_layout", "check_visual_palette", "check_release_evidence", "analyze_playtest",
)
FIXTURES = (
    ("prepare_context.py", "prototype", "--plan"),
    ("prepare_context.py", "prototype", "--part", "2"),
    ("crossing_report.py", "--check-demo"),
    ("check_crossing.py", "--crossing", "examples/neutral-crossing.json"),
    ("check_boss.py", "--boss", "examples/neutral-boss.json"),
    ("check_cue.py", "--cue", "examples/neutral-cue.json"),
    ("check_ferry.py", "--ferry", "examples/neutral-ferry.json"),
    ("check_stage_boxes.py", "--layout", "examples/neutral-layout.json", "--snapshot", "examples/neutral-boxes.json"),
    ("check_encounter_routes.py", "--scene", "examples/neutral-encounter.json"),
    ("check_shooter_contract.py", "--stage", "examples/neutral-shooter-stage.json"),
    ("check_balance_contract.py", "--balance", "examples/neutral-balance.json"),
    ("check_art_manifest.py", "--manifest", "examples/neutral-art-manifest.json"),
    ("check_motion_trace.py", "--trace", "examples/neutral-motion-trace.json", "--policy", "examples/neutral-motion-policy.json"),
    ("check_campaign.py", "--campaign", "examples/neutral-campaign.json"),
    ("check_combat_trace.py", "--trace", "examples/neutral-combat-trace.json", "--policy", "examples/neutral-combat-policy.json"),
    ("check_layout.py", "--layout", "examples/neutral-layout.json"),
    ("check_visual_palette.py", "--palette", "examples/neutral-palette.json"),
    ("check_release_evidence.py", "--manifest", "examples/neutral-release-evidence.json", "--root", "."),
    ("analyze_playtest.py", "--dataset", "examples/neutral-playtest.json"),
)


def parse_count(output):
    m = re.search(r"^Ran (\d+) tests? in ", output, re.M)
    if m:
        skips = re.search(r"^OK \(skipped=(\d+)\)", output, re.M)
        return int(m.group(1)), int(skips.group(1)) if skips else 0
    return len(re.findall(r"^PASS .+$", output, re.M)), 0


def run_one(cmd, is_suite=False, timeout=120):
    start = time.monotonic()
    try:
        proc = subprocess.run([sys.executable, "scripts/" + cmd[0], *cmd[1:]], cwd=ROOT,
                              capture_output=True, text=True, errors="replace", timeout=timeout)
        output = proc.stdout + "\n" + proc.stderr
        count, skips = parse_count(output) if is_suite else (0, 0)
        passed = proc.returncode == 0 and (not is_suite or count > 0) and skips <= count
        return {"command": list(cmd), "exit": proc.returncode,
                "status": ("PASS_WITH_SKIPS" if skips else "PASS") if passed else "FAIL",
                "test_count": count, "skipped": skips, "elapsed_s": round(time.monotonic() - start, 3),
                "output": output}
    except (subprocess.TimeoutExpired, OSError) as exc:
        return {"command": list(cmd), "exit": None, "status": "FAIL", "test_count": 0,
                "skipped": 0, "elapsed_s": round(time.monotonic() - start, 3), "output": str(exc)}


class RunnerTests(unittest.TestCase):
    def test_unittest(self): self.assertEqual(parse_count("Ran 24 tests in 0.1s\nOK\n"), (24,0))
    def test_unittest_singular(self): self.assertEqual(parse_count("Ran 1 test in 0s\nOK"), (1,0))
    def test_manual(self): self.assertEqual(parse_count("PASS a\nPASS b\n"), (2,0))
    def test_skipped(self): self.assertEqual(parse_count("Ran 3 tests in 0s\nOK (skipped=1)"), (3,1))
    def test_empty(self): self.assertEqual(parse_count("Build succeeded"), (0,0))
    def test_no_engine(self): self.assertTrue(all(x.startswith(("check_", "prepare_", "analyze_")) for x in SUITES))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(RunnerTests)).wasSuccessful() else 1
    from select_context import MODULES
    commands = [(("validate.py",), False)]
    commands += [(("run_skill_checks.py", "--self-test"), True)]
    commands += [((s + ".py", "--self-test"), True) for s in SUITES]
    commands += [(c, False) for c in FIXTURES]
    commands += [(("select_context.py", topic), False) for topic in sorted(MODULES)]
    commands += [(("prepare_context.py", "cl11", "--describe"), False)]
    records = []
    for cmd, suite in commands:
        r = run_one(cmd, suite)
        records.append(r)
        print(f"{r['status']:15s} {' '.join(cmd)}"
              + (f" ({r['test_count']} cases, {r['skipped']} skipped)" if suite else ""), flush=True)
        if r["status"] == "FAIL":
            # Never silently suppress failure details.
            print(r["output"])
    bad = [r for r in records if r["status"] == "FAIL"]
    skip = sum(r["skipped"] for r in records)
    passed = sum(r["test_count"] - r["skipped"] for r in records if r["status"] != "FAIL")
    summary = {"status": "FAIL" if bad else ("PASS_WITH_SKIPS" if skip else "PASS"),
               "synthetic_cases_passed": passed, "skipped": skip,
               "commands_run": len(records), "failed_commands": len(bad),
               "engine_run": False, "gameplay_tested": False, "model_run": False,
               "records": records}
    print(json.dumps({k:v for k,v in summary.items() if k != "records"}, indent=2))
    if args.json_out:
        try:
            args.json_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"Failed to write report: {exc}", file=sys.stderr)
            return 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
