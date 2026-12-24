"""Synthetic neutral shooter design validator and reference invariants.

No UE runtime, no original-game values, no proof of actual playability.
Requires only Python standard library. The fixture numbers are fabricated.
"""
import argparse
from collections import defaultdict, deque
from copy import deepcopy
from dataclasses import dataclass, field
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples/neutral-shooter-stage.json"


class ContractError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ContractError(message)


def finite(value, label, low=0, strict=False):
    require(type(value) in (int, float) and math.isfinite(value), f"{label}: not finite numeric")
    require(value > low if strict else value >= low, f"{label}: out of range")
    return value


def positive_int(value, label):
    require(type(value) is int and value > 0, f"{label}: positive integer required")
    return value


def token(value, label):
    require(isinstance(value, str) and bool(value.strip()) and value == value.strip(), f"{label}: invalid ID")
    return value


def tokens(values, label):
    require(isinstance(values, list), f"{label}: expected list")
    result = [token(x, label) for x in values]
    require(len(set(result)) == len(result), f"{label}: duplicate")
    return set(result)


def reach(start, graph, forbidden=None):
    if start == forbidden:
        return set()
    seen, todo = {start}, deque([start])
    while todo:
        for node in graph[todo.popleft()]:
            if node != forbidden and node not in seen:
                seen.add(node)
                todo.append(node)
    return seen


def validate_stage(stage):
    """Declaration check only: finite graph, geometric envelope screening,
    visibility/attack reservations. All values in this fixture are synthetic.
    """
    require(stage["schema_version"] == 1 and stage["evidence"] == "synthetic_only",
            "expected synthetic schema v1; no production-measured values")
    require(stage["units"] == "cm_s", "mixed units")
    token(stage["id"], "stage")
    base = tokens(stage["base_capabilities"], "base capability")
    optional = tokens(stage["optional_capabilities"], "optional capability")
    require({"move", "jump", "fire"} <= base and not base & optional, "invalid base/optional capability sets")
    t = stage["tuning"]
    landing = finite(t["min_landing_cm"], "landing", strict=True)
    margin = finite(t["jump_margin_cm"], "margin")
    drop = finite(t["max_drop_cm"], "drop")
    reaction = finite(t["reaction_s"], "reaction", strict=True)
    escape = finite(t["escape_cm"], "escape")
    lag = finite(t["camera_lag_cm"], "lag")
    envelope = t["rise_gap_envelope_cm"]
    require(isinstance(envelope, list) and bool(envelope), "empty rise envelope")
    prev_rise, prev_gap = -1, math.inf
    for band in envelope:
        rise = finite(band["max_rise_cm"], "rise")
        gap = finite(band["max_gap_cm"], "gap", strict=True)
        require(rise > prev_rise and gap <= prev_gap and gap >= margin,
                "envelope must be sorted, conservative and allow margin")
        prev_rise, prev_gap = rise, gap
    require(envelope[0]["max_rise_cm"] == 0, "missing flat baseline")
    w = stage["weapon"]
    token(w["id"], "weapon")
    for key in ("cooldown_s", "speed_cm_s", "ttl_s", "damage"):
        finite(w[key], key, strict=True)
    positive_int(w["max_in_flight"], "max in flight")
    require(finite(w["special_cost"], "base weapon cost") == 0,
            "base weapon must not require special energy")
    roles = stage["roles"]
    require(isinstance(roles, dict) and bool(roles), "no roles")
    for name, role in roles.items():
        token(name, "role")
        require(finite(role["telegraph_s"], "telegraph", strict=True) >= reaction,
                f"{name}: telegraph too short")
        finite(role["active_s"], "active", strict=True)
        finite(role["recovery_s"], "recovery", strict=True)
    cells, attack_ids = {}, set()
    for c in stage["cells"]:
        key = token(c["id"], "cell")
        require(key not in cells, f"duplicate cell {key}")
        require(type(c["required"]) is bool, f"{key}: required not Boolean")
        require(c["kind"] in {"start", "learn", "practice", "optional", "combine", "checkpoint", "boss", "goal"},
                f"{key}: invalid kind")
        tokens(c["teaches"], f"{key} teaches")
        tokens(c["uses"], f"{key} uses")
        count = positive_int(c["attack_budget"], "attack budget")
        events = []
        for a in c["attacks"]:
            aid = token(a["id"], "attack")
            require(aid not in attack_ids, f"duplicate attack {aid}")
            attack_ids.add(aid)
            require(a["role"] in roles, f"{aid}: unknown role")
            start = finite(a["start_s"], "attack start")
            speed = finite(a["relative_speed_cm_s"], "relative speed")
            preview = finite(a["preview_cm"], "preview")
            require(preview >= speed * reaction + escape + lag,
                    f"{aid}: declared preview below budget")
            role = roles[a["role"]]
            end = start + role["telegraph_s"] + role["active_s"]
            require(math.isfinite(end), f"{aid}: nonfinite interval")
            events.extend([(start, 1), (end, -1)])
        slots = 0
        # Half-open intervals: release before reserve at the same timestamp.
        for _, delta in sorted(events):
            slots += delta
            require(0 <= slots <= count, f"{key}: threat-slot budget exceeded")
        require(slots == 0, f"{key}: unclosed slot")
        cells[key] = c
    require(1 <= len(cells) <= 128, "synthetic cell count outside bounds")
    start, goal = stage["start"], stage["goal"]
    require(start in cells and cells[start]["kind"] == "start", "invalid start")
    require(goal in cells and cells[goal]["kind"] == "goal", "invalid goal")
    require(start != goal and cells[start]["required"] and cells[goal]["required"], "invalid endpoints")
    required = {key for key, c in cells.items() if c["required"]}
    graph, all_graph = defaultdict(list), defaultdict(list)
    edge_ids = set()
    for e in stage["edges"]:
        src, dst = e["from"], e["to"]
        require(src in cells and dst in cells and src != dst and src != goal, "invalid edge")
        require((src, dst) not in edge_ids, "duplicate edge")
        edge_ids.add((src, dst))
        needs = tokens(e["requires"], "edge capability")
        require(needs <= base | optional, "unknown capability")
        gap = finite(e["gap_cm"], "edge gap")
        rise = finite(e["rise_cm"], "edge rise", low=-drop)
        width = finite(e["landing_cm"], "edge landing", strict=True)
        # Negative rises conservatively use flat envelope, with explicit drop bound.
        max_gap = next((b["max_gap_cm"] for b in envelope if rise <= b["max_rise_cm"]), None)
        require(max_gap is not None and gap + margin <= max_gap, "edge outside declared jump envelope")
        require(width >= landing, "landing too narrow")
        if gap > 0 and not needs & {"jump"}:
            # Positive drop edge can be a declared fall instead of a jump.
            require(rise < 0, "horizontal gap without jump contract")
        all_graph[src].append(dst)
        if needs <= base:
            graph[src].append(dst)
    base_seen = reach(start, graph)
    require(goal in base_seen and required <= base_seen, "base route cannot reach required cell/goal")
    for key in required - {start, goal}:
        require(goal not in reach(start, graph, key) and goal not in reach(start, all_graph, key),
                f"required cell can be bypassed: {key}")
    for key in base_seen:
        require(goal in reach(key, graph), f"base reachable trap: {key}")
    all_seen = reach(start, all_graph)
    require(all_seen == set(cells), "unreachable declared cell")
    for key in all_seen:
        require(goal in reach(key, all_graph), f"full capability trap: {key}")
    # Instruction order on all declared paths. This conservatively includes
    # optional edges irrespective of when optional capabilities become available.
    # This is not a full progression state-space simulation.
    taught = set().union(*(set(c["teaches"]) for c in cells.values()))
    require(len(taught) <= 12, "too many concepts for synthetic instruction check")
    todo, seen = deque([(start, frozenset())]), set()
    while todo:
        node, known = todo.popleft()
        if (node, known) in seen:
            continue
        seen.add((node, known))
        c = cells[node]
        require(set(c["uses"]) <= known, f"{node}: concept used before teaching")
        next_known = known | frozenset(c["teaches"])
        todo.extend((dst, next_known) for dst in all_graph[node])
    arena = stage["arena"]
    require(arena["cell"] in cells and cells[arena["cell"]]["kind"] == "boss" and arena["cell"] in required,
            "invalid required boss")
    require(arena["checkpoint"] in cells and cells[arena["checkpoint"]]["kind"] == "checkpoint",
            "invalid checkpoint")
    require(arena["cell"] not in reach(start, all_graph, arena["checkpoint"]),
            "boss can be reached without checkpoint")
    require(bool(tokens(arena["clear_enemies"], "arena enemy")), "empty clear condition")
    token(arena["reward_id"], "reward")
    require(arena["restart_policy"] == "invalidate_epoch", "unsafe restart policy")
    return {"cells": len(cells), "edges": len(edge_ids), "attack_declarations": len(attack_ids)}


@dataclass
class FireGate:
    """Reference no-catch-up rate limiter. Only simulation-time inputs."""
    cooldown: float
    limit: int
    epoch: int = 0
    ready_at: float = 0
    last_time: float = 0
    serial: int = 0
    active: set = field(default_factory=set)

    def __post_init__(self):
        finite(self.cooldown, "cooldown", strict=True)
        positive_int(self.limit, "limit")

    def fire(self, now, epoch):
        if epoch != self.epoch:
            return None
        finite(now, "time")
        require(now + 1e-9 >= self.last_time, "time reversal")
        self.last_time = now
        if now + 1e-9 < self.ready_at or len(self.active) >= self.limit:
            return None
        self.serial += 1
        key = (self.epoch, self.serial)
        self.active.add(key)
        self.ready_at = now + self.cooldown
        return key

    def retire(self, key):
        self.active.discard(key)

    def reset(self):
        self.epoch += 1
        self.active.clear()
        self.ready_at = self.last_time = 0


def swept_interval_hits(start, end, lower, upper):
    """Only point vs 1D static segment. Not an UE sweep or moving-target test."""
    require(all(type(v) in (int, float) and math.isfinite(v) for v in (start, end, lower, upper)),
            "nonfinite sweep")
    require(lower <= upper, "invalid interval")
    return max(min(start, end), lower) <= min(max(start, end), upper)


@dataclass
class Trial:
    epoch: int = 0
    health: float = 20
    hit_ids: set = field(default_factory=set)
    reward_ids: set = field(default_factory=set)
    defeated: set = field(default_factory=set)
    expected: frozenset = frozenset({"neutral_target"})
    expected_reward: str = "reward"
    hurt_entity: str = "target"

    def hit(self, epoch, event, target, amount, invulnerable=False, friendly=False):
        if epoch != self.epoch or self.health <= 0 or friendly or target != self.hurt_entity:
            return False
        finite(amount, "damage", strict=True)
        key = (token(event, "damage event"), token(target, "target"))
        if key in self.hit_ids:
            return False
        self.hit_ids.add(key)
        # This model consumes an event blocked by invulnerability; do not
        # reapply the same event when invulnerability expires.
        if invulnerable:
            return False
        self.health = max(0, self.health - amount)
        return True

    def defeat(self, epoch, entity):
        if epoch == self.epoch and entity in self.expected:
            self.defeated.add(entity)

    def claim(self, epoch, reward):
        token(reward, "reward event")
        if (epoch != self.epoch or reward != self.expected_reward
                or not self.expected <= self.defeated or reward in self.reward_ids):
            return False
        self.reward_ids.add(reward)
        return True

    def reset(self):
        self.epoch += 1
        self.hit_ids.clear()
        self.defeated.clear()
        self.health = 20
        # Persistent rewards intentionally retained.


class ShooterTests(unittest.TestCase):
    def setUp(self):
        self.stage = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def reject(self, mutate):
        s = deepcopy(self.stage)
        mutate(s)
        with self.assertRaises(ContractError):
            validate_stage(s)

    def test_valid_fixture(self):
        self.assertEqual(validate_stage(self.stage), {"cells": 8, "edges": 8, "attack_declarations": 4})

    def test_unknown_capability(self):
        self.reject(lambda s: s["edges"][0]["requires"].append("unknown"))

    def test_too_far(self):
        self.reject(lambda s: s["edges"][4].update(gap_cm=300))

    def test_combined_rise_gap(self):
        self.reject(lambda s: s["edges"][4].update(gap_cm=180, rise_cm=100))

    def test_landing_too_small(self):
        self.reject(lambda s: s["edges"][1].update(landing_cm=30))

    def test_drop_bound(self):
        self.reject(lambda s: s["edges"][3].update(rise_cm=-1000))

    def test_preview_budget(self):
        self.reject(lambda s: s["cells"][2]["attacks"][0].update(preview_cm=20))

    def test_short_telegraph(self):
        self.reject(lambda s: s["roles"]["pressure"].update(telegraph_s=0.1))

    def test_attack_limit(self):
        self.reject(lambda s: s["cells"][4].update(attack_budget=1))

    def test_resource_gate(self):
        self.reject(lambda s: s["edges"][-1].update(requires=["short_reach_modifier"]))
        self.reject(lambda s: s["weapon"].update(special_cost=1))

    def test_unlearned_concept(self):
        self.reject(lambda s: s["cells"][2].update(teaches=[]))

    def test_optional_one_way_trap(self):
        self.reject(lambda s: s["edges"].pop(3))

    def test_required_bypass(self):
        self.reject(lambda s: s["edges"].append(
            {"from": "combination", "to": "arena", "gap_cm": 0, "rise_cm": 0,
             "landing_cm": 200, "requires": []}))

    def test_duplicate_attack(self):
        self.reject(lambda s: s["cells"][4]["attacks"][0].update(id="pressure_single"))

    def test_duplicate_cell(self):
        self.reject(lambda s: s["cells"].append(deepcopy(s["cells"][0])))

    def test_nonfinite(self):
        self.reject(lambda s: s["weapon"].update(ttl_s=math.nan))

    def test_fire_rate(self):
        counts = []
        for fps in (30, 60, 120):
            g = FireGate(0.2, 1)
            n = 0
            for i in range(fps):  # exact synthetic seconds, divisibility intentional
                shot = g.fire(i / fps, 0)
                if shot is not None:
                    n += 1
                    g.retire(shot)
            counts.append(n)
        self.assertEqual(counts, [5, 5, 5])

    def test_fire_limit_hitch(self):
        g = FireGate(0.2, 1)
        first = g.fire(0, 0)
        self.assertIsNone(g.fire(10, 0))
        g.retire(first)
        self.assertIsNotNone(g.fire(10, 0))
        self.assertIsNone(g.fire(10, 0))  # no accumulated burst

    def test_fire_epoch(self):
        g = FireGate(0.2, 1)
        old = g.fire(0, 0)
        g.reset()
        new = g.fire(0, 1)
        self.assertNotEqual(old, new)
        self.assertIsNone(g.fire(10, 0))
        g.retire(old)
        self.assertIn(new, g.active)

    def test_sweep_both_directions(self):
        self.assertTrue(swept_interval_hits(0, 10, 4, 4.1))
        self.assertTrue(swept_interval_hits(10, 0, 4, 4.1))
        self.assertFalse(swept_interval_hits(0, 3.9, 4, 4.1))

    def test_damage_duplicate_and_death(self):
        t = Trial()
        self.assertTrue(t.hit(0, "A", "target", 10))
        self.assertFalse(t.hit(0, "A", "target", 10))
        self.assertTrue(t.hit(0, "B", "target", 100))
        self.assertEqual(t.health, 0)
        self.assertFalse(t.hit(0, "C", "target", 2))

    def test_iframe_consumes_event(self):
        t = Trial()
        self.assertFalse(t.hit(0, "A", "target", 10, invulnerable=True))
        self.assertFalse(t.hit(0, "A", "target", 10))
        self.assertFalse(t.hit(0, "B", "target", 5, friendly=True))
        self.assertFalse(t.hit(0, "wrong", "unknown_target", 5))
        self.assertEqual(t.health, 20)

    def test_reward_epoch(self):
        t = Trial()
        self.assertFalse(t.claim(0, "reward"))
        t.defeat(0, "wrong_target")
        self.assertFalse(t.claim(0, "reward"))
        t.defeat(0, "neutral_target")
        self.assertFalse(t.claim(0, "unrelated_reward"))
        self.assertTrue(t.claim(0, "reward"))
        self.assertFalse(t.claim(0, "reward"))
        t.reset()
        t.defeat(0, "neutral_target")
        self.assertFalse(t.claim(1, "reward"))
        t.defeat(1, "neutral_target")
        self.assertFalse(t.claim(1, "reward"))  # persistent exactly once
        self.assertFalse(t.hit(0, "late_callback", "target", 100))
        self.assertEqual(t.health, 20)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--stage", type=Path)
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=["check_shooter_contract"], verbosity=2)
    else:
        try:
            result = validate_stage(json.loads(args.stage.read_text(encoding="utf-8")))
        except (ContractError, KeyError, TypeError, OSError, json.JSONDecodeError) as err:
            parser.exit(1, f"FAIL synthetic declaration: {err}\n")
        print("PASS synthetic declaration:", result)
        print("Not a UE asset, actual geometry, engine build or playtest.")
