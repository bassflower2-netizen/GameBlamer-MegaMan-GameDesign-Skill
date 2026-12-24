"""Check a synthetic boss/window/weapon declaration; not an engine/game test."""
import argparse
import copy
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def integer(value, name, minimum=0):
    need(type(value) is int and value >= minimum, name)
    return value

def keyed(items, name):
    need(isinstance(items, list) and bool(items), name)
    out = {}
    for item in items:
        need(isinstance(item, dict), name)
        key = item.get("id")
        need(isinstance(key, str) and bool(key.strip()) and key not in out, name+" id")
        out[key] = item
    return out

def ceildiv(a, b):
    return (a + b - 1) // b

def hits(w, p):
    delay = w["start_ms"] + ceildiv(1000 * p["distance_cm"], w["speed_cm_s"])
    return max(0, 1 + (p["open_ms"] - 1 - delay) // w["interval_ms"])

def validate(data):
    need(isinstance(data, dict) and type(data.get("schema")) is int and data["schema"] == 1, "schema")
    roles = data["roles"]
    need(isinstance(roles, list) and len(roles) >= 2 and
         all(isinstance(r, str) and r.strip() for r in roles) and len(set(roles)) == len(roles), "roles")
    weapons = keyed(data["weapons"], "weapon")
    need("base" in weapons, "missing base")
    for wid,w in weapons.items():
        for key in ("damage", "interval_ms", "speed_cm_s"):
            integer(w[key], wid+" "+key, 1)
        integer(w["start_ms"], wid+" start")
        cost = integer(w["energy_cost"], wid+" cost")
        if wid == "base":
            need(cost == 0 and w["max_energy"] is None, "base must be unlimited")
        else:
            need(cost > 0 and integer(w["max_energy"], wid+" capacity", 1) >= cost, wid+" cannot fire")
        values = w["roles"]
        need(isinstance(values, list) and len(values) == len(roles) and
             all(type(n) is int and 0 <= n <= 3 for n in values), wid+" role ratings")
    report = {"model_only": True, "role_review": [], "bosses": {}}
    for wid,w in weapons.items():
        for oid,o in weapons.items():
            if wid != oid and all(a >= b for a,b in zip(w["roles"],o["roles"])) and any(a > b for a,b in zip(w["roles"],o["roles"])):
                report["role_review"].append(f"{wid} ordinal ratings dominate {oid}; review tradeoffs")
    rewards = set()
    for bid,b in keyed(data["bosses"], "boss").items():
        reward = b["reward"]
        need(isinstance(reward, str) and reward in weapons and reward != "base" and reward not in rewards, bid+" reward")
        rewards.add(reward)
        phases = []
        cycles_total = 0
        time_total = 0
        for pid,p in keyed(b["phases"], "phase").items():
            for key in ("hp", "cycle_ms", "open_ms", "telegraph_ms"):
                integer(p[key], pid+" "+key, 1)
            for key in ("distance_cm", "reaction_ms", "escape_ms", "margin_ms"):
                integer(p[key], pid+" "+key)
            need(p["open_ms"] + p["telegraph_ms"] <= p["cycle_ms"], pid+" overlapping budgets")
            need(p["reaction_ms"] + p["escape_ms"] + p["margin_ms"] <= p["telegraph_ms"], pid+" warning budget")
            n = {wid:hits(w,p) for wid,w in weapons.items()}
            need(n["base"] > 0, pid+" no base window")
            cycles = ceildiv(p["hp"], n["base"] * weapons["base"]["damage"])
            cycles_total += cycles
            time_total += cycles*p["cycle_ms"]
            phases.append({"id":pid,"window_hits":n,"base_cycles":cycles})
        report["bosses"][bid] = {"phases":phases,"base_cycles":cycles_total,"cycle_span_ms":time_total}
    return report

class Tests(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((ROOT/"examples/neutral-balance.json").read_text())
        self.w = self.d["weapons"][0]
        self.p = self.d["bosses"][0]["phases"][0]
    def rejects(self, where, key, value):
        where[key] = value
        with self.assertRaises((ValueError, KeyError, TypeError)):
            validate(self.d)
    def test_valid(self):
        r=validate(self.d)
        self.assertTrue(r["model_only"])
        self.assertEqual(r["bosses"]["neutral-test"]["phases"][0]["window_hits"]["base"],3)
    def test_exact_close_excluded(self):
        self.p["open_ms"]=350
        self.assertEqual(hits(self.w,self.p),0)
        self.assertRaises(ValueError,validate,self.d)
    def test_last_ms_included(self):
        self.p["open_ms"]=351
        self.assertEqual(hits(self.w,self.p),1)
    def test_flight_rounds_up(self):
        self.p["distance_cm"]=401
        self.p["open_ms"]=351
        self.assertEqual(hits(self.w,self.p),0)
    def test_bad_hp(self): self.rejects(self.p,"hp",0)
    def test_bool_hp(self): self.rejects(self.p,"hp",True)
    def test_bad_interval(self): self.rejects(self.w,"interval_ms",0)
    def test_bad_speed(self): self.rejects(self.w,"speed_cm_s",-1)
    def test_base_cost(self): self.rejects(self.w,"energy_cost",1)
    def test_base_cap(self): self.rejects(self.w,"max_energy",100)
    def test_special_cost(self): self.rejects(self.d["weapons"][1],"energy_cost",0)
    def test_ammo(self): self.rejects(self.d["weapons"][1],"max_energy",1)
    def test_bad_ratings(self): self.rejects(self.w,"roles",[1,2,-1,3])
    def test_impossible_telegraph(self): self.rejects(self.p,"telegraph_ms",849)
    def test_cycle(self): self.rejects(self.p,"cycle_ms",1949)
    def test_duplicate_phase(self):
        self.d["bosses"][0]["phases"].append(copy.deepcopy(self.p))
        self.assertRaises(ValueError,validate,self.d)
    def test_unknown_reward(self): self.rejects(self.d["bosses"][0],"reward","missing")
    def test_duplicate_reward(self):
        b=copy.deepcopy(self.d["bosses"][0]); b["id"]="second-boss"
        self.d["bosses"].append(b)
        self.assertRaises(ValueError,validate,self.d)
    def test_review_is_not_failure(self):
        self.d["weapons"][1]["roles"]=[3,3,3,3]
        self.assertTrue(validate(self.d)["role_review"])
    def test_duplicate_role(self): self.rejects(self.d,"roles",["one","one"])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--balance", type=Path)
    args=parser.parse_args()
    if args.self_test:
        suite=unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if not args.balance: parser.error("use --self-test or --balance")
    try:
        result=validate(json.loads(args.balance.read_text(encoding="utf-8")))
    except (ValueError,TypeError,KeyError,OSError) as exc:
        print("FAIL:",exc); return 1
    print(json.dumps(result,indent=2))
    print("PASS synthetic declaration; no engine or playtest executed")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
