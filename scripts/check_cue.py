"""One decision trace, screen-space pixels, no screenshot/engine access."""
import argparse
import json
from pathlib import Path
import sys
import unittest

SAMPLE = Path(__file__).resolve().parents[1]/"examples/neutral-cue.json"


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def number(n):
    return type(n) in (float,int) and -1e9 <= n <= 1e9


def box(v):
    need(isinstance(v,list) and len(v)==4 and all(map(number,v)), "bad rectangle")
    need(v[0]<v[2] and v[1]<v[3],"empty rectangle")
    return v


def inspect_trace(d):
    need(isinstance(d,dict) and d.get("source") in ("synthetic","declared_capture"),"source")
    keys = ["token"]
    if d["source"] == "declared_capture":
        keys += ["build_id","viewport_id","map_id","attempt_id","profile_id"]
    for k in keys:
        need(isinstance(d.get(k),str) and d[k].strip(),k)
    for k in ("min_warning_ms","max_gap_ms","min_side_px"):
        need(number(d.get(k)) and d[k]>0,k)
    left,top,right,bottom = box(d.get("safe_rect"))
    rows = d.get("frames")
    need(isinstance(rows,list) and len(rows)>=2,"frames")
    last = since = None
    resets = []
    for i,row in enumerate(rows):
        need(isinstance(row,list) and len(row)==5,"frame fields")
        t,rect,masks,world_clear,active = row
        need(number(t) and t>=0 and (last is None or t>last),"clock")
        need(isinstance(masks,list) and type(world_clear) is bool and type(active) is bool,"flags")
        need(active == (i==len(rows)-1),"end on first active frame")
        if last is not None and t-last>d["max_gap_ms"]:
            resets.append([t,"sample_gap"])
            since=None
        last=t
        for m in masks:
            box(m)
        reason = None
        if rect is None:
            reason = "no_projection"
        else:
            x,y,r,b = box(rect)
            if not world_clear:
                reason = "world_obscured"
            elif not (left<=x and top<=y and r<=right and b<=bottom):
                reason = "cropped"
            elif min(r-x,b-y)<d["min_side_px"]:
                reason = "too_small"
            elif any(x<m[2] and r>m[0] and y<m[3] and b>m[1] for m in masks):
                reason = "hud_mask"
        if reason:
            resets.append([t,reason])
            since=None
        elif since is None:
            since=t
    span=0 if since is None else last-since
    return {"token":d["token"],"source":d["source"],"resets":resets,
            "visible_since_ms":since,"visible_span_ms":span,
            "slack_ms":span-d["min_warning_ms"],"meets_policy":span>=d["min_warning_ms"],
            "limit":"Recorded samples only. No validation of player perception or capture provenance."}


class Tests(unittest.TestCase):
    def setUp(self):
        self.d=json.loads(SAMPLE.read_text())
        self.f=self.d["frames"]
    def read(self): return inspect_trace(self.d)
    def test_exact(self): self.assertEqual(self.read()["slack_ms"],0)
    def test_first_visible(self): self.assertEqual(self.read()["visible_since_ms"],80)
    def test_gap(self):
        self.f.pop(4)
        self.assertFalse(self.read()["meets_policy"])
    def test_cropped(self):
        self.f[-2][1][2]=1260
        self.assertFalse(self.read()["meets_policy"])
    def test_world(self):
        self.f[-2][3]=False
        self.assertFalse(self.read()["meets_policy"])
    def test_hud(self):
        self.f[4][2]=[[1099,190,1150,240]]
        self.assertFalse(self.read()["meets_policy"])
    def test_edge(self):
        self.f[4][2]=[[1110,190,1150,240]]
        self.assertTrue(self.read()["meets_policy"])
    def test_small(self):
        self.f[4][1][2]=1085
        self.assertFalse(self.read()["meets_policy"])
    def test_projection(self):
        self.f[-1][1]=None
        self.assertIsNone(self.read()["visible_since_ms"])
    def test_duplicate_time(self):
        self.f[1][0]=0
        self.assertRaises(ValueError,self.read)
    def test_nonfinite(self):
        self.f[1][0]=float("nan")
        self.assertRaises(ValueError,self.read)
    def test_early(self):
        self.f[2][-1]=True
        self.assertRaises(ValueError,self.read)
    def test_no_active(self):
        self.f[-1][-1]=False
        self.assertRaises(ValueError,self.read)
    def test_capture_metadata(self):
        self.d["source"]="declared_capture"
        self.assertRaises(ValueError,self.read)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--cue",type=Path)
    args=parser.parse_args()
    if args.self_test:
        return int(not unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful())
    if not args.cue: parser.error("--cue required")
    try:
        result=inspect_trace(json.loads(args.cue.read_text(encoding="utf-8")))
        print(json.dumps(result,indent=2))
        return 0 if result["meets_policy"] else 1
    except (ValueError,OSError) as exc:
        print(exc,file=sys.stderr)
        return 2


if __name__=="__main__":
    sys.exit(main())
