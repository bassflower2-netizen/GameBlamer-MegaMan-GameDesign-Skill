"""Combine a visible cue, a scheduled moving deck and one obstacle in a synthetic lab."""
import argparse
import json
from pathlib import Path
import sys
import unittest
from check_cue import inspect_trace
from check_ferry import solve, scalar, need
from check_encounter_routes import first_hit

SAMPLE=Path(__file__).resolve().parents[1]/"examples/neutral-crossing.json"


def inside(phase, windows, period):
    return any(a<=phase<=b or a<=phase+period<=b for a,b in windows)


def analyze(d):
    need(isinstance(d,dict) and type(d.get("schema")) is int and d["schema"]==1,"schema")
    need(d["source"]=="synthetic" and d["cue"]["source"]=="synthetic","model only")
    cue=inspect_trace(d["cue"])
    f=d["ferry"]
    windows=solve(f)["usable_launch_windows_ms"]
    period=f["period_ms"]
    for k in ("response_ms","input_to_launch_ms","collision_margin_cm","phase_at_start_ms"):
        need(scalar(d[k]) and d[k]>=0,k)
    need(d["phase_at_start_ms"]<period and scalar(d["deck_top_cm"]),"phase or deck")
    h=d["threat"]
    need(h["id"]==cue["token"],"attack identity")
    for dims in (d["player_half_cm"],h["half_cm"]):
        need(isinstance(dims,list) and len(dims)==2 and all(scalar(x) and x>0 for x in dims),"half extents")
    radius,height=d["player_half_cm"]
    need(radius==f["radius_cm"],"different player radius")
    jump=d["jump_from_launch"]
    for path in (jump,h["points"]):
        need(isinstance(path,list) and len(path)>=2,"path")
        prev=-1
        for p in path:
            need(isinstance(p,list) and len(p)==3 and all(map(scalar,p)) and p[0]>=0 and p[0]>prev,"points")
            prev=p[0]
    need(h["points"][0][0]==d["cue"]["frames"][-1][0],"active onset mismatch")
    need(jump[0][0]==0 and f["flight_ms"][0]<=jump[-1][0]<=f["flight_ms"][1],"flight mismatch")
    need(f["foot_x_cm"][0]<=jump[-1][1]<=f["foot_x_cm"][1],"landing X")
    need(abs(jump[-1][2]-height-d["deck_top_cm"])<1e-6,"landing Z")
    launches=d["launches_ms"]
    need(isinstance(launches,list) and launches and all(scalar(t) and t>=d["input_to_launch_ms"] for t in launches)
         and launches==sorted(set(launches)),"launch times")
    need(h["points"][-1][0]<=launches[0]+jump[-1][0],"extend coverage beyond landing separately")
    earliest=None if cue["visible_since_ms"] is None else cue["visible_since_ms"]+d["response_ms"]
    rows=[]
    for t in launches:
        phase=(d["phase_at_start_ms"]+t)%period
        decision=t-d["input_to_launch_ms"]
        path=[[t+dt,x,z] for dt,x,z in jump]
        if t>0:
            path.insert(0,[0,*jump[0][1:]])
        hit=first_hit({"points":path},h,d["player_half_cm"],d["collision_margin_cm"])
        errors=[]
        if not cue["meets_policy"]: errors.append("warning")
        if earliest is None or decision<earliest: errors.append("early_input")
        if not inside(phase,windows,period): errors.append("deck")
        if hit is not None: errors.append("contact")
        rows.append(dict(input_ms=decision,launch_ms=t,phase_ms=phase,landing_ms=t+jump[-1][0],
                         contact_ms=hit,blocked_by=errors))
    return dict(cue=cue,earliest_input_ms=earliest,deck_windows_ms=windows,rows=rows,
                candidates_ms=[r["launch_ms"] for r in rows if not r["blocked_by"]],
                limit="Synthetic sampled launches, nominal jump, fixed cue and threat. No engine verification.")


class Tests(unittest.TestCase):
    def setUp(self):
        self.d=json.loads(SAMPLE.read_text())
    def result(self): return analyze(self.d)
    def invalid(self): self.assertRaises((ValueError,KeyError),self.result)
    def test_decision(self): self.assertEqual(self.result()["earliest_input_ms"],410)
    def test_early(self): self.assertIn("early_input",self.result()["rows"][1]["blocked_by"])
    def test_late(self): self.assertIn("deck",self.result()["rows"][-1]["blocked_by"])
    def test_hit(self): self.assertIn("contact",self.result()["rows"][5]["blocked_by"])
    def test_clear(self): self.assertIn(800,self.result()["candidates_ms"])
    def test_hidden(self):
        self.d["cue"]["frames"][-2][3]=False
        self.assertEqual(self.result()["candidates_ms"],[])
    def test_hold(self):
        self.d["threat"]["points"]=[[720,110,30],[780,110,30]]
        self.assertIn("contact",self.result()["rows"][-1]["blocked_by"])
    def test_seam(self): self.assertTrue(inside(40,[[2300,2500]],2400))
    def test_flight(self): self.d["jump_from_launch"][-1][0]=540; self.invalid()
    def test_no_mix(self): self.d["source"]="runtime"; self.invalid()
    def test_radius(self): self.d["player_half_cm"][0]=19; self.invalid()
    def test_id(self): self.d["threat"]["id"]="other"; self.invalid()
    def test_time(self): self.d["threat"]["points"][0][0]=721; self.invalid()
    def test_elevation(self): self.d["deck_top_cm"]=3; self.invalid()
    def test_coverage(self): self.d["threat"]["points"][-1][0]=1000; self.invalid()
    def test_order(self): self.d["launches_ms"].append(360); self.invalid()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--crossing",type=Path)
    args=parser.parse_args()
    if args.self_test:
        return int(not unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful())
    if not args.crossing: parser.error("--crossing required")
    try:
        result=analyze(json.loads(args.crossing.read_text(encoding="utf-8")))
        print(json.dumps(result,indent=2))
        return 0 if result["candidates_ms"] else 1
    except (ValueError,OSError,KeyError,TypeError,IndexError) as exc:
        print(exc,file=sys.stderr)
        return 2


if __name__=="__main__":
    sys.exit(main())
