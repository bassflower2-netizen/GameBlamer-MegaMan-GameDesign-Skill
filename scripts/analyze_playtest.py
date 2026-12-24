"""Analyze local, anonymized room visits. Descriptive only, never causal proof."""
import argparse
from collections import Counter, defaultdict
import copy
import json
import math
from pathlib import Path
import re
import statistics
import sys
import unittest

ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}")
TERMINALS = {"clear", "death", "quit", "interrupted"}
TRANSITIONS = {"advance", "backtrack"}


def valid_id(x):
    return isinstance(x, str) and ID.fullmatch(x) is not None


def number(x):
    return type(x) in (int, float) and math.isfinite(x) and x >= 0


def integer(x):
    return type(x) is int and x >= 0


def ratio(a, b):
    return {"numerator": a, "denominator": b, "ratio": a / b if b else None}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def validate(data):
    require(isinstance(data, dict) and type(data.get("schema")) is int and data["schema"] == 1, "schema 1")
    require(data.get("source") in ("synthetic_fixture", "declared_local_human"), "source")
    # Dataset describes ONE cohort, difficulty, stage, variant and build.
    for field in ("build_id", "variant_id", "stage_id", "experience", "input_profile", "difficulty", "route_profile", "map_revision"):
        require(valid_id(data.get(field)), f"missing/invalid {field}")
    require(isinstance(data.get("project_commit"), str)
            and re.fullmatch(r"[a-f0-9]{40}", data["project_commit"]), "project_commit")
    require(type(data.get("consent_recorded")) is bool, "consent flag")
    require(data["source"] != "declared_local_human" or data["consent_recorded"], "consent required for real observation")
    rooms, weapons = data.get("rooms"), data.get("weapons")
    require(isinstance(rooms, list) and rooms and all(valid_id(x) for x in rooms)
            and len(rooms) == len(set(rooms)), "nonempty unique known rooms")
    require(isinstance(weapons, list) and weapons and all(valid_id(x) for x in weapons)
            and len(weapons) == len(set(weapons)), "nonempty unique known weapons")
    runs = data.get("attempts")
    require(isinstance(runs, list), "attempts must be list")
    seen_ids, by_player = set(), defaultdict(list)
    for i, run in enumerate(runs):
        require(isinstance(run, dict), f"attempt {i} not object")
        pid, aid, order = run.get("participant"), run.get("id"), run.get("attempt_index")
        require(valid_id(pid) and valid_id(aid) and aid not in seen_ids, f"attempt {i}: invalid/duplicate identity")
        require(integer(order) and order > 0, f"{aid}: attempt_index")
        seen_ids.add(aid)
        by_player[pid].append(order)
        visits = run.get("visits")
        require(isinstance(visits, list) and visits, f"{aid}: missing visits")
        for j, v in enumerate(visits):
            require(isinstance(v, dict), f"{aid}: visit object")
            room, outcome = v.get("room"), v.get("outcome")
            require(valid_id(room) and room in rooms, f"{aid}: unknown room")
            require(isinstance(outcome,str) and outcome in (TERMINALS if j == len(visits)-1 else TRANSITIONS),
                    f"{aid}: terminal only at last visit")
            require(number(v.get("active_s")), f"{aid}: active_s")
            require(integer(v.get("damage_events")), f"{aid}: damage_events")
            if outcome == "death":
                require(valid_id(v.get("cause")), f"{aid}: death cause")
            else:
                require("cause" not in v, f"{aid}: unexpected death cause")
            # A weapon present in this visit's record was actually available
            # during the visit; uses include only accepted attacks.
            w = v.get("available_weapons")
            require(isinstance(w, dict), f"{aid}: available weapons object")
            for key, counts in w.items():
                require(key in weapons and isinstance(counts, dict), f"{aid}: unknown weapon")
                uses, effective = counts.get("uses"), counts.get("effective_uses")
                require(integer(uses) and integer(effective) and effective <= uses, f"{aid}: weapon use counts")
    for p, orders in by_player.items():
        require(sorted(orders) == list(range(1, len(orders)+1)), f"{p}: duplicate/gapped attempt order")
    return runs


def analyze(data):
    runs = validate(data)
    people = set()
    outcomes, first = Counter(), Counter()
    clear_times = []
    clear_people = set()
    room_stats = {r: {"visits": 0, "people": set(), "death_people": set(), "outcomes": Counter(),
                      "active_s": 0.0, "damage": 0, "causes": Counter()}
                  for r in data["rooms"]}
    weapon_stats = {w: {"available_visits": 0, "used_visits": 0, "people_available": set(),
                        "people_used": set(), "uses": 0, "effective": 0} for w in data["weapons"]}
    for run in runs:
        pid = run["participant"]
        people.add(pid)
        visits = run["visits"]
        terminal = visits[-1]["outcome"]
        outcomes[terminal] += 1
        if run["attempt_index"] == 1:
            first[terminal] += 1
        if terminal == "clear":
            clear_people.add(pid)
            clear_times.append(sum(v["active_s"] for v in visits))
        for v in visits:
            stat = room_stats[v["room"]]
            stat["visits"] += 1
            stat["people"].add(pid)
            stat["outcomes"][v["outcome"]] += 1
            stat["active_s"] += v["active_s"]
            stat["damage"] += v["damage_events"]
            if v["outcome"] == "death":
                stat["death_people"].add(pid)
                stat["causes"][v["cause"]] += 1
            for key, counts in v["available_weapons"].items():
                ws = weapon_stats[key]
                ws["available_visits"] += 1
                ws["people_available"].add(pid)
                if counts["uses"]:
                    ws["used_visits"] += 1
                    ws["people_used"].add(pid)
                ws["uses"] += counts["uses"]
                ws["effective"] += counts["effective_uses"]
    rooms = {}
    for key, s in room_stats.items():
        rooms[key] = {"visits": s["visits"], "participants_reached": len(s["people"]),
                      "outcomes": dict(s["outcomes"]), "death_per_visit": ratio(s["outcomes"]["death"],s["visits"]),
                      "affected_people_per_reached": ratio(len(s["death_people"]),len(s["people"])),
                      "damage_events_per_active_minute": ratio(s["damage"],s["active_s"]/60),
                      "active_s": s["active_s"], "death_causes": dict(s["causes"])}
    weapons = {}
    for key, s in weapon_stats.items():
        weapons[key] = {"used_visits_per_available_visit": ratio(s["used_visits"], s["available_visits"]),
                        "users_per_available_people": ratio(len(s["people_used"]), len(s["people_available"])),
                        "effective_uses_per_use": ratio(s["effective"],s["uses"])}
    return {"source": data["source"], "cohort": {k:data[k] for k in (
                "build_id","project_commit","map_revision","stage_id","variant_id","experience",
                "input_profile","difficulty","route_profile")},
            "participants": len(people), "attempts": len(runs), "attempt_outcomes": dict(outcomes),
            "first_attempt_outcomes": dict(first),
            "clear_per_started_attempt": ratio(outcomes["clear"],len(runs)),
            "clear_per_observed_decided_attempt_excluding_interrupts": ratio(outcomes["clear"],len(runs)-outcomes["interrupted"]),
            "first_attempt_clear_per_started": ratio(first["clear"],sum(first.values())),
            "participants_with_clear_per_participants": ratio(len(clear_people),len(people)),
            "successful_attempt_active_s": {"n": len(clear_times),
                "median": statistics.median(clear_times) if clear_times else None},
            "rooms": rooms, "weapons": weapons,
            "limitations": ["descriptive only; repeated attempts by same participant are not independent",
                            "interruption and quit distinct; unfinished attempts do not enter clear-time median",
                            "room deaths normalized by visits and participants reached; not a causal fairness measure",
                            "weapon availability is visit-level, not duration or equal opportunity",
                            "source label is a declaration, not capture or consent verification",
                            "small cohorts require observation and interviews rather than statistical claims"]}


def fixture():
    # Entirely invented data; toy room IDs do not define levels.
    def v(room, outcome, duration, cause=None, w=None):
        d = {"room": room, "outcome": outcome, "active_s": duration, "damage_events": int(outcome=="death"),
             "available_weapons": w if w is not None else {"base": {"uses": 2, "effective_uses": 1}}}
        if cause: d["cause"] = cause
        return d
    def a(pid, aid, idx, *visits):
        return {"participant": pid, "id": aid, "attempt_index": idx, "visits": list(visits)}
    return {"schema": 1, "source": "synthetic_fixture", "consent_recorded": False,
            "project_commit": "a"*40, "build_id":"toy-build","variant_id":"A","stage_id":"toy-stage",
            "map_revision":"toy-revision","experience":"mixed-example","input_profile":"controller",
            "difficulty":"default","route_profile":"base-only","rooms":["entry","challenge","finish","unreached"],
            "weapons":["base","utility"],
            "attempts":[a("p01","a01",1,v("entry","advance",8),v("challenge","death",12,"gap")),
                        a("p01","a02",2,v("entry","advance",6),v("challenge","advance",9),v("finish","clear",10)),
                        a("p02","a03",1,v("entry","advance",9),v("challenge","backtrack",10),
                          v("entry","advance",3),v("challenge","quit",7)),
                        a("p03","a04",1,v("entry","interrupted",2))]}


class PlaytestTests(unittest.TestCase):
    def setUp(self): self.data = fixture()
    def result(self): return analyze(self.data)
    def invalid(self): self.assertRaises(ValueError, self.result)
    def test_denominators(self):
        r=self.result()
        self.assertEqual(r["rooms"]["challenge"]["death_per_visit"],ratio(1,4))
        self.assertEqual(r["rooms"]["challenge"]["affected_people_per_reached"],ratio(1,2))
    def test_completion(self):
        r=self.result()
        self.assertEqual(r["clear_per_started_attempt"],ratio(1,4))
        self.assertEqual(r["clear_per_observed_decided_attempt_excluding_interrupts"],ratio(1,3))
    def test_first_attempt(self): self.assertEqual(self.result()["first_attempt_clear_per_started"],ratio(0,3))
    def test_clear_time(self): self.assertEqual(self.result()["successful_attempt_active_s"],{"n":1,"median":25})
    def test_no_exposure(self): self.assertIsNone(self.result()["rooms"]["unreached"]["death_per_visit"]["ratio"])
    def test_unavailable_weapon(self): self.assertIsNone(self.result()["weapons"]["utility"]["effective_uses_per_use"]["ratio"])
    def test_available_unused(self):
        self.data["attempts"][0]["visits"][0]["available_weapons"]["utility"]={"uses":0,"effective_uses":0}
        self.assertEqual(self.result()["weapons"]["utility"]["users_per_available_people"],ratio(0,1))
    def test_effective_gt_uses(self):
        self.data["attempts"][0]["visits"][0]["available_weapons"]["base"]["effective_uses"]=3
        self.invalid()
    def test_duplicate_attempt(self):
        self.data["attempts"].append(copy.deepcopy(self.data["attempts"][0])); self.invalid()
    def test_attempt_gap(self):
        self.data["attempts"][1]["attempt_index"]=3; self.invalid()
    def test_invalid_terminal(self):
        self.data["attempts"][0]["visits"][0]["outcome"]="clear"; self.invalid()
    def test_unclosed(self):
        self.data["attempts"][0]["visits"][-1]["outcome"]="advance"; self.invalid()
    def test_unknown_room(self):
        self.data["attempts"][0]["visits"][0]["room"]="unknown"; self.invalid()
    def test_nan(self):
        self.data["attempts"][0]["visits"][0]["active_s"]=float("nan"); self.invalid()
    def test_negative_damage(self):
        self.data["attempts"][0]["visits"][0]["damage_events"]=-1; self.invalid()
    def test_missing_cause(self):
        self.data["attempts"][0]["visits"][-1].pop("cause"); self.invalid()
    def test_unconsented(self):
        self.data["source"]="declared_local_human"; self.invalid()
    def test_empty(self):
        self.data["attempts"]=[]
        self.assertIsNone(self.result()["clear_per_started_attempt"]["ratio"])
    def test_zero_seconds(self):
        self.data["attempts"][1]["visits"][-1]["active_s"]=0
        self.assertIsNone(self.result()["rooms"]["finish"]["damage_events_per_active_minute"]["ratio"])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--dataset", type=Path)
    args=parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(PlaytestTests)).wasSuccessful() else 1
    if not args.dataset:
        parser.error("--dataset required")
    try:
        print(json.dumps(analyze(json.loads(args.dataset.read_text(encoding="utf-8"))),indent=2,allow_nan=False))
        return 0
    except (ValueError,OSError) as exc:
        print("REJECTED:",exc,file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
