"""Check a finite, synthetic or project-owned progression state graph.

JSON object: start (list of state IDs), goals (list of IDs), edges
(object mapping every declared state ID to a list of reachable IDs).
Include explicit resource/inventory states and reset edges. The graph
does not model physics, fairness or player skill. No original game data.
"""
import argparse
import json
from pathlib import Path
from collections import defaultdict, deque

def validate(data):
    edges, starts, goals = data["edges"], data["start"], data["goals"]
    if not isinstance(edges, dict) or not edges:
        raise ValueError("edges must be a non-empty object")
    if any(not isinstance(k, str) or not k for k in edges):
        raise ValueError("state IDs must be nonempty strings")
    nodes = set(edges)
    for seq in [starts, goals, *edges.values()]:
        if not isinstance(seq, list) or any(not isinstance(x, str) for x in seq):
            raise ValueError("state lists must contain strings")
        if not set(seq) <= nodes:
            raise ValueError("unknown state ID")
    if not starts or not goals:
        raise ValueError("at least one start and goal required")
    reverse = defaultdict(list)
    for node, targets in edges.items():
        for target in targets:
            reverse[target].append(node)

    def visit(seed, graph, terminal=None):
        seen, queue = set(seed), deque(seed)
        while queue:
            node = queue.popleft()
            if terminal and node in terminal:
                continue
            for other in graph.get(node, []):
                if other not in seen:
                    seen.add(other)
                    queue.append(other)
        return seen

    reachable = visit(starts, edges, set(goals))
    can_finish = visit(goals, reverse)
    traps = reachable - can_finish
    return {"ok": not traps, "reachable": sorted(reachable), "traps": sorted(traps),
            "unreachable_goals": sorted(set(goals) - reachable),
            "unreachable_states": sorted(nodes - reachable)}

def self_test():
    cases = [
        ("open routes", {"start":["a","b"],"goals":["done"],"edges":{"a":["done"],"b":["done"],"done":[]}}, True, []),
        ("depleted resource trap", {"start":["start"],"goals":["done"],"edges":{"start":["done","empty"],"empty":[],"done":[]}}, False, ["empty"]),
        ("recovery from resource depletion", {"start":["start"],"goals":["done"],"edges":{"start":["done","empty"],"empty":["start"],"done":[]}}, True, []),
        ("closed nonwinning cycle", {"start":["start"],"goals":["done"],"edges":{"start":["done","x"],"x":["y"],"y":["x"],"done":[]}}, False, ["x","y"]),
        ("terminal goal", {"start":["start"],"goals":["done"],"edges":{"start":["done"],"done":["unused"],"unused":[]}}, True, []),
        ("missing optional state route", {"start":["start"],"goals":["done"],"edges":{"start":["done"],"unused":[],"done":[]}}, True, []),
        ("unreachable goal", {"start":["start"],"goals":["done"],"edges":{"start":["start"],"done":[]}}, False, ["start"]),
    ]
    for name, data, ok, traps in cases:
        result = validate(data)
        assert result["ok"] == ok and result["traps"] == traps, (name,result)
        print("PASS", name)
    try:
        validate({"start":["wrong"],"goals":["done"],"edges":{"done":[]}})
    except ValueError:
        print("PASS malformed state rejected")
    else:
        raise AssertionError("unknown state accepted")
    print("Synthetic graph tests only; no actual game played.")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    p.add_argument("graph", nargs="?", type=Path)
    args = p.parse_args()
    if args.self_test:
        self_test()
    elif args.graph:
        result = validate(json.loads(args.graph.read_text(encoding="utf-8")))
        print(json.dumps(result, indent=2))
        raise SystemExit(0 if result["ok"] else 1)
    else:
        p.error("provide a JSON graph or --self-test")
