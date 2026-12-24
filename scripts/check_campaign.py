"""Finite campaign, reward and save-commit reference model. No real filesystem writes."""
import argparse
import copy
import hashlib
import json
import sys
import unittest
from collections import deque
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def need(ok,msg):
    if not ok: raise ValueError(msg)
def ident(v,msg):
    need(isinstance(v,str) and v.strip() and v==v.strip(),msg)
    return v
def stringset(v,msg):
    need(isinstance(v,list),msg)
    out=set(ident(x,msg) for x in v)
    need(len(out)==len(v),msg+" duplicate")
    return frozenset(out)

class Campaign:
    def __init__(self, doc):
        need(isinstance(doc,dict) and type(doc.get("schema")) is int and doc["schema"]==1,"catalog schema")
        self.id=ident(doc["catalog_id"],"catalog id")
        self.base=ident(doc["base_weapon"],"base")
        self.final=ident(doc["final_stage"],"final")
        self.stages={}
        rewards={self.base}; maps=set()
        need(isinstance(doc["stages"],list) and 1<len(doc["stages"])<=14,"stage count (model bounded to 14)")
        for raw in doc["stages"]:
            k=ident(raw["id"],"stage id")
            need(k not in self.stages,"duplicate stage")
            prereq=stringset(raw["requires"],"prerequisites")
            need(k not in prereq,"self prerequisite")
            need(type(raw["required"]) is bool,"required")
            reward=raw["reward"]
            if reward is not None:
                ident(reward,"reward");need(reward not in rewards,"duplicate/base reward");rewards.add(reward)
            mapref=ident(raw["map"],"map")
            need(mapref.startswith("/Game/") and not any(x in mapref for x in ("..","\\"," ","?","#")), "map ref")
            need(mapref not in maps,"duplicate map ref");maps.add(mapref)
            self.stages[k]=(prereq,reward,raw["required"])
        need(self.final in self.stages and self.stages[self.final][2],"required final")
        for prereq,_,_ in self.stages.values():
            need(prereq<=self.stages.keys(),"unknown prerequisite")
        self.required=frozenset(k for k,(_,_,r) in self.stages.items() if r)
        need(self.required-{self.final}<=self.stages[self.final][0],"final must require every required stage")
        need(self.stages[self.final][0]<=self.required,"optional stage must not gate final")
        for k in self.required:
            need(self.stages[k][0]<=self.required,"optional stage must not gate required stage")
        need(all(self.final not in self.stages[k][0] for k in self.required-{self.final}),"required stage gates after final")
    def available(self,clears):
        self.validate_clears(clears)
        return frozenset(k for k,(req,_,_) in self.stages.items() if req<=clears)
    def validate_clears(self,clears):
        need(clears<=self.stages.keys(),"unknown cleared stage")
        need(all(self.stages[k][0]<=clears for k in clears),"prerequisite missing in save")
        # A mutually dependent bucket cannot be justified even if all IDs listed.
        reachable=set()
        while True:
            new={k for k in clears if self.stages[k][0]<=reachable}
            if new==reachable:break
            reachable=new
        need(reachable==clears,"impossible clear history")
    def weapons(self,clears):
        self.validate_clears(clears)
        return frozenset({self.base}|{self.stages[k][1] for k in clears if self.stages[k][1] is not None})
    def graph(self):
        start=frozenset(); seen={start};todo=deque([start]);reverse={};goals=set(); accessible=set()
        while todo:
            c=todo.popleft()
            if self.final in c:goals.add(c)
            for k in self.available(c):
                accessible.add(k)
                if k in c:continue
                nxt=c|{k}
                reverse.setdefault(nxt,set()).add(c)
                if nxt not in seen:seen.add(nxt);todo.append(nxt)
        reach=set(goals);todo=deque(goals)
        while todo:
            for prev in reverse.get(todo.popleft(),set()):
                if prev not in reach:reach.add(prev);todo.append(prev)
        need(goals and seen<=reach,"unfinishable reachable campaign state")
        need(accessible==self.stages.keys(),"unreachable declared stage")
        return {"states":len(seen),"goal_states":len(goals),"start_choices":sorted(self.available(start)),
                "all_stages_reachable":True,"model_only":True}

def canonical(payload):
    return json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode("utf-8")
def envelope(payload):
    return {"payload":copy.deepcopy(payload),"sha256":hashlib.sha256(canonical(payload)).hexdigest()}
class FutureFormat(ValueError): pass

def read_slot(slot,campaign,profile):
    need(isinstance(slot,dict) and set(slot)=={"payload","sha256"},"slot envelope")
    p=slot["payload"]
    need(isinstance(p,dict) and slot["sha256"]==hashlib.sha256(canonical(p)).hexdigest(),"slot checksum")
    schema=p.get("schema")
    if type(schema) is int and schema>1:raise FutureFormat("future save version; preserve, do not overwrite")
    need(type(schema) is int and schema==1,"save schema")
    need(set(p)=={"schema","catalog_id","profile_id","generation","cleared"},"save fields")
    need(p["catalog_id"]==campaign.id and p["profile_id"]==profile,"catalog/profile mismatch; preserve")
    need(type(p["generation"]) is int and p["generation"]>=0,"generation")
    clears=stringset(p["cleared"],"cleared")
    need(p["cleared"]==sorted(clears),"canonical clear ordering")
    campaign.validate_clears(clears)
    return copy.deepcopy(p)

def recover(slots,campaign,profile):
    need(isinstance(slots,dict) and set(slots)=={"A","B"},"slot pair")
    valid=[];warnings=[]
    for name,value in slots.items():
        if value is None:
            warnings.append(name+": absent");continue
        try:
            # Validly checksummed foreign catalog/profile is not data corruption and must not be overwritten.
            if isinstance(value,dict) and isinstance(value.get("payload"),dict):
                p=value["payload"]
                if value.get("sha256")==hashlib.sha256(canonical(p)).hexdigest():
                    if p.get("profile_id")!=profile or p.get("catalog_id")!=campaign.id:
                        raise FutureFormat("foreign catalog/profile; preserve both slots")
            valid.append((name,read_slot(value,campaign,profile)))
        except FutureFormat:raise
        except (ValueError,TypeError,KeyError) as ex:warnings.append(f"{name}: {ex}")
    need(valid,"no valid save; explicit recovery required")
    if len(valid)==2 and valid[0][1]["generation"]==valid[1][1]["generation"]:
        need(valid[0][1]==valid[1][1],"conflicting equal generations")
    if len(valid)==2:
        older,newer=sorted(valid,key=lambda item:item[1]["generation"])
        need(set(older[1]["cleared"])<=set(newer[1]["cleared"]),"newer save regresses clears")
    name,p=max(valid,key=lambda it:(it[1]["generation"],it[0]))
    return name,p,warnings

class Run:
    """A single-process model: fresh attempt IDs; one serialized candidate write."""
    def __init__(self,campaign,profile,slots=None):
        self.c=campaign;self.profile=ident(profile,"profile");self.counter=0;self.attempt=None;self.pending=None;self.inflight=None
        if slots is None:
            p={"schema":1,"catalog_id":self.c.id,"profile_id":profile,"generation":0,"cleared":[]}
            self.current="A";self.committed=p;self.slots={"A":envelope(p),"B":None}
        else:
            self.slots=copy.deepcopy(slots)
            self.current,self.committed,_=recover(self.slots,self.c,self.profile)
    @property
    def clears(self):return frozenset(self.committed["cleared"])
    def token(self):
        self.counter+=1;return self.counter
    def begin(self,stage):
        need(self.attempt is None and self.pending is None and self.inflight is None,"busy")
        need(stage in self.c.available(self.clears),"locked stage")
        token=self.token();self.attempt=(token,stage);return token
    def reset(self,token):
        need(self.attempt and self.attempt[0]==token,"stale reset")
        stage=self.attempt[1];new=self.token();self.attempt=(new,stage);return new
    def abort(self,token):
        need(self.attempt and self.attempt[0]==token,"stale abort");self.attempt=None
    def victory(self,token):
        if not self.attempt or self.attempt[0]!=token:return False
        stage=self.attempt[1];self.attempt=None
        if stage in self.clears:return True # replay triggers no new durable reward
        p=copy.deepcopy(self.committed);p["generation"]+=1;p["cleared"]=sorted(self.clears|{stage})
        self.pending=p;return True
    def begin_write(self):
        need(self.pending is not None and self.inflight is None,"save not ready or already writing")
        request=self.token();dest="B" if self.current=="A" else "A";payload=envelope(self.pending)
        self.inflight=(request,dest,payload);return request,dest,copy.deepcopy(payload)
    def finish_write(self,request,success,readback=None):
        if self.inflight is None or self.inflight[0]!=request:return False
        _,dest,expected=self.inflight
        self.inflight=None
        if not success:return False
        # The model accepts only a verified exact readback. Real UE code must use actual slot IO.
        try:
            p=read_slot(readback,self.c,self.profile)
            need(readback==expected,"candidate mismatch")
        except (ValueError,TypeError,KeyError):return False
        self.slots[dest]=copy.deepcopy(readback);self.current=dest;self.committed=p;self.pending=None
        return True

class Tests(unittest.TestCase):
    def setUp(self):
        self.doc=json.loads((ROOT/"examples/neutral-campaign.json").read_text())
        self.c=Campaign(self.doc);self.r=Run(self.c,"P")
    def clear(self,k):
        self.assertTrue(self.r.victory(self.r.begin(k)));t,_,p=self.r.begin_write();self.assertTrue(self.r.finish_write(t,True,p))
    def test_graph(self):self.assertTrue(self.c.graph()["all_stages_reachable"])
    def test_eight_start_choices(self):self.assertEqual(len(self.c.available(self.r.clears)),8)
    def test_locked_final(self):
        with self.assertRaises(ValueError):self.r.begin("final")
    def test_final_after_all(self):
        for k in "abcdefgh":self.clear(k)
        self.assertIn("final",self.c.available(self.r.clears));self.assertNotIn("bonus",self.r.clears)
    def test_optional_after_a(self):self.clear("a");self.assertIn("bonus",self.c.available(self.r.clears))
    def test_no_reward_before_commit(self):
        self.r.victory(self.r.begin("a"));self.assertNotIn("tool_a",self.c.weapons(self.r.clears))
    def test_reward_once(self):
        self.clear("a");gen=self.r.committed["generation"];self.r.victory(self.r.begin("a"));self.assertEqual(self.r.committed["generation"],gen);self.assertIsNone(self.r.pending)
    def test_duplicate_victory(self):
        t=self.r.begin("a");self.assertTrue(self.r.victory(t));self.assertFalse(self.r.victory(t))
    def test_stale_after_reset(self):
        t=self.r.begin("a");n=self.r.reset(t);self.assertFalse(self.r.victory(t));self.assertTrue(self.r.victory(n))
    def test_abort(self):
        t=self.r.begin("a");self.r.abort(t);self.assertFalse(self.r.victory(t))
    def test_busy(self):
        self.r.victory(self.r.begin("a"))
        with self.assertRaises(ValueError):self.r.begin("b")
    def test_write_fail_retry(self):
        self.r.victory(self.r.begin("a"));t,_,p=self.r.begin_write();self.assertFalse(self.r.finish_write(t,False));self.assertEqual(self.r.clears,frozenset())
        n,_,p2=self.r.begin_write();self.assertFalse(self.r.finish_write(t,True,p));self.assertTrue(self.r.finish_write(n,True,p2))
    def test_wrong_readback(self):
        self.r.victory(self.r.begin("a"));t,_,_=self.r.begin_write();self.assertFalse(self.r.finish_write(t,True,self.r.slots["A"]))
    def test_recover_newest(self):
        self.clear("a");self.clear("b");r=Run(self.c,"P",self.r.slots);self.assertEqual(r.clears,{"a","b"})
    def test_corrupt_newest(self):
        self.clear("a");self.clear("b");self.r.slots[self.r.current]["sha256"]="broken";r=Run(self.c,"P",self.r.slots);self.assertEqual(r.clears,{"a"})
    def test_no_valid(self):
        with self.assertRaises(ValueError):recover({"A":None,"B":None},self.c,"P")
    def test_future_block(self):
        p=copy.deepcopy(self.r.committed);p["schema"]=2;self.r.slots["B"]=envelope(p)
        with self.assertRaises(FutureFormat):Run(self.c,"P",self.r.slots)
    def test_foreign_block(self):
        p=copy.deepcopy(self.r.committed);p["profile_id"]="other";self.r.slots["B"]=envelope(p)
        with self.assertRaises(FutureFormat):Run(self.c,"P",self.r.slots)
    def test_conflicting_generation(self):
        p=copy.deepcopy(self.r.committed);p["cleared"]=["a"];self.r.slots["B"]=envelope(p)
        with self.assertRaises(ValueError):Run(self.c,"P",self.r.slots)
    def test_regression(self):
        self.clear("a");p=copy.deepcopy(self.r.committed);p["generation"]+=1;p["cleared"]=[];self.r.slots["A"]=envelope(p)
        with self.assertRaises(ValueError):Run(self.c,"P",self.r.slots)
    def test_only_new_write_survives_restart(self):
        self.r.victory(self.r.begin("a"));_,dest,data=self.r.begin_write();self.r.slots[dest]=data
        self.assertEqual(Run(self.c,"P",self.r.slots).clears,{"a"})
    def test_duplicate_reward(self):
        self.doc["stages"][1]["reward"]="tool_a"
        with self.assertRaises(ValueError):Campaign(self.doc)
    def test_required_depends_optional(self):
        self.doc["stages"][0]["requires"]=["bonus"]
        with self.assertRaises(ValueError):Campaign(self.doc)
    def test_cyclic_gates(self):
        self.doc["stages"][0]["requires"]=["b"];self.doc["stages"][1]["requires"]=["a"]
        with self.assertRaises(ValueError):Campaign(self.doc).graph()
    def test_invalid_clear(self):
        p=copy.deepcopy(self.r.committed);p["cleared"]=["final"]
        with self.assertRaises(ValueError):read_slot(envelope(p),self.c,"P")
    def test_final_requires_all(self):
        self.doc["stages"][-1]["requires"].remove("a")
        with self.assertRaises(ValueError):Campaign(self.doc)
    def test_stale_callback_after_success(self):
        self.r.victory(self.r.begin("a"));t,_,p=self.r.begin_write();self.r.finish_write(t,True,p);self.assertFalse(self.r.finish_write(t,True,p))

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--self-test",action="store_true");parser.add_argument("--campaign",type=Path);args=parser.parse_args()
    if args.self_test:return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.campaign:parser.error("--campaign is required")
    try:out=Campaign(json.loads(args.campaign.read_text(encoding="utf-8"))).graph()
    except (ValueError,KeyError,TypeError,OSError) as exc:print("FAIL:",exc,file=sys.stderr);return 1
    print(json.dumps(out,indent=2));print("PASS finite monotonic model; no real save I/O, map or game test.");return 0
if __name__=="__main__":raise SystemExit(main())
