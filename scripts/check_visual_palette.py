"""Numerical review of declared sRGB pairs and signal redundancy; not a visual playtest."""
import argparse
import json
import math
import re
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FLOORS={"critical_standard":4.5,"critical_large":3.0,"inactive_info":3.0,"project_visual":1.0}
VISIBLE_NONCOLOR={"shape","motion","outline","text","icon","pattern","position"}
ALLOWED=VISIBLE_NONCOLOR|{"color","audio","haptic"}

def need(ok,msg):
    if not ok:raise ValueError(msg)
def name(x,msg):
    need(isinstance(x,str) and x.strip() and x==x.strip(),msg);return x
def luminance(rgb):
    need(isinstance(rgb,str) and re.fullmatch(r"#[a-fA-F0-9]{6}",rgb),"expected opaque #RRGGBB")
    v=[int(rgb[i:i+2],16)/255 for i in (1,3,5)]
    linear=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
    return sum(a*b for a,b in zip(linear,(.2126,.7152,.0722)))
def contrast(a,b):
    hi,lo=sorted([luminance(a),luminance(b)],reverse=True)
    return (hi+.05)/(lo+.05)

def validate(d,require_sampled=False):
    need(isinstance(d,dict) and type(d.get("schema")) is int and d["schema"]==1,"schema")
    need(d["source"] in {"swatch_proposal","render_sample"},"source")
    need(not require_sampled or d["source"]=="render_sample","swatches not a render sample")
    name(d["profile"],"profile")
    if d["source"]=="render_sample":
        for key in ("build_id","capture_id","settings_id"):name(d[key],key)
    colors=d["colors"];need(isinstance(colors,dict) and len(colors)>=2,"colors")
    for k,c in colors.items():name(k,"color id");luminance(c)
    checks=d["checks"];need(isinstance(checks,list) and bool(checks),"checks")
    ids=set();results=[]
    for check in checks:
        k=name(check["id"],"check id");need(k not in ids,"duplicate id");ids.add(k)
        cat=check["category"];need(cat in FLOORS,"category")
        ratio=check["min_ratio"]
        need(type(ratio) in (float,int) and math.isfinite(ratio) and FLOORS[cat]<=ratio<=21,"ratio target below floor or invalid")
        fg,bg=colors[check["fg"]],colors[check["bg"]]
        value=contrast(fg,bg);need(value+1e-12>=ratio,f"{k}: {value:.3f} < {ratio}")
        results.append({"id":k,"ratio":round(value,3),"target":ratio})
    need(any(c["category"]=="critical_standard" for c in checks),"no standard critical contrast pair")
    signals=d["signals"];need(isinstance(signals,list) and bool(signals),"signals")
    ids=set();n=0
    for s in signals:
        k=name(s["id"],"signal id");need(k not in ids,"duplicate signal");ids.add(k)
        need(type(s["critical"]) is bool,"critical Boolean")
        chans=s["channels"];need(isinstance(chans,list) and len(chans)==len(set(chans)) and set(chans)<=ALLOWED and bool(chans),"channels")
        name(s["description"],"description")
        if s["critical"]:
            n+=1;need(set(chans)&VISIBLE_NONCOLOR and len(set(chans))>=2,"critical signal lacks redundancy/visible noncolor channel")
    need(n>0,"no critical signal")
    return {"source":d["source"],"provenance_verified":False,"visual_quality_verified":False,"checks":results,"critical_signals":n}

class Tests(unittest.TestCase):
    def setUp(self):self.d=json.loads((ROOT/"examples/neutral-palette.json").read_text())
    def rejects(self):
        with self.assertRaises((ValueError,TypeError,KeyError)):validate(self.d)
    def test_fixture(self):self.assertEqual(len(validate(self.d)["checks"]),5)
    def test_black_white(self):self.assertAlmostEqual(contrast("#000000","#FFFFFF"),21)
    def test_same(self):self.assertAlmostEqual(contrast("#808080","#808080"),1)
    def test_symmetric(self):self.assertEqual(contrast("#FFAACC","#123456"),contrast("#123456","#FFAACC"))
    def test_invalid_hex(self):self.d["colors"]["ui_text"]="#FFF";self.rejects()
    def test_alpha_unsupported(self):self.d["colors"]["ui_text"]="#FFFFFF00";self.rejects()
    def test_low_contrast(self):self.d["colors"]["ui_text"]="#202033";self.rejects()
    def test_threshold_floor(self):self.d["checks"][0]["min_ratio"]=3;self.rejects()
    def test_bool_ratio(self):self.d["checks"][0]["min_ratio"]=True;self.rejects()
    def test_unknown_color(self):self.d["checks"][0]["fg"]="missing";self.rejects()
    def test_duplicate_check(self):self.d["checks"][1]["id"]=self.d["checks"][0]["id"];self.rejects()
    def test_color_only(self):self.d["signals"][0]["channels"]=["color","audio"];self.rejects()
    def test_single_shape(self):self.d["signals"][0]["channels"]=["shape"];self.rejects()
    def test_duplicate_signal(self):self.d["signals"][1]["id"]="danger";self.rejects()
    def test_no_critical_signal(self):
        for s in self.d["signals"]:s["critical"]=False
        self.rejects()
    def test_sampled_required(self):
        with self.assertRaises(ValueError):validate(self.d,True)
    def test_sample_provenance_fields(self):self.d["source"]="render_sample";self.rejects()
    def test_visual_not_verified(self):self.assertFalse(validate(self.d)["visual_quality_verified"])

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("--self-test",action="store_true");a.add_argument("--palette",type=Path);a.add_argument("--require-sampled",action="store_true");args=a.parse_args()
    if args.self_test:return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.palette:a.error("--palette required")
    try:r=validate(json.loads(args.palette.read_text(encoding="utf-8")),args.require_sampled)
    except (ValueError,TypeError,KeyError,OSError) as exc:print("FAIL:",exc,file=sys.stderr);return 1
    print(json.dumps(r,indent=2));print("PASS declared pairs and signal channels only; no actual visual quality proof.");return 0
if __name__=="__main__":raise SystemExit(main())
