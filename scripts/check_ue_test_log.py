"""Conservative checker of documented UE automation log markers (P69/P70).

This validates only supplied text, not its provenance, engine execution, test
assertions, or freshness. Self-tests use fabricated logs; never publish them
as UE results. Unknown formats fail closed. Use a unique log per actual run.
"""
import argparse
from collections import Counter
import re
from pathlib import Path
import sys
import unittest

START = re.compile(r"Test Started\.\s+Name=\{[^}]*\}\s+Path=\{([^}]+)\}")
END = re.compile(r"Test Completed\.\s+Result=\{([^}]+)\}\.?\s+Name=\{[^}]*\}\s+Path=\{([^}]+)\}")
EXIT = re.compile(r"\*{2,}\s*TEST COMPLETE\.\s*EXIT CODE:\s*(-?\d+)\s*\*{2,}")
GOOD = {"success", "passed"}
CRASH = re.compile(r"Fatal error:|Unhandled Exception:|Critical error:|Assertion failed:|Automation.*\b(?:timed out|timeout expired)\b", re.I)


def check_log(text, expected, process_exit):
    """Return list of reasons this session is not an acceptable test result."""
    errors = []
    if not expected or any(not isinstance(x, str) or not x.strip() or x != x.strip() for x in expected):
        errors.append("nonempty exact expected test IDs required")
    if len(set(expected)) != len(expected):
        errors.append("duplicate expected ID")
    if type(process_exit) is not int or process_exit != 0:
        errors.append(f"process exit not zero: {process_exit!r}")
    starts, ends, statuses = Counter(), Counter(), {}
    terminals = []
    for line_no, line in enumerate(text.splitlines(), 1):
        m = START.search(line)
        if m:
            test = m.group(1).strip()
            if terminals:
                errors.append(f"start after terminal at line {line_no}")
            starts[test] += 1
        elif "Test Started." in line:
            errors.append(f"unrecognized start marker at line {line_no}")
        m = END.search(line)
        if m:
            status, test = m.group(1).strip().lower(), m.group(2).strip()
            if terminals:
                errors.append(f"completion after terminal at line {line_no}")
            if starts[test] != 1 or ends[test] != 0:
                errors.append(f"out-of-order/duplicate completion: {test}")
            ends[test] += 1
            statuses[test] = status
            if status not in GOOD:
                errors.append(f"non-success test: {test} ({status})")
        elif "Test Completed." in line:
            errors.append(f"unrecognized completion marker at line {line_no}")
        m = EXIT.search(line)
        if m:
            terminals.append(int(m.group(1)))
        elif "TEST COMPLETE." in line and "EXIT CODE:" in line:
            errors.append(f"unrecognized terminal at line {line_no}")
        if CRASH.search(line):
            errors.append(f"crash/timeout marker at line {line_no}")
    if terminals != [0]:
        errors.append(f"expected exactly one zero automation terminal; got {terminals}")
    if not starts or not ends:
        errors.append("no completed test session")
    for test in sorted(set(starts) | set(ends) | set(expected)):
        if starts[test] != 1 or ends[test] != 1:
            errors.append(f"{test}: expected one start and completion, got {starts[test]}/{ends[test]}")
        if test in expected and statuses.get(test) not in GOOD:
            errors.append(f"required test not explicitly passed: {test}")
    return errors


# Fabricated examples, not UE output.
def sample(test="OwnGame.Types.Contract", status="Success"):
    return f"LogAutomationController: Test Started. Name={{Contract}} Path={{{test}}}\nLogAutomationController: Test Completed. Result={{{status}}}. Name={{Contract}} Path={{{test}}}\n"


TERMINAL = "LogAutomationController: **** TEST COMPLETE. EXIT CODE: 0 ****\n"


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.test = "OwnGame.Types.Contract"
        self.good = sample() + TERMINAL

    def valid(self, log=None, expected=None, rc=0):
        return not check_log(self.good if log is None else log, [self.test] if expected is None else expected, rc)

    def test_explicit_success(self):
        self.assertTrue(self.valid())

    def test_missing_expected(self):
        self.assertFalse(self.valid(expected=["OwnGame.Other"]))

    def test_empty_expected(self):
        self.assertFalse(self.valid(expected=[]))

    def test_duplicate_expected(self):
        self.assertFalse(self.valid(expected=[self.test, self.test]))

    def test_no_tests(self):
        self.assertFalse(self.valid(TERMINAL))

    def test_exit_not_zero(self):
        self.assertFalse(self.valid(rc=1))

    def test_failed(self):
        self.assertFalse(self.valid(sample(status="Fail") + TERMINAL))

    def test_skipped(self):
        self.assertFalse(self.valid(sample(status="Skipped") + TERMINAL))

    def test_incomplete(self):
        self.assertFalse(self.valid(sample().splitlines()[0] + "\n" + TERMINAL))

    def test_no_terminal(self):
        self.assertFalse(self.valid(sample()))

    def test_bad_terminal(self):
        self.assertFalse(self.valid(self.good.replace("EXIT CODE: 0", "EXIT CODE: 1")))

    def test_duplicate_run(self):
        self.assertFalse(self.valid(self.good + self.good))

    def test_unexpected_failure(self):
        self.assertFalse(self.valid(sample() + sample("OwnGame.Extra", "Fail") + TERMINAL))

    def test_extra_success(self):
        self.assertTrue(self.valid(sample() + sample("OwnGame.Extra") + TERMINAL))

    def test_completion_without_start(self):
        self.assertFalse(self.valid(sample().splitlines()[1] + "\n" + TERMINAL))

    def test_terminal_then_test(self):
        self.assertFalse(self.valid(TERMINAL + sample()))

    def test_crash(self):
        self.assertFalse(self.valid(self.good + "Fatal error: bad world\n"))

    def test_unknown_format(self):
        self.assertFalse(self.valid(self.good.replace("Result={Success}", "UNKNOWN")))

    def test_false_prefix_does_not_match_exact(self):
        self.assertFalse(self.valid(expected=["OwnGame.Types"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--log", type=Path)
    parser.add_argument("--expected", action="append", default=[], help="exact registered ID (repeatable)")
    parser.add_argument("--process-exit", type=int)
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReportTests)
        ok = unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
        print("Synthetic checker tests only; no actual UE run.")
        return 0 if ok else 1
    if args.log is None or args.process_exit is None or not args.expected:
        parser.error("--log, --expected (repeat for each ID), --process-exit are required")
    try:
        # UE output encoding varies; support BOMs, strict decoding (no hidden bytes).
        raw = args.log.read_bytes()
        encoding = "utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
        text = raw.decode(encoding)
    except (OSError, UnicodeError) as exc:
        print(f"FAIL: unable to read supplied log: {exc}")
        return 1
    errors = check_log(text, args.expected, args.process_exit)
    for reason in errors:
        print("FAIL:", reason)
    print("RESULT:", "FAIL" if errors else "PASS (supplied log markers ONLY; verify provenance, actual assertions and native report)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
