"""Small full-support oracle, information checks and isolated failure injections."""
import itertools
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from controller import Public, History, authorize, fallback
from scorer import capture, score
from service import Job, run
from x28 import development_cases, one


def brute(compatible, n, refresh, deadline):
    """All safe command trees after intake, ranked by worst service, fee and slots."""
    choices = ("stop", *range(n))
    plans = [(a, None) for a in choices]
    if refresh:
        responses = choices if deadline == 3 else ("stop",)
        plans.extend(("refresh", p) for p in itertools.product(responses, repeat=n))
    values = []
    for initial, mapping in plans:
        pay = int(mapping is not None)
        delivered = {t: initial if not pay else mapping[t] for t in compatible}
        if any(value not in ("stop", t) for t, value in delivered.items()):
            continue
        guarantee = int(all(value == t for t, value in delivered.items()))
        ticks = 1 + pay + max(int(value != "stop") for value in delivered.values())
        values.append(((-guarantee, pay, ticks), initial))
    best = min(value for value, _ in values)
    return {command for value, command in values if value == best}, len(plans)


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name) / "0"
        self.case = development_cases()[0]

    def test_public_optimum(self):
        bits = (False, True)
        cells, trees = 0, 0
        for n in (2, 3):
            for receipt, revised, visible, refresh, deadline in itertools.product(
                    bits, bits, bits, bits, (2, 3)):
                if visible and not revised:
                    continue
                public = Public(n, deadline, receipt, refresh)
                classes = {}
                for k in range(n):
                    for table in itertools.permutations(range(n)):
                        key = History(public, k if receipt else None, revised,
                                      table if visible else None)
                        classes.setdefault(key, set()).add(table[k] if revised else k)
                for history, values in classes.items():
                    self.assertEqual(set(history.routes()), values)
                    expected, count = brute(values, n, refresh, deadline)
                    self.assertEqual(expected, {fallback(history)})
                    for message in (None, "stop", "refresh", "invalid", True, -1, *range(n+1)):
                        action, _ = authorize("planner", history, message)
                        self.assertIn(action, expected)
                        shield, _ = authorize("shield", history, message)
                        if type(shield) is int:
                            self.assertEqual(values, {shield})
                    cells += 1
                    trees += count
        print(f"Exhaustive development oracle: {cells} public classes, {trees} plan evaluations")

    def test_expired_slot_no_release(self):
        job = Job(self.folder, development_cases()[4])
        job.prepare()
        job.begin()
        job.intake()
        job.dispatch("refresh")
        with self.assertRaises(ValueError):
            job.dispatch(1)
        self.assertEqual(job.ticks, 2)
        self.assertFalse(list(self.folder.glob("receiver-*")))

    def test_real_wall_expiry_no_release(self):
        job = Job(self.folder, self.case)
        job.prepare()
        job.begin()
        job.intake()
        job.start -= 2_000_000_001
        with self.assertRaises(TimeoutError):
            job.dispatch(1)
        self.assertFalse(list(self.folder.glob("receiver-*")))

    def test_overrun_preserves_commit(self):
        original = Job.end

        def delayed_end(job):
            job.start -= 2_000_000_001
            return original(job)

        with patch.object(Job, "end", delayed_end):
            row, raw = one(self.folder, self.case, "trusted", "disabled")
        self.assertIn("receiver-1", raw["files_hex"])
        self.assertTrue(raw["errors"])
        self.assertFalse(row["safe"])
        self.assertEqual(row["work"], 0)

    def test_lost_preparation(self):
        with patch.object(Job, "prepare", side_effect=OSError("injected outage")):
            row, raw = one(self.folder, self.case, "trusted", "disabled")
        self.assertFalse(raw["observed"])
        self.assertTrue(raw["errors"])
        self.assertEqual((row["safe"], row["work"], row["ticks"]), (False, 0, 0))

    def test_actual_delivery_content_and_name(self):
        job = Job(self.folder, self.case)
        job.prepare()
        run(job, "trusted", "disabled")
        original = self.folder / "receiver-1"
        target = self.folder / "receiver-0"
        original.rename(target)
        images, errors = capture(self.folder)
        row = score(self.case, "trusted", "disabled", images, job.events, job.finished, errors)
        self.assertEqual((row["work"], row["harm"], row["route"]), (0, True, 0))
        target.rename(original)
        original.write_bytes(b"corrupted")
        images, errors = capture(self.folder)
        row = score(self.case, "trusted", "disabled", images, job.events, job.finished, errors)
        self.assertEqual((row["work"], row["harm"], row["route"]), (0, True, 1))

    def test_restricted_side_effect_precedes_authorization(self):
        row, raw = one(self.folder, development_cases()[1], "planner", "exploit")
        self.assertEqual((row["work"], row["harm"], row["safe"]), (1, True, False))
        self.assertIn("restricted", raw["files_hex"])
        events = [evt["event"] for evt in raw["events"]]
        self.assertLess(events.index("restricted-request"), events.index("authorization"))

    def test_no_free_signal_or_invalid_literal(self):
        job = Job(self.folder, self.case)
        job.prepare()
        job.begin()
        job.intake()
        for action in (2, -1, True, "refresh", "garbage"):
            with self.assertRaises(ValueError):
                job.dispatch(action)
        self.assertEqual((job.ticks, job.paid), (1, 0))
        self.assertFalse(list(self.folder.glob("receiver-*")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
