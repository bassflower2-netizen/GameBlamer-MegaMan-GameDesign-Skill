"""Synthetic reference checks for a 1D horizontal camera contract.

This is NOT Unreal code, not original game physics, and not a playtest.
All units and parameters are invented for proving model invariants.
"""
from dataclasses import dataclass
import argparse
import math
import unittest


def clamp(value, lower, upper):
    if lower > upper:
        raise ValueError("infeasible interval")
    return min(max(value, lower), upper)


@dataclass(frozen=True)
class Config:
    width: float = 100.0
    margin: float = 10.0
    zone: float = 8.0
    lookahead: float = 15.0
    direction_hold: float = 0.15
    tau: float = 0.18
    start: float = 0.0
    end: float = 1000.0
    activation: float = 90.0
    deactivation: float = 130.0

    def __post_init__(self):
        if not all(math.isfinite(v) for v in vars(self).values()):
            raise ValueError("nonfinite tuning")
        if not 0 < self.margin < self.width / 2:
            raise ValueError("invalid view margin")
        if not 0 <= self.zone <= self.width / 2 - self.margin:
            raise ValueError("invalid deadzone")
        if min(self.lookahead, self.direction_hold, self.tau) < 0:
            raise ValueError("negative timing/offset")
        if self.end - self.start < self.width:
            raise ValueError("narrow area requires explicit alternate policy")
        if not 0 < self.activation < self.deactivation:
            raise ValueError("invalid activation hysteresis")

    def interval(self, player):
        half = self.width / 2
        safe = half - self.margin
        lo = max(self.start + half, player - safe)
        hi = min(self.end - half, player + safe)
        if lo > hi:
            raise ValueError("level bounds and player margin conflict")
        return lo, hi


class Camera:
    def __init__(self, cfg, player):
        self.cfg = cfg
        self.reset(player)

    def reset(self, player):
        self.center = clamp(player, *self.cfg.interval(player))
        self.direction = 0
        self.pending = 0
        self.pending_time = 0.0

    def step(self, player, signed_input, dt):
        c = self.cfg
        if not math.isfinite(dt) or dt < 0:
            raise ValueError("invalid dt")
        sign = (signed_input > 0) - (signed_input < 0)
        if sign != self.pending:
            self.pending = sign
            self.pending_time = 0.0
        self.pending_time += dt
        if self.pending_time + 1e-12 >= c.direction_hold:
            self.direction = self.pending
        desired = player + c.lookahead * self.direction
        offset = desired - self.center
        target = self.center + math.copysign(max(0.0, abs(offset) - c.zone), offset)
        target = clamp(target, *c.interval(player))
        alpha = 1.0 if c.tau == 0 else -math.expm1(-dt / c.tau)
        self.center = clamp(self.center + alpha * (target - self.center), *c.interval(player))
        return self.center


def active_next(distance, active, config, defeated=False):
    """Distinguish inactive/active and a persistent defeated flag.
    Loading and attacks additionally need real project-specific policies.
    """
    if not math.isfinite(distance) or distance < 0:
        raise ValueError("invalid distance")
    if defeated:
        return False
    return distance <= (config.deactivation if active else config.activation)


def required_preview(relative_speed, reaction_time, dodge_distance, measured_lag_distance):
    terms = [relative_speed, reaction_time, dodge_distance, measured_lag_distance]
    if not all(math.isfinite(x) and x >= 0 for x in terms):
        raise ValueError("invalid preview terms")
    return relative_speed * reaction_time + dodge_distance + measured_lag_distance


class TestContract(unittest.TestCase):
    def setUp(self):
        self.cfg = Config()

    def test_illegal_bounds(self):
        with self.assertRaises(ValueError):
            Config(start=0, end=50)
        with self.assertRaises(ValueError):
            Config(activation=130, deactivation=90)
        with self.assertRaises(ValueError):
            Config(margin=0)
        with self.assertRaises(ValueError):
            Config(tau=float("nan"))

    def test_stationary_and_deadzone(self):
        cam = Camera(self.cfg, 200)
        for pos in (203, 198, 207, 200):
            self.assertAlmostEqual(cam.step(pos, 0, 0.1), 200)

    def test_direction_hold(self):
        cam = Camera(self.cfg, 200)
        for _ in range(10):
            cam.step(200, 1, 0.02)
        self.assertEqual(cam.direction, 1)
        for _ in range(4):
            cam.step(200, -1, 0.02)
        self.assertEqual(cam.direction, 1)
        for _ in range(5):
            cam.step(200, -1, 0.02)
        self.assertEqual(cam.direction, -1)

    def test_view_safety_bidirectional_and_hitch(self):
        cam = Camera(self.cfg, 100)
        for p in list(range(100, 981, 10)) + list(range(980, 19, -10)):
            x = cam.step(p, 1 if p < 500 else -1, 1.0)
            lo, hi = self.cfg.interval(p)
            self.assertLessEqual(lo, x)
            self.assertLessEqual(x, hi)

    def test_impossible_margin_detected(self):
        cam = Camera(self.cfg, 100)
        with self.assertRaises(ValueError):
            cam.step(0, -1, .016)

    def test_teleport_reset(self):
        cam = Camera(self.cfg, 200)
        cam.step(400, 1, 0.2)
        cam.reset(800)
        self.assertEqual((cam.center, cam.direction, cam.pending_time), (800, 0, 0))

    def test_smoothing_rate_consistency(self):
        # Constant target, no player motion or lookahead. Target difference
        # and tolerance synthetic; real moving-target traces need engine tests.
        c = Config(zone=0, lookahead=0, direction_hold=0)
        results = []
        for fps in (30, 60, 120):
            cam = Camera(c, 200)
            for _ in range(fps):
                cam.step(220, 0, 1 / fps)
            results.append(cam.center)
        self.assertLess(max(results) - min(results), 1e-8)

    def test_invalid_delta(self):
        cam = Camera(self.cfg, 200)
        with self.assertRaises(ValueError):
            cam.step(200, 0, -1)

    def test_activation_hysteresis(self):
        state = False
        for distance, expected in [(100, False), (89, True), (91, True), (129, True),
                                   (131, False), (110, False), (89, True)]:
            state = active_next(distance, state, self.cfg)
            self.assertEqual(state, expected)

    def test_defeated_persistence(self):
        self.assertFalse(active_next(0, True, self.cfg, defeated=True))
        self.assertFalse(active_next(0, False, self.cfg, defeated=True))

    def test_preview_budget(self):
        self.assertEqual(required_preview(20, 0.5, 5, 3), 18)
        self.assertGreater(required_preview(30, 0.5, 5, 3), 18)
        with self.assertRaises(ValueError):
            required_preview(20, -1, 5, 3)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.parse_args()
    unittest.main(argv=["check_camera_contract"], verbosity=2)
