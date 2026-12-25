"""Cross-check selected solid runtime boxes with a valid layout. No UE invocation."""
import argparse
import json
from pathlib import Path
import sys
import unittest
from check_layout import check, need, name, num

ROOT = Path(__file__).resolve().parents[1]
EPS = 0.01  # cm


def compare(plan, snap, require_runtime=False):
    check(plan,require_export=require_runtime)
    need(isinstance(snap,dict) and type(snap["schema"]) is int and snap["schema"] == 1, "snapshot schema")
    expected = "declared_runtime" if plan["source"] == "project_export" else "synthetic"
    need(snap["source"] == expected, "source mismatch")
    for field in ("build_id","profile","map"):
        need(plan[field] == snap[field], field + " differs")
    for field in ("radius","height","plane_y"):
        value = plan["plane_y"] if field == "plane_y" else plan["policy"][field]
        need(abs(num(snap[field],field)-value) <= EPS, field + " differs")
    need(snap["player_query"] is True and snap["upright"] is True, "capsule query/orientation")
    by_id = {p["id"]:p for p in plan["platforms"]+plan["blockers"]}
    seen, components = set(),set()
    need(isinstance(snap["boxes"],list) and snap["boxes"],"no boxes")
    for box in snap["boxes"]:
        key = name(box["id"], "box id")
        need(key in by_id and key not in seen, key+" unknown/duplicate")
        seen.add(key)
        component = name(box["component"],"component")
        need(component not in components,key+" repeated component")
        components.add(component)
        for flag in ("unrotated","stationary","query","blocks_player","player_blocks"):
            need(box[flag] is True, key+" "+flag)
        for field in ("center","half"):
            need(isinstance(box[field],list) and len(box[field]) == 3, key+" "+field)
        x,y,z = [num(n,key+" center") for n in box["center"]]
        a,b,c = [num(n,key+" extent") for n in box["half"]]
        need(min(a,b,c)>0, key+" invalid extent")
        need(abs(y-snap["plane_y"])+snap["radius"] <= b, key+" insufficient Y depth")
        for edge,actual,target in zip(("left","right","bottom","top"),(x-a,x+a,z-c,z+c),by_id[key]["rect"]):
            need(abs(actual-target) <= EPS, f"{key} {edge}: measured {actual}, plan {target}")
    need(set(by_id)==seen, "missing: "+", ".join(sorted(set(by_id)-seen)))
    return {"source":expected,"matched_solid_ids":sorted(seen),"tolerance_cm":EPS,
            "unverified":["capture provenance","unlisted geometry","hazards","runtime movement","gameplay"]}


class Tests(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((ROOT/"examples/neutral-layout.json").read_text())
        self.s = json.loads((ROOT/"examples/neutral-boxes.json").read_text())
        self.b = self.s["boxes"][0]
    def rejects(self): self.assertRaises(ValueError,compare,self.p,self.s)
    def test_match(self): self.assertEqual(len(compare(self.p,self.s)["matched_solid_ids"]),4)
    def test_no_runtime(self): self.assertRaises(ValueError,compare,self.p,self.s,True)
    def test_offset(self): self.b["center"][0]+=1; self.rejects()
    def test_depth(self): self.b["center"][1]+=50; self.rejects()
    def test_rotation(self): self.b["unrotated"]=False; self.rejects()
    def test_dynamic(self): self.b["stationary"]=False; self.rejects()
    def test_query(self): self.b["query"]=False; self.rejects()
    def test_player(self): self.b["player_blocks"]=False; self.rejects()
    def test_box(self): self.b["blocks_player"]=False; self.rejects()
    def test_duplicate(self): self.s["boxes"].append(self.b); self.rejects()
    def test_absent(self): self.s["boxes"].pop(); self.rejects()
    def test_map(self): self.s["map"]="different"; self.rejects()
    def test_scale(self): self.b["half"][0]*=2; self.rejects()
    def test_player_size(self): self.s["height"]=88; self.rejects()
    def test_bad_plane(self): self.s["plane_y"]=float("nan"); self.rejects()
    def test_tilt(self): self.s["upright"]=False; self.rejects()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--layout",type=Path)
    parser.add_argument("--snapshot",type=Path)
    parser.add_argument("--require-runtime",action="store_true")
    args=parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.layout or not args.snapshot:
        parser.error("--layout and --snapshot required")
    try:
        p,s = [json.loads(path.read_text(encoding="utf-8-sig")) for path in (args.layout,args.snapshot)]
        print(json.dumps(compare(p,s,args.require_runtime),indent=2))
        return 0
    except (ValueError,TypeError,KeyError,OSError,OverflowError,IndexError) as exc:
        print("Rejected:",exc,file=sys.stderr)
        return 1


if __name__=="__main__":
    sys.exit(main())
