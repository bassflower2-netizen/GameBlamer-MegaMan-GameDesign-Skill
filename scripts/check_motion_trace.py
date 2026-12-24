"""Measure explicit movement traces against a locked policy; never proves UE provenance."""
import argparse
import copy
import json
import math
import statistics
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"t", "x", "y", "z", "vx", "grounded", "events"}
SCENARIOS = {"jump_short", "jump_hold", "run_stop"}
EVENTS = {"press", "release", "takeoff", "land"}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def number(v, name, minimum=None):
    require(type(v) in (int, float) and math.isfinite(v), name)
    require(minimum is None or v >= minimum, name)
    return float(v)

def label(v, name):
    require(isinstance(v, str) and v.strip(), name)
    return v

def rate(v):
    require(type(v) is int and v > 0, "rate label")
    return v

def ordered_runs(doc):
    require(isinstance(doc, dict) and type(doc.get("schema")) is int and doc.get("schema") == 1, "trace schema")
    require(doc.get("source") in {"synthetic", "ue_capture"}, "source")
    for key in ("build_id", "engine_version", "map", "capture_id", "clock", "input_origin"):
        label(doc.get(key), key)
    require(doc["clock"] == "unpaused_game_seconds", "clock")
    require(doc["input_origin"] in {"synthetic", "injected_action", "physical_action"}, "input_origin")
    if doc["source"] == "ue_capture":
        require(doc["input_origin"] != "synthetic", "UE capture cannot use synthetic input label")
        require(doc["engine_version"].startswith("5.9"), "UE version not 5.9")
    runs = doc.get("runs")
    require(isinstance(runs, list) and runs, "runs")
    seen=set()
    for r in runs:
        require(isinstance(r, dict), "run")
        rid=label(r.get("id"), "run id")
        require(rid not in seen, "duplicate run id")
        seen.add(rid)
        require(r.get("scenario") in SCENARIOS, "scenario")
        rate(r.get("rate"))
        label(r.get("profile"), "profile")
        yield r

def samples(run, max_gap):
    rows = run.get("samples")
    require(isinstance(rows, list) and len(rows) >= 5, "samples")
    previous = None
    ev={}
    for i, row in enumerate(rows):
        require(isinstance(row, dict) and set(row)==FIELDS, "sample fields")
        for key in ("t","x","y","z","vx"):
            number(row[key], key, 0 if key=="t" else None)
        require(type(row["grounded"]) is bool, "grounded")
        require(isinstance(row["events"], list), "events")
        if previous is not None:
            dt=row["t"]-previous
            require(dt>0 and dt<=max_gap+1e-9, "timestamp ordering or sample gap")
        previous=row["t"]
        for event in row["events"]:
            require(event in EVENTS and event not in ev, "duplicate/unknown event")
            ev[event]=i
    return rows, ev

def evaluate_run(run, policy):
    rows,e=samples(run, policy["max_sample_gap_s"])
    require("press" in e and "release" in e and 0<e["press"]<e["release"], "press/release order or missing baseline")
    p,u=e["press"],e["release"]
    st=rows[p]
    require(rows[0]["grounded"], "baseline not grounded")
    report={"plane_error_cm":max(abs(r["y"]-policy["plane_y_cm"]) for r in rows),
            "hold_s":rows[u]["t"]-st["t"]}
    require(report["plane_error_cm"]<=policy["max_plane_error_cm"], "plane drift")
    if run["scenario"].startswith("jump"):
        require(set(e)=={"press","release","takeoff","land"}, "jump events incomplete")
        a,b=e["takeoff"],e["land"]
        require(p<=a<b<len(rows)-1 and u<=b, "takeoff/land order or missing end baseline")
        require(rows[a-1]["grounded"] and not rows[a]["grounded"], "takeoff inconsistent")
        require(rows[b]["grounded"] and all(not row["grounded"] for row in rows[a:b]), "land inconsistent")
        baseline=rows[a-1]["z"]
        apex=max(rows[a:b], key=lambda row:row["z"])
        report.update(action_to_takeoff_s=rows[a]["t"]-st["t"], ascent_cm=apex["z"]-baseline,
                      flight_s=rows[b]["t"]-rows[a]["t"], travel_cm=abs(rows[b]["x"]-rows[a-1]["x"]),
                      landing_delta_cm=rows[b]["z"]-baseline)
        require(abs(report["landing_delta_cm"])<=policy["level_floor_tolerance_cm"], "landing not on calibrated floor")
    else:
        require(set(e)=={"press","release"} and all(row["grounded"] for row in rows), "run_stop should remain grounded")
        require(abs(rows[p-1]["vx"])<=policy["stop_speed_cm_s"], "run starts moving")
        peak=max(abs(r["vx"]) for r in rows[p:u+1])
        require(peak>policy["stop_speed_cm_s"], "no movement")
        moving=next(i for i in range(p,u+1) if abs(rows[i]["vx"])>policy["stop_speed_cm_s"])
        # First sustained stopped position, defined over all remaining samples.
        last_moving=max((i for i in range(u,len(rows)) if abs(rows[i]["vx"])>policy["stop_speed_cm_s"]), default=u-1)
        stopped=max(u,last_moving+1)
        require(stopped<len(rows) and rows[-1]["t"]-rows[stopped]["t"]>=policy["stop_dwell_s"]-1e-9,
                "no sustained stop")
        report.update(action_to_motion_s=rows[moving]["t"]-st["t"], peak_speed_cm_s=peak,
                      stop_s=rows[stopped]["t"]-rows[u]["t"],
                      stop_travel_cm=max(abs(r["x"]-rows[u]["x"]) for r in rows[u:stopped+1]))
    for metric,bounds in policy["limits"][run["scenario"]].items():
        require(metric in report, f"unknown metric {metric}")
        require(bounds[0]-1e-9<=report[metric]<=bounds[1]+1e-9, f"{run['id']} outside {metric}: {report[metric]}")
    return report

def check(trace, policy, require_ue=False):
    require(isinstance(policy,dict) and type(policy.get("schema")) is int and policy.get("schema")==1,"policy schema")
    profile=label(policy.get("profile"),"profile")
    rates=policy.get("rates")
    require(isinstance(rates,list) and len(rates)>=2, "rates")
    require(len(set(rate(x) for x in rates))==len(rates), "duplicate rate")
    minimum=policy.get("min_repeats")
    require(type(minimum) is int and minimum>0,"min_repeats")
    for key in ("max_sample_gap_s","max_plane_error_cm","level_floor_tolerance_cm","stop_speed_cm_s","stop_dwell_s"):
        number(policy[key],key,0)
    require(policy["max_sample_gap_s"]>0 and policy["stop_dwell_s"]>0,"positive sample gap and dwell")
    number(policy["plane_y_cm"],"plane_y_cm")
    require(set(policy["limits"])==SCENARIOS and set(policy["across_rates"])==SCENARIOS,"scenario policy")
    mandatory={"jump_short":{"hold_s","ascent_cm","flight_s","action_to_takeoff_s","travel_cm"},
               "jump_hold":{"hold_s","ascent_cm","flight_s","action_to_takeoff_s","travel_cm"},
               "run_stop":{"hold_s","peak_speed_cm_s","stop_s","action_to_motion_s","stop_travel_cm"}}
    for s,limits in policy["limits"].items():
        require(mandatory[s]<=limits.keys(),"missing mandatory limits")
        for bounds in limits.values():
            require(isinstance(bounds,list) and len(bounds)==2,"bounds")
            require(number(bounds[0],"lower")<=number(bounds[1],"upper"),"inverted bounds")
    for s,tols in policy["across_rates"].items():
        require(isinstance(tols,dict) and bool(tols),"missing comparison metrics")
        for m,v in tols.items():
            require(m in policy["limits"][s],"unbounded comparison metric")
            number(v,"tolerance",0)
    min_gain=number(policy["min_hold_gain_cm"],"min hold gain",0)
    require(not require_ue or trace.get("source")=="ue_capture","synthetic trace rejected by --require-ue")
    result={}
    groups={}
    for run in ordered_runs(trace):
        require(run["profile"]==profile and run["rate"] in rates,"profile/rate mismatch")
        measurement=evaluate_run(run,policy)
        result[run["id"]]=measurement
        groups.setdefault((run["scenario"],run["rate"]),[]).append(measurement)
    medians={}
    for s in SCENARIOS:
        for hz in rates:
            g=groups.get((s,hz),[])
            require(len(g)>=minimum,f"missing repeat: {s}/{hz}")
            medians[(s,hz)]={m:statistics.median(v[m] for v in g) for m in g[0]}
        for m,tol in policy["across_rates"][s].items():
            values=[medians[(s,hz)][m] for hz in rates]
            require(max(values)-min(values)<=tol+1e-9,f"cross-rate spread: {s}/{m}")
    for hz in rates:
        require(medians[("jump_hold",hz)]["ascent_cm"]-medians[("jump_short",hz)]["ascent_cm"]>=min_gain-1e-9,
                f"hold jump gain: {hz}")
    return {"source":trace["source"],"provenance_verified":False,"build_id":trace["build_id"],"capture_id":trace["capture_id"],
            "runs":result,"medians":{f"{s}/{hz}":v for (s,hz),v in sorted(medians.items())}}

class Tests(unittest.TestCase):
    def setUp(self):
        self.trace=json.loads((ROOT/"examples/neutral-motion-trace.json").read_text())
        self.policy=json.loads((ROOT/"examples/neutral-motion-policy.json").read_text())
    def rejects(self):
        with self.assertRaises((ValueError,TypeError,KeyError)): check(self.trace,self.policy)
    def test_fixture(self): self.assertEqual(len(check(self.trace,self.policy)["runs"]),6)
    def test_requires_ue(self):
        with self.assertRaises(ValueError): check(self.trace,self.policy,True)
    def test_missing_run(self): self.trace["runs"].pop();self.rejects()
    def test_duplicate_run(self): self.trace["runs"].append(copy.deepcopy(self.trace["runs"][0]));self.rejects()
    def test_nonfinite(self): self.trace["runs"][0]["samples"][2]["x"]=float("nan");self.rejects()
    def test_bool_number(self): self.trace["runs"][0]["samples"][2]["x"]=True;self.rejects()
    def test_nonmonotonic(self): self.trace["runs"][0]["samples"][2]["t"]=0;self.rejects()
    def test_missing_press(self): self.trace["runs"][0]["samples"][1]["events"]=[];self.rejects()
    def test_duplicate_event(self): self.trace["runs"][0]["samples"][3]["events"].append("press");self.rejects()
    def test_wrong_profile(self): self.trace["runs"][0]["profile"]="other";self.rejects()
    def test_plane_drift(self): self.trace["runs"][0]["samples"][4]["y"]=4;self.rejects()
    def test_gap(self): self.policy["max_sample_gap_s"]=.005;self.rejects()
    def test_landing(self):
        r=self.trace["runs"][0];next(s for s in r["samples"] if "land" in s["events"])["grounded"]=False;self.rejects()
    def test_wrong_landing_height(self):
        r=self.trace["runs"][0];next(s for s in r["samples"] if "land" in s["events"])["z"]=100;self.rejects()
    def test_missing_threshold(self): del self.policy["limits"]["jump_short"]["ascent_cm"];self.rejects()
    def test_outside_threshold(self): self.policy["limits"]["jump_short"]["ascent_cm"]=[0,5];self.rejects()
    def test_hold_relation(self): self.policy["min_hold_gain_cm"]=300;self.rejects()
    def test_no_stop(self):
        r=next(r for r in self.trace["runs"] if r["scenario"]=="run_stop");r["samples"][-1]["vx"]=45;self.rejects()
    def test_wrong_clock(self): self.trace["clock"]="wall";self.rejects()
    def test_repeat_count(self): self.policy["min_repeats"]=2;self.rejects()
    def test_provenance_not_verified(self): self.assertFalse(check(self.trace,self.policy)["provenance_verified"])
    def test_cross_rate_failure(self):
        r=next(r for r in self.trace["runs"] if r["scenario"]=="jump_short" and r["rate"]==60)
        s=max(r["samples"],key=lambda s:s["z"]);s["z"]+=20
        self.policy["limits"]["jump_short"]["ascent_cm"]=[0,200];self.rejects()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--trace",type=Path);parser.add_argument("--policy",type=Path)
    parser.add_argument("--require-ue",action="store_true")
    args=parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.trace or not args.policy: parser.error("--trace and --policy required")
    try:
        report=check(json.loads(args.trace.read_text(encoding="utf-8")),json.loads(args.policy.read_text(encoding="utf-8")),args.require_ue)
    except (OSError,ValueError,TypeError,KeyError) as e:
        print("FAIL:",e,file=sys.stderr);return 1
    print(json.dumps(report,indent=2));print("PASS numerical trace policy only; provenance and gameplay acceptance separate.")
    return 0
if __name__=="__main__": raise SystemExit(main())
