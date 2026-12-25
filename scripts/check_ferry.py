"""Conservative horizontal landing windows for one periodic, level deck."""
import argparse
import json
import math
from pathlib import Path
import sys
import unittest

SAMPLE = Path(__file__).resolve().parents[1] / "examples/neutral-ferry.json"


def need(ok, message):
    if not ok:
        raise ValueError(message)


def scalar(n):
    return type(n) in (float,int) and -1e7 <= n <= 1e7 and math.isfinite(n)


def solve(d):
    need(isinstance(d,dict),"object required")
    for k in ("period_ms","step_ms","min_window_ms","arrival_error_ms"):
        need(type(d.get(k)) is int and 0 <= d[k] <= 1000000,k)
    period,step = d["period_ms"],d["step_ms"]
    need(0 < step <= period and period % step == 0 and period//step <= 20000,"grid")
    need(0 < d["min_window_ms"] <= period,"window")
    for k in ("half_width_cm","radius_cm","margin_cm"):
        need(scalar(d.get(k)) and d[k] >= 0,k)
    need(d["radius_cm"] > 0 and d["half_width_cm"] > 0,"geometry")
    for k in ("flight_ms","foot_x_cm"):
        r = d.get(k)
        need(isinstance(r,list) and len(r)==2 and all(map(scalar,r)) and r[0]<=r[1],k)
    lo,hi = d["flight_ms"]
    need(lo > 0,"flight")
    error = d["arrival_error_ms"]
    keys = d.get("platform_x_cm")
    need(isinstance(keys,list) and 2 <= len(keys) <= 500,"key count")
    for p in keys:
        need(isinstance(p,list) and len(p)==2 and all(map(scalar,p)),"key")
    need(keys[0][0]==0 and keys[-1][0]==period and keys[0][1]==keys[-1][1],"period seam")
    need(all(a[0]<b[0] for a,b in zip(keys,keys[1:])),"key order")
    def x(t):
        t %= period
        for (u,y),(v,z) in zip(keys,keys[1:]):
            if t <= v:
                return y+(z-y)*(t-u)/(v-u)
    def fits(start):
        # Certify the entire grid cell, including all possible arrivals.
        a,b = start+lo-error,start+step+hi+error
        xs = [x(a),x(b)]
        xs.extend(y for t,y in keys if (t-a)%period <= b-a)
        room = d["half_width_cm"]-d["radius_cm"]-d["margin_cm"]
        left,right = d["foot_x_cm"]
        return max(xs)-room <= left and right <= min(xs)+room
    runs = []
    for t in range(0,period,step):
        if fits(t):
            if runs and runs[-1][1] == t:
                runs[-1][1] += step
            else:
                runs.append([t,t+step])
    if len(runs)>1 and runs[0][0]==0 and runs[-1][1]==period:
        runs[-1][1] += runs.pop(0)[1]
    viable = [[a,b] for a,b in runs if b-a >= d["min_window_ms"]]
    return {"safe_cells_merged_ms":runs,"usable_launch_windows_ms":viable,
            "period_ms":period,"limit":"X support at contact only. No jump, collision, ride or UE proof."}


class Tests(unittest.TestCase):
    def setUp(self): self.d=json.loads(SAMPLE.read_text())
    def windows(self): return solve(self.d)["usable_launch_windows_ms"]
    def test_given(self): self.assertEqual(self.windows(),[[1360,2180]])
    def test_still(self):
        self.d["platform_x_cm"]=[[0,350],[2400,350]]
        self.assertEqual(self.windows(),[[0,2400]])
    def test_seam(self):
        self.d["flight_ms"]=[50,50]
        a,b=self.windows()[0]
        self.assertTrue(a<2400<b)
    def test_thin(self):
        self.d["half_width_cm"]=29
        self.assertFalse(self.windows())
    def test_full_period(self):
        self.d["arrival_error_ms"]=1300
        self.assertFalse(self.windows())
    def test_interior_peak(self):
        self.d["platform_x_cm"]=[[0,350],[2,800],[4,350],[2400,350]]
        self.assertNotEqual(self.windows(),[[0,2400]])
    def test_grid(self):
        self.d["step_ms"]=17
        self.assertRaises(ValueError,self.windows)
    def test_order(self):
        self.d["platform_x_cm"][1][0]=1200
        self.assertRaises(ValueError,self.windows)
    def test_nan(self):
        self.d["margin_cm"]=float("nan")
        self.assertRaises(ValueError,self.windows)
    def test_discontinuous(self):
        self.d["platform_x_cm"][-1][1]+=1
        self.assertRaises(ValueError,self.windows)
    def test_long_minimum(self):
        self.d["min_window_ms"]=2000
        self.assertFalse(self.windows())
    def test_uncertainty(self):
        old=self.windows()
        self.d["arrival_error_ms"]=0
        a,b=self.windows()[0]
        self.assertLess(a,old[0][0])
        self.assertGreater(b,old[0][1])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--ferry",type=Path)
    args=parser.parse_args()
    if args.self_test:
        return int(not unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful())
    if not args.ferry: parser.error("--ferry required")
    try:
        result=solve(json.loads(args.ferry.read_text(encoding="utf-8")))
        print(json.dumps(result,indent=2))
        return 0 if result["usable_launch_windows_ms"] else 1
    except (ValueError,OSError) as exc:
        print(exc,file=sys.stderr)
        return 2


if __name__=="__main__":
    sys.exit(main())
