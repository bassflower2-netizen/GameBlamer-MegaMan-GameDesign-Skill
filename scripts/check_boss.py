"""Finite boss decision model. One response per observable cue, all outcomes."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys
import unittest

SAMPLE = Path(__file__).resolve().parents[1]/"examples/neutral-boss.json"


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def label(s):
    return isinstance(s,str) and bool(s.strip()) and s == s.strip()


def unique(seq):
    return isinstance(seq,list) and seq and all(map(label,seq)) and len(seq)==len(set(seq))


def solve(d):
    need(isinstance(d,dict) and type(d.get("schema")) is int and d["schema"]==1,"schema")
    states=d.get("states")
    need(isinstance(states,dict) and states and all(map(label,states)) and "WIN" not in states,"states")
    need(unique(d.get("start")) and set(d["start"])<=states.keys(),"start")
    graph={}
    for s,variants in states.items():
        need(isinstance(variants,list) and variants,s+" attacks")
        groups=defaultdict(list)
        attacks=set()
        for v in variants:
            need(isinstance(v,dict) and label(v.get("attack")) and label(v.get("cue")),s+" labels")
            need(v["attack"] not in attacks,s+" duplicate attack")
            attacks.add(v["attack"])
            replies=v.get("replies")
            need(isinstance(replies,dict) and all(map(label,replies)),s+" replies")
            for dest in replies.values():
                need(unique(dest) and set(dest)<=states.keys()|{"WIN"},s+" invalid outcomes")
            groups[v["cue"]].append(replies)
        graph[s]={}
        for cue,variants_for_cue in groups.items():
            shared=set.intersection(*(set(v) for v in variants_for_cue))
            graph[s][cue]={a:set().union(*(v[a] for v in variants_for_cue)) for a in sorted(shared)}
    ranks={"WIN":0}
    policy={}
    while True:
        additions={}
        for s,groups in graph.items():
            if s in ranks:
                continue
            choices={}
            for cue,actions in groups.items():
                usable=[(max(ranks[x] for x in dest),a) for a,dest in actions.items() if dest<=ranks.keys()]
                if not usable:
                    break
                choices[cue]=min(usable)
            else:
                additions[s]=1+max(cost for cost,_ in choices.values())
                policy[s]={cue:a for cue,(_,a) in choices.items()}
        if not additions:
            break
        ranks.update(additions)
    blocked={}
    for s,groups in graph.items():
        if s in ranks:
            continue
        blocked[s]={cue:{a:sorted(dest-ranks.keys()) for a,dest in actions.items()}
                    for cue,actions in groups.items() if not any(dest<=ranks.keys() for dest in actions.values())}
    return {"start_guaranteed":all(s in ranks for s in d["start"]),
            "worst_decisions":ranks,"one_policy":policy,"unresolved":blocked,
            "limit":"Finite authored graph only. No timing, UE reachability or human performance verified."}


class Tests(unittest.TestCase):
    def setUp(self):
        self.d=json.loads(SAMPLE.read_text())
        self.g=self.d["states"]
    def result(self): return solve(self.d)
    def invalid(self): self.assertRaises(ValueError,self.result)
    def test_baseline(self):
        self.assertEqual(self.result()["worst_decisions"]["entry"],5)
    def test_shared(self):
        self.assertEqual(self.result()["one_policy"]["entry"]["stripe"],"leave-stripe")
    def test_hidden_branch(self):
        self.g["entry"][1]["replies"]={"duck":["open"]}
        self.assertEqual(self.result()["unresolved"]["entry"]["stripe"],{})
    def test_new_cue(self):
        self.g["entry"][1].update(cue="arrow",replies={"duck":["open"]})
        self.assertTrue(self.result()["start_guaranteed"])
    def test_loop(self):
        self.g["edge"][0]["replies"]={"wait":["edge"]}
        self.assertFalse(self.result()["start_guaranteed"])
    def test_possible_trap(self):
        self.g["open"][0]["replies"]["fire-base"].append("open")
        self.assertFalse(self.result()["start_guaranteed"])
    def test_one_unanswerable_attack(self):
        self.g["entry"][2]["replies"]={}
        self.assertFalse(self.result()["start_guaranteed"])
    def test_unrelated_state(self):
        self.g["optional"]=[{"attack":"other","cue":"other","replies":{}}]
        self.assertTrue(self.result()["start_guaranteed"])
        self.assertIn("optional",self.result()["unresolved"])
    def test_no_outcome(self):
        self.g["edge"][0]["replies"]["wait"]=[]
        self.invalid()
    def test_unknown(self):
        self.g["edge"][0]["replies"]["wait"]=["ERROR"]
        self.invalid()
    def test_reserved(self):
        self.g["WIN"]=self.g["open"]
        self.invalid()
    def test_duplicate(self):
        self.g["entry"].append(self.g["entry"][0])
        self.invalid()
    def test_empty(self):
        self.d["start"]=[]
        self.invalid()
    def test_unlisted_start(self):
        self.d["start"]=["missing"]
        self.invalid()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--boss",type=Path)
    args=parser.parse_args()
    if args.self_test:
        return int(not unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful())
    if not args.boss: parser.error("--boss required")
    try:
        result=solve(json.loads(args.boss.read_text(encoding="utf-8")))
        print(json.dumps(result,indent=2))
        return 0 if result["start_guaranteed"] else 1
    except (ValueError,OSError) as exc:
        print(exc,file=sys.stderr)
        return 2


if __name__=="__main__":
    sys.exit(main())
