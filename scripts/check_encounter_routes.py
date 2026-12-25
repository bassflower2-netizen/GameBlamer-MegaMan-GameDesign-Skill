"""Screen piecewise-linear X/Z routes against simultaneous moving boxes.
Closed boundaries. Input coordinates are centres in cm and times in ms.
"""
import argparse
import itertools
import json
import math
from pathlib import Path
import sys
import unittest

EXAMPLE = Path(__file__).resolve().parents[1] / "examples/neutral-encounter.json"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def number(n):
    return type(n) in (float, int) and -1e8 <= n <= 1e8 and math.isfinite(n)


def half(v):
    return isinstance(v, list) and len(v) == 2 and all(number(n) and n > 0 for n in v)


def validate(d):
    require(isinstance(d, dict) and type(d.get("schema")) is int and d["schema"] == 1, "schema 1")
    require(d.get("source") in ("synthetic_fixture", "declared_local_capture"), "source")
    if d["source"] == "declared_local_capture":
        for k in ("build_id","map_id","entry_id","profile_id","run_id"):
            require(isinstance(d.get(k),str) and d[k].strip(), k)
    for k in ("duration_ms","cue_ms","response_ms","margin_cm"):
        require(number(d.get(k)) and d[k] >= 0, k)
    end = d["duration_ms"]
    require(end > 0 and d["cue_ms"] + d["response_ms"] <= end, "reaction beyond horizon")
    require(half(d.get("player_half_cm")), "player half extents")
    names = set()
    for group in ("routes", "threats"):
        rows = d.get(group)
        require(isinstance(rows,list) and rows, group)
        for obj in rows:
            require(isinstance(obj,dict), group + " entry")
            name = obj.get("id")
            require(isinstance(name,str) and name.strip() and name not in names, "missing or duplicate id")
            names.add(name)
            points = obj.get("points")
            require(isinstance(points,list) and len(points) >= 2, name + " point count")
            prev = -1
            for p in points:
                require(isinstance(p,list) and len(p) == 3 and all(number(x) for x in p), name + " point")
                require(0 <= p[0] <= end and prev < p[0], name + " time")
                prev = p[0]
            if group == "routes":
                require(points[0][0] == 0 and points[-1][0] == end, name + " incomplete")
                require(number(obj.get("decision_ms")) and 0 <= obj["decision_ms"] <= end, name + " decision")
            else:
                require(half(obj.get("half_cm")), name + " half extents")
    # Require identical pre-response motion even across different sampling rates.
    lock = d["cue_ms"] + d["response_ms"]
    base = d["routes"][0]["points"]
    for row in d["routes"][1:]:
        seq = row["points"]
        times = {p[0] for p in base + seq if p[0] < lock} | {lock}
        for t in times:
            require(all(abs(a-b) < 1e-6 for a,b in zip(at(base,t), at(seq,t))), "different start or anticipation")


def lerp(a,b,t):
    f = (t-a[0])/(b[0]-a[0])
    return tuple(a[i]+f*(b[i]-a[i]) for i in (1,2))


def at(points,t):
    for a,b in zip(points,points[1:]):
        if a[0] <= t <= b[0]:
            return lerp(a,b,t)
    raise ValueError("outside route")


def contact(a,b,c,d,extent):
    """Time interval where both axes overlap, or None."""
    lo, hi = max(a[0],c[0]), min(b[0],d[0])
    if lo > hi:
        return None
    p,q = lerp(a,b,lo), lerp(c,d,lo)
    x,y = lerp(a,b,hi), lerp(c,d,hi)
    start, stop = 0.0, 1.0
    for i, radius in enumerate(extent):
        r = p[i]-q[i]
        slope = (x[i]-y[i])-r
        if slope == 0:
            if abs(r) > radius:
                return None
        else:
            u, v = (-radius-r)/slope, (radius-r)/slope
            start, stop = max(start,min(u,v)), min(stop,max(u,v))
            if start > stop:
                return None
    return lo + start*(hi-lo), lo + stop*(hi-lo)


def first_hit(route, threat, dims, margin):
    size = [a+b+margin for a,b in zip(dims,threat["half_cm"])]
    p,q = route["points"], threat["points"]
    i = j = 0
    while i+1 < len(p) and j+1 < len(q):
        interval = contact(p[i],p[i+1],q[j],q[j+1],size)
        if interval is not None:
            return interval[0]
        if p[i+1][0] < q[j+1][0]:
            i += 1
        else:
            j += 1
    return None


def analyze(d):
    validate(d)
    earliest = d["cue_ms"] + d["response_ms"]
    rows = []
    for r in d["routes"]:
        hits = {}
        for h in d["threats"]:
            t = first_hit(r,h,d["player_half_cm"],d["margin_cm"])
            if t is not None:
                hits[h["id"]] = t
        rows.append({"route":r["id"],"first_contact_ms":hits,
                     "decision_in_time":r["decision_ms"] >= earliest})
    live = [r for r in rows if r["decision_in_time"]]
    safe = [r["route"] for r in live if not r["first_contact_ms"]]
    conflicts = []
    if live:
        for i,j in itertools.combinations([t["id"] for t in d["threats"]],2):
            sets = [set(r["first_contact_ms"]) for r in live]
            if (any(i not in s for s in sets) and any(j not in s for s in sets)
                    and all(i in s or j in s for s in sets)):
                conflicts.append([i,j])
    return {"source":d["source"], "earliest_response_ms":earliest, "routes":rows,
            "surviving_candidates":safe, "pair_conflicts":conflicts,
            "result":"CANDIDATE_FOUND" if safe else "NO_LISTED_CANDIDATE",
            "limits":"Declared paths and closed boxes only. No UE, terrain, input feasibility or fairness proof."}


class Tests(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        self.r = self.d["routes"]
        self.h = self.d["threats"]
    def result(self): return analyze(self.d)
    def invalid(self): self.assertRaises(ValueError,self.result)
    def test_baseline(self): self.assertEqual(self.result()["surviving_candidates"],["back"])
    def test_pair_conflict(self):
        self.r.pop()
        self.assertEqual(self.result()["pair_conflicts"],[["low","high"]])
    def test_low(self):
        self.h.pop()
        self.assertEqual(self.result()["surviving_candidates"],["jump","back"])
    def test_high(self):
        self.h.pop(0)
        self.assertEqual(self.result()["surviving_candidates"],["hold","back"])
    def test_between_samples(self):
        self.assertAlmostEqual(self.result()["routes"][0]["first_contact_ms"]["low"],550+32/0.6)
    def test_disjoint_time(self):
        self.assertIsNone(contact([0,0,0],[1,0,0],[2,0,0],[3,0,0],[1,1]))
    def test_touch(self):
        self.assertEqual(contact([0,0,0],[1,0,0],[1,1,1],[2,1,1],[1,1]),(1,1))
    def test_parallel(self):
        self.assertIsNone(contact([0,0,0],[2,2,0],[0,2,0],[2,4,0],[1,1]))
    def test_opposite(self):
        self.assertEqual(contact([0,0,0],[2,4,0],[0,4,0],[2,0,0],[1,1]),(.75,1.25))
    def test_disjoint_axes(self):
        self.assertIsNone(contact([0,0,0],[1,0,0],[0,0,5],[1,5,0],[1,1]))
    def test_retime(self):
        self.r.pop()
        for p in self.h[1]["points"]:
            p[0] += 400
        self.assertEqual(self.result()["surviving_candidates"],["jump"])
    def test_three_way_conflict(self):
        self.h.append({"id":"rear","half_cm":[3,3],"points":[[600,-100,30],[700,-100,30]]})
        self.assertEqual(self.result()["surviving_candidates"],[])
        self.assertEqual(self.result()["pair_conflicts"],[])
    def test_margin(self):
        self.d["margin_cm"]=20
        self.assertEqual(self.result()["surviving_candidates"],[])
    def test_premature(self):
        self.r[-1]["decision_ms"]=349
        self.assertEqual(self.result()["surviving_candidates"],[])
    def test_anticipation(self):
        self.r[1]["points"][1][1]=1
        self.invalid()
    def test_bad_time(self):
        self.r[0]["points"][1][0]=0
        self.invalid()
    def test_bad_end(self):
        self.r[0]["points"][-1][0]=1000
        self.invalid()
    def test_invalid_width(self):
        self.h[0]["half_cm"][0]=False
        self.invalid()
    def test_duplicate(self):
        self.h[0]["id"]="jump"
        self.invalid()
    def test_nan(self):
        self.r[0]["points"][1][1]=float("nan")
        self.invalid()
    def test_missing_provenance(self):
        self.d["source"]="declared_local_capture"
        self.invalid()
    def test_no_routes(self):
        self.r.clear()
        self.invalid()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--scene",type=Path)
    args = parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.scene:
        parser.error("--scene required")
    try:
        result = analyze(json.loads(args.scene.read_text(encoding="utf-8")))
        print(json.dumps(result,indent=2))
        return 0 if result["surviving_candidates"] else 1
    except (ValueError,OSError) as exc:
        print("Invalid scene:",exc,file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
