"""Conservative package of local evidence references. Does not authenticate runs."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
import tempfile
import unittest

# Fixed minimum evidence slots for the vertical slice; detailed linked protocols
# still apply. The manifest cannot remove slots or change their expected types.
GATES = {
    "G0": {"engine-preflight": "log", "project-identity": "report"},
    "G1": {"motion-runtime": "report", "camera-runtime": "report", "movement-playtest": "video"},
    "G2": {"combat-runtime": "report", "combat-playtest": "video"},
    "G3": {"stage-layout": "report", "stage-flow": "video", "checkpoint-save": "report", "boss-reward": "report"},
    "G4": {"visual-gameplay": "video", "visual-hud": "image", "visual-review": "manual_review"},
    "G5": {"build-log": "log", "cook-log": "log", "automation-log": "log",
           "automation-review": "report", "package-identity": "report", "launch-log": "log",
           "hardware-profile": "report", "packaged-playtest": "manual_review"},
}
SHA = re.compile(r"[0-9a-f]{64}")
COMMIT = re.compile(r"[0-9a-f]{40}")
STATUSES = {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}
SUFFIXES = {"log": {".log", ".txt"}, "report": {".json", ".txt", ".md"},
            "video": {".mp4", ".webm", ".mkv"}, "image": {".png", ".jpg", ".jpeg", ".webp"},
            "manual_review": {".md", ".txt", ".json"}}


def digest(path):
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            size += len(chunk)
            h.update(chunk)
    return size, h.hexdigest()


def nonempty(x):
    return isinstance(x, str) and bool(x.strip()) and x == x.strip()


def resolve_file(root, value):
    if not nonempty(value) or "\\" in value or ":" in value or "\x00" in value:
        raise ValueError("use a relative forward-slash path")
    pp = PurePosixPath(value)
    if pp.is_absolute() or any(p in {"", ".", ".."} for p in value.split("/")):
        raise ValueError("noncanonical or escaping path")
    p = root.joinpath(*pp.parts)
    # Reject symlinks, including symlinked intermediate directories.
    probe = root
    for part in pp.parts:
        probe = probe / part
        if probe.is_symlink():
            raise ValueError("symlink not accepted")
    p = p.resolve(strict=True)
    if not p.is_relative_to(root) or not p.is_file():
        raise ValueError("not a regular contained file")
    return p


def check_manifest(data, root, release=False, expected_commit=None, expected_build=None):
    errors = []
    summary = {"mode": "release" if release else "inventory", "gate_status": {}}
    if not isinstance(data, dict):
        return ["manifest must be an object"], summary
    if type(data.get("schema")) is not int or data["schema"] != 1:
        errors.append("schema must equal integer 1")
    src = data.get("source")
    if src not in ("synthetic_fixture", "declared_local_capture"):
        errors.append("invalid source")
    if release and src != "declared_local_capture":
        errors.append("release requires declared local capture, never synthetic fixture")
    commit = data.get("project_commit")
    if not isinstance(commit, str) or not COMMIT.fullmatch(commit):
        errors.append("full 40-character project commit required")
    if expected_commit is not None and commit != expected_commit:
        errors.append("project commit differs from independently supplied expectation")
    if expected_build is not None and data.get("build_id") != expected_build:
        errors.append("build ID differs from independently supplied expectation")
    if release and (not expected_commit or not expected_build):
        errors.append("release requires independent --expected-commit and --expected-build")
    for field in ("project_id", "engine_version", "build_id", "run_id",
                  "platform", "map_id", "settings_id", "hardware_id"):
        if not nonempty(data.get(field)):
            errors.append(f"missing/invalid {field}")
    if release and not re.fullmatch(r"5\.9(?:\.\d+)?(?:[-+].+)?", str(data.get("engine_version", ""))):
        errors.append("release target is UE 5.9; mismatched engine version")
    rows = data.get("evidence")
    if not isinstance(rows, list):
        return errors + ["evidence must be a list"], summary
    expected = {key: (gate, kind) for gate, slots in GATES.items() for key, kind in slots.items()}
    seen = {}
    paths, hashes = set(), set()
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"row {i}: not an object")
            continue
        key = row.get("id")
        if not isinstance(key, str) or key not in expected:
            errors.append(f"row {i}: unknown evidence slot")
            continue
        if key in seen:
            errors.append(f"{key}: duplicate slot")
            continue
        gate, kind = expected[key]
        status = row.get("status")
        if not isinstance(status, str) or status not in STATUSES:
            errors.append(f"{key}: invalid status")
            status = "INVALID"
        seen[key] = status
        if row.get("gate") != gate or row.get("kind") != kind:
            errors.append(f"{key}: incorrect gate/type")
        if not nonempty(row.get("observation")):
            errors.append(f"{key}: observation required")
        if status != "PASS":
            if release:
                errors.append(f"{key}: not passed ({status})")
            if status in {"NOT_RUN", "BLOCKED"} and not any(k in row for k in ("path", "bytes", "sha256")):
                continue
        if row.get("run_id") != data.get("run_id") or row.get("build_id") != data.get("build_id"):
            errors.append(f"{key}: different declared run/build")
        if kind == "manual_review" and not nonempty(row.get("reviewer")):
            errors.append(f"{key}: manual reviewer must be identified")
        if type(row.get("bytes")) is not int or row["bytes"] <= 0:
            errors.append(f"{key}: positive integer bytes required")
        sh = row.get("sha256")
        if not isinstance(sh, str) or not SHA.fullmatch(sh):
            errors.append(f"{key}: invalid SHA256")
        try:
            path = resolve_file(root, row.get("path"))
            if path.suffix.lower() not in SUFFIXES[kind]:
                errors.append(f"{key}: incompatible file extension")
            if path in paths:
                errors.append(f"{key}: same file reused for another evidence slot")
            paths.add(path)
            size, actual = digest(path)
            if actual in hashes:
                errors.append(f"{key}: identical file content reused")
            hashes.add(actual)
            if size != row.get("bytes") or actual != sh:
                errors.append(f"{key}: bytes/hash mismatch")
        except (ValueError, OSError, RuntimeError) as exc:
            errors.append(f"{key}: file check failed: {exc}")
    for key in expected.keys() - seen.keys():
        errors.append(f"{key}: missing slot; declare NOT_RUN/BLOCKED explicitly")
    for gate, slots in GATES.items():
        summary["gate_status"][gate] = {key: seen.get(key, "MISSING") for key in slots}
    summary["declared_pass_slots"] = sum(s == "PASS" for s in seen.values())
    summary["expected_slots"] = len(expected)
    summary["file_checks"] = len(paths)
    if errors:
        summary["result"] = "REJECTED"
    elif release:
        summary["result"] = "DECLARED_EVIDENCE_INTEGRITY_OK"
    else:
        summary["result"] = "INVENTORY_INTEGRITY_OK"
    return errors, summary


def make_fixture(root, complete=False):
    """Fabricated evidence used ONLY for exercising code, never engine evidence."""
    data = {"schema": 1, "source": "synthetic_fixture", "project_commit": "a" * 40,
            "project_id": "neutral-fictional-prototype", "engine_version": "5.9.0",
            "build_id": "synthetic-build", "run_id": "synthetic-run", "platform": "test",
            "map_id": "synthetic-map", "settings_id": "synthetic-settings",
            "hardware_id": "synthetic-hardware", "evidence": []}
    for gate, slots in GATES.items():
        for key, kind in slots.items():
            row = {"id": key, "gate": gate, "kind": kind, "status": "NOT_RUN",
                   "observation": "Synthetic example only; no engine run."}
            if complete:
                file = root / (key + sorted(SUFFIXES[kind])[0])
                # Even pretend image/video fixtures are deliberately only text.
                file.write_bytes(f"Fabricated unit test: {key}".encode())
                n, h = digest(file)
                row.update(status="PASS", path=file.name, bytes=n, sha256=h,
                           build_id=data["build_id"], run_id=data["run_id"])
                if kind == "manual_review":
                    row["reviewer"] = "Synthetic reviewer"
            data["evidence"].append(row)
    return data


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        self.data = make_fixture(self.root, True)
        self.row = self.data["evidence"][0]

    def tearDown(self):
        self.temp.cleanup()

    def check(self, release=False, commit=None, build=None):
        return check_manifest(self.data, self.root, release, commit, build)[0]

    def declared(self):
        # A self-test of a declaration; doesn't establish truth.
        self.data["source"] = "declared_local_capture"

    def test_inventory(self): self.assertFalse(self.check())
    def test_not_run_inventory(self):
        self.data = make_fixture(self.root)
        self.assertFalse(self.check())
    def test_synthetic_release(self): self.assertTrue(self.check(True, "a"*40, "synthetic-build"))
    def test_declared_integrity(self):
        self.declared()
        self.assertFalse(self.check(True, "a"*40, "synthetic-build"))
    def test_missing_independent_identity(self):
        self.declared()
        self.assertTrue(self.check(True))
    def test_wrong_commit(self):
        self.declared()
        self.assertTrue(self.check(True, "b"*40, "synthetic-build"))
    def test_wrong_build(self):
        self.declared()
        self.assertTrue(self.check(True, "a"*40, "different"))
    def test_no_pass(self):
        self.declared()
        self.row["status"] = "FAIL"
        self.assertTrue(self.check(True, "a"*40, "synthetic-build"))
    def test_missing_slot(self):
        self.data["evidence"].pop()
        self.assertTrue(self.check())
    def test_duplicate_slot(self):
        self.data["evidence"].append(self.row.copy())
        self.assertTrue(self.check())
    def test_wrong_kind(self):
        self.row["kind"] = "image"
        self.assertTrue(self.check())
    def test_wrong_gate(self):
        self.row["gate"] = "G5"
        self.assertTrue(self.check())
    def test_other_run(self):
        self.row["run_id"] = "old-run"
        self.assertTrue(self.check())
    def test_other_build(self):
        self.row["build_id"] = "old-build"
        self.assertTrue(self.check())
    def test_escape(self):
        self.row["path"] = "../outside.log"
        self.assertTrue(self.check())
    def test_windows_path(self):
        self.row["path"] = "C:/outside.log"
        self.assertTrue(self.check())
    def test_deleted(self):
        (self.root / self.row["path"]).unlink()
        self.assertTrue(self.check())
    def test_changed(self):
        (self.root / self.row["path"]).write_text("different")
        self.assertTrue(self.check())
    def test_empty(self):
        self.row["bytes"] = 0
        self.assertTrue(self.check())
    def test_duplicate_artifact(self):
        # Two log slots reuse same bytes.
        other = next(r for r in self.data["evidence"] if r["id"] == "build-log")
        other.update({k:self.row[k] for k in ("path", "sha256", "bytes")})
        self.assertTrue(self.check())
    def test_manual_review(self):
        next(r for r in self.data["evidence"] if r["kind"] == "manual_review").pop("reviewer")
        self.assertTrue(self.check())
    def test_symlink(self):
        link = self.root / "linked.log"
        try:
            link.symlink_to(self.root / self.row["path"])
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        self.row["path"] = link.name
        self.assertTrue(self.check())
    def test_engine_version(self):
        self.declared()
        self.data["engine_version"] = "5.8"
        self.assertTrue(self.check(True, "a"*40, "synthetic-build"))
    def test_unknown_status(self):
        self.row["status"] = []
        self.assertTrue(self.check())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--expected-commit")
    parser.add_argument("--expected-build")
    args = parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(EvidenceTests)).wasSuccessful() else 1
    if not args.manifest or not args.root:
        parser.error("--manifest and --root required")
    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("root must be a directory")
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        errors, result = check_manifest(data, root, args.release, args.expected_commit, args.expected_build)
        result["errors"] = errors
        result["limitation"] = "File integrity and declarations only; no authentication, engine run, review or gameplay proof."
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1 if errors else 0
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
