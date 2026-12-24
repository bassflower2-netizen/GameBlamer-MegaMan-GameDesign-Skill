"""Conservative planar rectangle/path screening, no physics trajectory or UE export proof."""
import argparse
import collections
import copy
import json
import math
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def need(ok,msg):
    if not ok:raise ValueError(msg)
def num(x,msg,lo=None):
    need(type(x) in (int,float) and math.isfinite(x) and (lo is None or x>=lo),msg);return float(x)
def name(x,msg):
    need(isinstance(x,str) and x.strip() and x.strip()==x,msg);return x
def rect(r,msg):
    need(isinstance(r,list) and len(r)==4,msg);a,b,c,d=[num(v,msg) for v in r];need(a<b and c<d,msg+" rectangle");return a,b,c,d
def point(p):
    need(isinstance(p,list) and len(p)==2,"path point");return tuple(num(v,"coordinate") for v in p)
def close(a,b):return abs(a-b)<1e-6

def interior_segment(a,b,box):
    """Continuous segment intersects open rectangle interior; tangency allowed."""
    lo,hi=0.0,1.0
    for s,e,low,high in [(a[0],b[0],box[0],box[1]),(a[1],b[1],box[2],box[3])]:
        d=e-s
        if d==0:
            if not low<s<high:return False
        else:
            t0,t1=sorted(((low-s)/d,(high-s)/d))
            lo=max(lo,t0);hi=min(hi,t1)
            if lo>=hi:return False
    return lo<hi
def expand(r,radius,height,margin=0):
    return r[0]-radius-margin,r[1]+radius+margin,r[2]-height-margin,r[3]+margin

def visit(start,g,terminal=None):
    seen={start};todo=collections.deque([start])
    while todo:
        n=todo.popleft()
        if n==terminal:continue
        for other in g[n]:
            if other not in seen:seen.add(other);todo.append(other)
    return seen

def check(d,require_export=False):
    need(isinstance(d,dict) and type(d.get("schema")) is int and d["schema"]==1,"schema")
    need(d["source"] in {"synthetic","project_export"} and d["unit"]=="cm","source/units")
    need(not require_export or d["source"]=="project_export","synthetic fixture")
    for k in ("build_id","map","profile"):name(d[k],k)
    num(d["plane_y"],"plane_y")
    b=d["bounds"];bounds=rect([b["xmin"],b["xmax"],b["zmin"],b["zmax"]],"bounds")
    p=d["policy"]
    radius=num(p["radius"],"radius",0);h=num(p["height"],"height",0)
    margin=num(p["horizontal_margin"],"horizontal margin",0);hm=num(p["hazard_margin"],"hazard margin",0)
    runup=num(p["min_runup"],"runup",0);step=num(p["max_step"],"step",0)
    need(radius>0 and h>=2*radius and margin>0 and hm>0,"invalid body/margin")
    need(step==0,"model only equal-height walking")
    safe=radius+margin
    bands=[]
    need(isinstance(p["bands"],list) and p["bands"],"bands")
    for v in p["bands"]:
        lo=num(v["min_dz"],"lower");hi=num(v["max_dz"],"upper");dx=num(v["max_dx"],"max dx",0)
        need(lo<hi and dx>0,"band bounds");bands.append((lo,hi,dx))
    allids=set();actors=set()
    def parse(items):
        need(isinstance(items,list),"actor list")
        out={}
        for ob in items:
            k=name(ob["id"],"geometry id");actor=name(ob["actor"],"actor/component reference")
            need(k not in allids and actor not in actors,"duplicate geometry/actor")
            allids.add(k);actors.add(actor);out[k]=rect(ob["rect"],k)
        return out
    surfaces=parse(d["platforms"]);blockers=parse(d["blockers"]);hazards=parse(d["hazards"])
    need(1<len(surfaces)<=128,"platform count")
    for k,r in {**surfaces,**blockers,**hazards}.items():
        need(bounds[0]<=r[0] and r[1]<=bounds[1] and bounds[2]<=r[2] and r[3]<=bounds[3],"rect outside bounds")
    collision={k:expand(r,safe,h) for k,r in {**surfaces,**blockers}.items()}
    danger={k:expand(r,safe,h,hm) for k,r in hazards.items()}
    def point_clear(q):
        x,z=q
        need(bounds[0]+safe<=x<=bounds[1]-safe and bounds[2]<=z and z+h<=bounds[3],"path/capsule outside bounds")
        for k,r in {**collision,**danger}.items():
            need(not interior_segment(q,q,r),"blocked position: "+k)
    def support(k,x):
        r=surfaces[k]
        need(r[0]+safe<=x<=r[1]-safe,"unsafe platform landing: "+k)
        return x,r[3]
    anchors={};required=set()
    for item in d["platforms"]:
        k=item["id"];need(type(item["required"]) is bool,"required")
        if item["required"]:required.add(k)
        anchors[k]=support(k,num(item["anchor"],"anchor"));point_clear(anchors[k])
    start=d["start"];goal=d["goal"];need(start!=goal and {start,goal}<=required,"endpoints")
    cps=set()
    for cp in d["checkpoints"]:
        cid=name(cp["id"],"checkpoint id");need(cid not in allids and cid not in cps,"duplicate checkpoint")
        cps.add(cid);q=support(cp["platform"],num(cp["x"],"checkpoint position"));point_clear(q)
    g={k:set() for k in surfaces};reverse={k:set() for k in surfaces};reports=[]
    for link in d["links"]:
        k=name(link["id"],"link id");need(k not in allids and k not in cps,"duplicate link")
        allids.add(k)
        src,dst=link["from"],link["to"];need(src in surfaces and dst in surfaces and src!=dst and src!=goal,"link endpoints")
        need(dst not in g[src],"duplicate link pair")
        path=[point(v) for v in link["path"]];need(len(path)>=2,"path")
        need(all(close(a,b) for a,b in zip(path[0],anchors[src])) and all(close(a,b) for a,b in zip(path[-1],anchors[dst])),"path endpoints must match anchors")
        for q in path:point_clear(q)
        for a,b in zip(path,path[1:]):
            for obs,r in {**collision,**danger}.items():need(not interior_segment(a,b,r),f"{k} intersects {obs}")
        mode=link["kind"]
        if mode=="walk":
            need(link.get("takeoff_index") is None,"walk takeoff")
            need(close(surfaces[src][3],surfaces[dst][3]) and abs(surfaces[src][3]-surfaces[dst][3])<=step,"walk height")
            need(max(surfaces[src][0],surfaces[dst][0])<=min(surfaces[src][1],surfaces[dst][1]),"walk gap")
            need(all(close(q[1],anchors[src][1]) for q in path),"walk leaves floor")
            need(all(min(surfaces[src][0],surfaces[dst][0])+safe<=q[0]<=max(surfaces[src][1],surfaces[dst][1])-safe for q in path),"walk leaves support")
        else:
            need(mode=="jump","unsupported movement; manual project-specific proof required")
            ti=link["takeoff_index"];need(type(ti) is int and 0<=ti<len(path)-1,"takeoff index")
            take=path[ti];land=path[-1]
            need(all(close(a,b) for a,b in zip(take,support(src,take[0]))),"takeoff must be supported")
            dx=abs(land[0]-take[0]);dz=land[1]-take[1]
            direction=1 if land[0]>take[0] else -1
            need(abs(land[0]-take[0])>0,"vertical link needs specialized proof")
            need(all(close(q[1],take[1]) and surfaces[src][0]+safe<=q[0]<=surfaces[src][1]-safe for q in path[:ti+1]),"runup leaves source")
            need(all((b[0]-a[0])*direction>=0 for a,b in zip(path[:ti],path[1:ti+1])),"runup reversal")
            need((take[0]-path[0][0])*direction>=runup,"insufficient runup")
            allowed=[cap for lo,hi,cap in bands if lo<=dz<=hi]
            need(allowed and dx<=min(allowed),"outside combined measured band")
            need(max(q[1] for q in path[ti:])>max(take[1],land[1]),"jump path apex")
            reports.append({"link":k,"takeoff_landing_dx_cm":dx,"dz_cm":dz,"band_cap_cm":min(allowed)})
        g[src].add(dst);reverse[dst].add(src)
    reach=visit(start,g,goal);finish=visit(goal,reverse)
    need(required<=reach,"required platform unreachable")
    need(reach<=finish,"reachable dead end")
    need(reach==set(surfaces),"declared platform unreachable")
    return {"source":d["source"],"provenance_verified":False,"physics_verified":False,"reachable_platforms":sorted(reach),"jump_screen":reports,"checkpoints":len(cps)}

class Tests(unittest.TestCase):
    def setUp(self):self.d=json.loads((ROOT/"examples/neutral-layout.json").read_text())
    def rejects(self):
        with self.assertRaises((ValueError,TypeError,KeyError)):check(self.d)
    def test_fixture(self):self.assertEqual(len(check(self.d)["reachable_platforms"]),3)
    def test_export_not_verified(self):self.assertFalse(check(self.d)["physics_verified"])
    def test_require_export(self):
        with self.assertRaises(ValueError):check(self.d,True)
    def test_duplicate_platform_id(self):self.d["platforms"][1]["id"]="start";self.rejects()
    def test_duplicate_actor(self):self.d["platforms"][1]["actor"]="Synthetic_Start";self.rejects()
    def test_nan(self):self.d["platforms"][1]["rect"][0]=float("nan");self.rejects()
    def test_no_landing_width(self):self.d["platforms"][1]["anchor"]=362;self.rejects()
    def test_checkpoint_edge(self):self.d["checkpoints"][0]["x"]=0;self.rejects()
    def test_checkpoint_blocked(self):self.d["blockers"].append({"id":"ceiling","actor":"new","rect":[100,140,10,30]});self.rejects()
    def test_pit_hazard(self):self.d["hazards"][0]["rect"][3]=130;self.rejects()
    def test_ceiling_sweep(self):self.d["blockers"][0]["rect"]=[260,270,130,220];self.rejects()
    def test_invalid_jump_band(self):self.d["policy"]["bands"][1]["max_dx"]=150;self.rejects()
    def test_missing_rise_band(self):self.d["policy"]["bands"].pop();self.rejects()
    def test_bad_path_endpoint(self):self.d["links"][0]["path"][-1][0]+=1;self.rejects()
    def test_short_runup(self):self.d["policy"]["min_runup"]=100;self.rejects()
    def test_dead_end(self):
        self.d["bounds"]["xmin"]=-300
        self.d["platforms"].append({"id":"bonus","actor":"bonus_actor","rect":[-260,-100,-30,0],"anchor":-140,"required":False})
        self.d["links"].append({"id":"branch","from":"start","to":"bonus","kind":"jump","path":[[120,0],[35,0],[-60,100],[-140,0]],"takeoff_index":1})
        with self.assertRaisesRegex(ValueError,"reachable dead end"):check(self.d)
    def test_walk(self):
        d=copy.deepcopy(self.d);d["platforms"][1]["rect"]=[240,540,-30,0];d["platforms"][1]["anchor"]=410
        d["hazards"]=[]
        d["links"][0]={"id":"walk1","from":"start","to":"bridge","kind":"walk","path":[[120,0],[410,0]]}
        d["links"][1]["path"][0]=[410,0];d["links"][1]["path"][1]=[500,0]
        self.assertEqual(len(check(d)["reachable_platforms"]),3)
    def test_walk_no_gap(self):
        self.d["links"][0]={"id":"walk1","from":"start","to":"bridge","kind":"walk","path":[[120,0],[410,40]]};self.rejects()
    def test_required_unreachable(self):self.d["links"].pop();self.rejects()
    def test_duplicate_link(self):self.d["links"].append(copy.deepcopy(self.d["links"][0]));self.rejects()
    def test_unsupported(self):self.d["links"][0]["kind"]="moving_platform";self.rejects()
    def test_continuous_crossing(self):self.assertTrue(interior_segment((0,10),(100,10),(40,60,0,20)))
    def test_touch_boundary(self):self.assertFalse(interior_segment((0,20),(100,20),(40,60,0,20)))
    def test_stationary_inside(self):self.assertTrue(interior_segment((50,10),(50,10),(40,60,0,20)))
    def test_absence_of_interior(self):self.assertFalse(interior_segment((0,0),(30,10),(40,60,0,20)))

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("--self-test",action="store_true");a.add_argument("--layout",type=Path);a.add_argument("--require-export",action="store_true");args=a.parse_args()
    if args.self_test:return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.layout:a.error("--layout needed")
    try:r=check(json.loads(args.layout.read_text(encoding="utf-8")),args.require_export)
    except (ValueError,TypeError,KeyError,OSError) as exc:print("FAIL:",exc,file=sys.stderr);return 1
    print(json.dumps(r,indent=2));print("PASS rectangular path screening only; not a valid physics or map test.");return 0
if __name__=="__main__":raise SystemExit(main())
