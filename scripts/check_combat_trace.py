"""Verify an ordered attack/health event ledger, not the authenticity of UE captures."""
import argparse
import collections
import copy
import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUTCOMES={"applied","duplicate_event","duplicate_target","invulnerable","stale_epoch","inactive","friendly","dead","unknown_target"}

def need(ok,msg):
    if not ok:raise ValueError(msg)
def whole(x,msg,low=0):
    need(type(x) is int and x>=low,msg);return x
def token(x,msg):
    need(isinstance(x,str) and x.strip() and x==x.strip(),msg);return x
def validate_policy(p):
    need(isinstance(p,dict) and type(p.get("schema")) is int and p["schema"]==1,"policy schema")
    whole(p["threat_limit"],"threat limit",1)
    whole(p["min_epochs"],"min epochs",1);whole(p["min_deaths"],"min deaths")
    required=set(p["required_outcomes"])
    need(isinstance(p["required_outcomes"],list) and required<=OUTCOMES and "applied" in required,"outcomes")
    need(isinstance(p["attacks"],dict) and bool(p["attacks"]),"attacks")
    for k,a in p["attacks"].items():
        token(k,"attack id")
        need(a["team"] in {"player","enemy"},"team")
        whole(a["telegraph_ms"],"telegraph",1 if a["team"]=="enemy" else 0)
        whole(a["active_min_ms"],"active minimum",1);whole(a["active_max_ms"],"active maximum",1)
        need(a["active_min_ms"]<=a["active_max_ms"],"active bounds")
        whole(a["recovery_ms"],"recovery");whole(a["damage"],"damage",1)

class Ledger:
    def __init__(self,p):
        self.p=p;self.epoch=0;self.open=False;self.entities={};self.attacks={};self.events={};self.seen_hits=set()
        self.outcomes=collections.Counter();self.deaths=0;self.finished=False;self.last_time=-1
    def threats(self):
        return sum(a["def"]["team"]=="enemy" and a["state"] in {"telegraph","active"} for a in self.attacks.values())
    def living(self,id):
        need(id in self.entities and self.entities[id]["hp"]>0,"owner not living")
        return self.entities[id]
    def check_deadlines(self,t):
        for a in self.attacks.values():
            if a["state"]=="active":need(t<=a["active"]+a["def"]["active_max_ms"],"active overdue")
    def terminal(self):
        need(all(a["state"] in {"closed","cancelled"} for a in self.attacks.values()),"open attacks at attempt end")
        need(all(e["hp"]>0 or e["death"] for e in self.entities.values()),"unlogged death")
    def hit(self,row,t):
        e=row["epoch"];aid=token(row["id"],"hit attack ID");target=token(row["target"],"target ID")
        eid=token(row["event"],"hit event ID")
        obj=self.entities.get(target)
        a=self.attacks.get(aid)
        # Compare actual observed resolver outcome, do not trust a PASS flag.
        need(e<=self.epoch,"future hit epoch")
        if not self.open or e!=self.epoch:out="stale_epoch"
        elif not obj:out="unknown_target"
        elif not a or a["state"]!="active" or t>=a["active"]+a["def"]["active_max_ms"] or self.entities[a["owner"]]["hp"]<=0:out="inactive"
        elif a["def"]["team"]==obj["team"]:out="friendly"
        elif obj["hp"]<=0:out="dead"
        elif eid in self.events:
            need(self.events[eid]==(aid,target),"hit event reused for different target/attack")
            out="duplicate_event"
        else:
            self.events[eid]=(aid,target)
            if (aid,target) in self.seen_hits:out="duplicate_target"
            else:
                self.seen_hits.add((aid,target))
                if t<obj["iframe_until"]:out="invulnerable"
                else:
                    obj["hp"]=max(0,obj["hp"]-a["def"]["damage"]);obj["iframe_until"]=t+obj["iframe_ms"];out="applied"
        need(row["outcome"]==out,f"resolver outcome expected {out}, got {row['outcome']}")
        expected=obj["hp"] if obj else None
        need(row["hp_after"]==expected and (expected is None or type(row["hp_after"]) is int),"HP disagreement")
        self.outcomes[out]+=1
    def process(self,row):
        t=whole(row["t"],"timestamp");e=whole(row["epoch"],"epoch",1);k=row["kind"]
        need(t>=self.last_time,"time went backwards");self.last_time=t
        need(not self.finished,"events after trace end")
        if self.open:self.check_deadlines(t)
        if k=="start":
            need(not self.open and e==self.epoch+1,"epoch sequence")
            self.open=True;self.epoch=e;self.entities={};self.attacks={};self.events={};self.seen_hits=set();return
        if k=="hit":self.hit(row,t);return
        need(self.open and e==self.epoch,"wrong event epoch")
        if k in {"end","reset"}:
            self.terminal();self.open=False;self.finished=(k=="end");return
        aid=token(row["id"],"entity or attack id")
        if k=="entity":
            need(aid not in self.entities and row["team"] in {"player","enemy"},"entity ID/team")
            self.entities[aid]={"team":row["team"],"hp":whole(row["hp"],"HP",1),
                                "iframe_ms":whole(row["iframe_ms"],"i-frame"),"iframe_until":-1,"death":False}
            return
        if k=="death":
            obj=self.entities.get(aid);need(obj is not None and obj["hp"]==0 and not obj["death"],"invalid/duplicate death")
            need(all(a["owner"]!=aid or a["state"] in {"closed","cancelled"} for a in self.attacks.values()),"death retains attack")
            obj["death"]=True;self.deaths+=1;return
        if k=="begin":
            owner=token(row["owner"],"owner");obj=self.living(owner)
            need(aid not in self.attacks,"reused attack ID within epoch")
            need(all(a["owner"]!=owner or a["state"] in {"closed","cancelled"} for a in self.attacks.values()),"owner still busy")
            attack=self.p["attacks"][row["attack"]]
            need(attack["team"]==obj["team"],"attack team mismatch")
            self.attacks[aid]={"owner":owner,"def":attack,"state":"telegraph","begin":t,"warning":None}
            need(self.threats()<=self.p["threat_limit"],"threat limit")
            return
        need(aid in self.attacks,"unknown attack")
        a=self.attacks[aid];d=a["def"]
        if k=="warning":
            need(a["state"]=="telegraph" and a["warning"] is None,"warning duplicate or late");a["warning"]=t
        elif k=="active":
            self.living(a["owner"]);need(a["state"]=="telegraph","active transition")
            start=a["warning"] if a["warning"] is not None else a["begin"]
            need(d["team"]!="enemy" or a["warning"] is not None,"missing warning")
            need(t-start>=d["telegraph_ms"],"warning too short")
            a["state"]="active";a["active"]=t
        elif k=="end_active":
            need(a["state"]=="active" and d["active_min_ms"]<=t-a["active"]<=d["active_max_ms"],"active duration")
            a["state"]="recovery";a["recovery"]=t
        elif k=="recover":
            need(a["state"]=="recovery" and t-a["recovery"]>=d["recovery_ms"],"recovery too short")
            a["state"]="closed"
        elif k=="cancel":
            need(a["state"] in {"telegraph","active","recovery"},"cancel transition")
            a["state"]="cancelled"
        else:raise ValueError("unknown event kind")

def check(trace,policy,require_ue=False):
    validate_policy(policy)
    need(isinstance(trace,dict) and type(trace.get("schema")) is int and trace["schema"]==1,"trace schema")
    need(trace["source"] in {"synthetic","ue_capture"} and trace["clock"]=="game_ms","trace source/clock")
    for k in ("engine_version","build_id","capture_id"):token(trace[k],k)
    need(not require_ue or trace["source"]=="ue_capture","synthetic capture")
    if trace["source"]=="ue_capture":need(trace["engine_version"].startswith("5.9"),"version")
    need(isinstance(trace["events"],list) and trace["events"],"empty ledger")
    ledger=Ledger(policy)
    for i,r in enumerate(trace["events"],1):
        need(whole(r["seq"],"seq",1)==i,"missing/duplicate sequence")
        ledger.process(r)
    need(ledger.finished and not ledger.open,"trace incomplete")
    need(ledger.epoch>=policy["min_epochs"] and ledger.deaths>=policy["min_deaths"],"missing lifecycle coverage")
    need(set(policy["required_outcomes"])<=ledger.outcomes.keys(),"missing outcome coverage")
    return {"source":trace["source"],"provenance_verified":False,"build_id":trace["build_id"],"capture_id":trace["capture_id"],
            "epochs":ledger.epoch,"deaths":ledger.deaths,"outcomes":dict(ledger.outcomes)}

class Tests(unittest.TestCase):
    def setUp(self):
        self.t=json.loads((ROOT/"examples/neutral-combat-trace.json").read_text())
        self.p=json.loads((ROOT/"examples/neutral-combat-policy.json").read_text())
    def rejects(self):
        with self.assertRaises((ValueError,TypeError,KeyError)):check(self.t,self.p)
    def row(self,i):return self.t["events"][i-1]
    def test_fixture(self):self.assertEqual(check(self.t,self.p)["outcomes"]["applied"],3)
    def test_missing_seq(self):self.row(9)["seq"]=8;self.rejects()
    def test_timer_order(self):self.row(7)["t"]=1;self.rejects()
    def test_early_active(self):self.p["attacks"]["enemy_arc"]["telegraph_ms"]=401;self.rejects()
    def test_missing_warning(self):self.row(5)["kind"]="cancel";self.rejects()
    def test_duplicate_warning(self):self.row(6)["kind"]="warning";self.rejects()
    def test_short_active(self):self.p["attacks"]["player_bolt"]["active_min_ms"]=100;self.rejects()
    def test_old_attack_overdue(self):self.p["attacks"]["enemy_arc"]["active_max_ms"]=149;self.rejects()
    def test_short_recovery(self):self.p["attacks"]["player_bolt"]["recovery_ms"]=101;self.rejects()
    def test_wrong_team(self):self.row(4)["owner"]="p";self.rejects()
    def test_duplicate_claimed_applied(self):self.row(9)["outcome"]="applied";self.rejects()
    def test_duplicate_contact(self):self.row(10)["outcome"]="applied";self.rejects()
    def test_wrong_health(self):self.row(8)["hp_after"]=10;self.rejects()
    def test_hit_after_cancel(self):self.row(16)["outcome"]="applied";self.rejects()
    def test_stale_after_reset(self):self.row(23)["outcome"]="applied";self.rejects()
    def test_required_coverage(self):self.p["required_outcomes"].append("dead");self.rejects()
    def test_missing_end(self):self.t["events"].pop();self.rejects()
    def test_dead_attack_cleanup(self):self.row(14)["kind"]="warning";self.rejects()
    def test_bad_iframe(self):self.row(21)["iframe_ms"]=0;self.rejects()
    def test_wrong_epoch(self):self.row(20)["epoch"]=1;self.rejects()
    def insert(self,index,event):
        self.t["events"].insert(index,event)
        for i,r in enumerate(self.t["events"],1):r["seq"]=i
    def test_event_id_reused_other_hit(self):
        self.insert(13,{"t":510,"epoch":1,"kind":"entity","id":"e2","team":"enemy","hp":6,"iframe_ms":0})
        self.insert(14,{"t":510,"epoch":1,"kind":"hit","id":"b","target":"e2","event":"hit-b","outcome":"applied","hp_after":0})
        self.rejects()
    def test_overlap_threat_budget(self):
        self.insert(4,{"t":0,"epoch":1,"kind":"entity","id":"e2","team":"enemy","hp":6,"iframe_ms":0})
        self.insert(5,{"t":0,"epoch":1,"kind":"begin","id":"a2","owner":"e2","attack":"enemy_arc"})
        with self.assertRaisesRegex(ValueError,"threat limit"):check(self.t,self.p)
    def test_future_epoch(self):self.row(23)["epoch"]=3;self.rejects()
    def test_friendly_hp(self):self.row(7)["hp_after"]=3;self.rejects()
    def test_iframe_boundary(self):
        self.row(21)["iframe_ms"]=750
        self.row(33)["outcome"]="applied";self.row(33)["hp_after"]=6
        self.p["required_outcomes"].remove("invulnerable")
        self.assertEqual(check(self.t,self.p)["outcomes"]["applied"],4)
    def test_invalid_budget(self):self.p["threat_limit"]=0;self.rejects()
    def test_unclosed_attack(self):self.row(35)["kind"]="warning";self.rejects()
    def test_require_ue(self):
        with self.assertRaises(ValueError):check(self.t,self.p,True)

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("--self-test",action="store_true");a.add_argument("--trace",type=Path);a.add_argument("--policy",type=Path);a.add_argument("--require-ue",action="store_true");args=a.parse_args()
    if args.self_test:return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.trace or not args.policy:a.error("--trace and --policy required")
    try:r=check(json.loads(args.trace.read_text(encoding="utf-8")),json.loads(args.policy.read_text(encoding="utf-8")),args.require_ue)
    except (ValueError,TypeError,KeyError,OSError) as exc:print("FAIL:",exc,file=sys.stderr);return 1
    print(json.dumps(r,indent=2));print("PASS ledger invariants only; actual combat/visual proof separate.");return 0
if __name__=="__main__":raise SystemExit(main())
