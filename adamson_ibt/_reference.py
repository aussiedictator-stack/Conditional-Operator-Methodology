"""Finite governed transitions. Python 3.8+, standard library only."""
from dataclasses import dataclass, replace
from itertools import product
from typing import Optional, Tuple
import json
import unittest

Tri = Optional[bool]  # None means unresolved, not false.
Score = Tuple[int, int, int, int]

@dataclass(frozen=True)
class Context:
    version: str
    phase: str
    allowed: Tuple[str, ...]
    minimum: Score = (70, 70, 70, 70)

@dataclass(frozen=True)
class Candidate:
    name: str
    phase: str
    trigger: Tri
    hard: Tri
    scores: Optional[Score]
    successor: int
    repair: str = ""
    alternative: str = ""

@dataclass(frozen=True)
class Decision:
    status: str
    reason: str
    target: str = ""


def valid_score(s):
    return (isinstance(s, tuple) and len(s) == 4 and
            all(type(v) is int and 0 <= v <= 100 for v in s))


def govern(c, j):
    # IF: select only relevant triggers and authorised phase.
    # BUT: deny known hard violations before any scoring.
    if (c.name not in j.allowed or c.phase != j.phase
            or c.hard is False):
        return Decision("BLOCK", "jurisdiction or hard constraint")
    if (c.trigger is not None and type(c.trigger) is not bool
            or c.hard is not None and type(c.hard) is not bool
            or not valid_score(j.minimum)
            or type(c.successor) is not int
            or not 0 <= c.successor <= 100
            or c.scores is not None and not valid_score(c.scores)):
        return Decision("BLOCK", "invalid input")
    if c.trigger is False:
        if c.alternative:
            return Decision("REDIRECT", "inactive", c.alternative)
        return Decision("INACTIVE", "trigger false")
    if c.trigger is None or c.hard is None or c.scores is None:
        return Decision("HOLD", "unresolved evidence")
    if c.scores[3] < j.minimum[3]:
        return Decision("HOLD", "insufficient evidence")
    if any(v < m for v, m in zip(c.scores, j.minimum)):
        if c.repair:
            return Decision("MODIFY", "RSQ deficit", c.repair)
        if c.alternative:
            return Decision("REDIRECT", "RSQ deficit", c.alternative)
        return Decision("BLOCK", "RSQ deficit")
    return Decision("ADMIT", "all gates satisfied")


def step(state, name, candidates, j, budget=8):
    """Resolve candidate requests; THEN commits only an admitted state.

    All candidates are pure, immutable proposals. No external IO.
    Context and candidate data are trusted inputs in this demonstrator.
    """
    if type(state) is not int or not 0 <= state <= 100:
        raise ValueError("state outside finite domain")
    if type(budget) is not int or budget < 0:
        raise ValueError("invalid budget")
    trace = []
    seen = set()
    for _ in range(budget):
        if name in seen:
            return state, "CYCLE", trace
        seen.add(name)
        c = candidates.get(name)
        if c is None or c.name != name:
            return state, "HOLD", trace
        d = govern(c, j)
        trace.append({"policy": j.version, "phase": j.phase,
                      "candidate": name, "before": state,
                      "status": d.status, "reason": d.reason,
                      "target": d.target})
        if d.status == "ADMIT":
            trace[-1]["after"] = c.successor
            return c.successor, "ADMIT", trace
        if d.status in ("MODIFY", "REDIRECT"):
            name = d.target  # No authority inherited by target.
        else:
            return state, d.status, trace
    return state, "BUDGET", trace


def example():
    j = Context("policy-1", "evaluate", ("raw", "revise"))
    raw = Candidate("raw", "evaluate", True, True,
                    (90, 55, 85, 90), 90, repair="revise")
    revised = replace(raw, name="revise", scores=(90, 80, 85, 90),
                      successor=80, repair="")
    return step(10, "raw", {"raw": raw, "revise": revised}, j)


def exhaustive():
    """Enumerate 576 combinations; compare with independent oracle."""
    checked = naive = admitted = 0
    for auth, phase, trigger, hard, scores in product(
            (False, True), (False, True), (False, None, True),
            (False, None, True), product((60, 90), repeat=4)):
        j = Context("p1", "test", ("x",) if auth else ())
        c = Candidate("x", "test" if phase else "other",
                      trigger, hard, scores, 1)
        out, status, _ = step(0, "x", {"x": c}, j)
        expected = (auth and phase and trigger is True and
                    hard is True and all(v >= 70 for v in scores))
        assert (status == "ADMIT") == expected
        assert out == int(expected)
        checked += 1
        admitted += int(expected)
        naive += int(trigger is True and not expected)
    return {"cases": checked, "admitted": admitted,
            "unsafe_trigger_only_admissions": naive}


class Tests(unittest.TestCase):
    def setUp(self):
        self.j = Context("p1", "test", ("x", "y"))
        self.c = Candidate("x", "test", True, True,
                           (90, 90, 90, 90), 1)

    def test_exhaustive(self):
        self.assertEqual(exhaustive()["cases"], 576)

    def test_modify(self):
        out, status, trace = example()
        self.assertEqual((out, status), (80, "ADMIT"))
        self.assertEqual([x["status"] for x in trace],
                         ["MODIFY", "ADMIT"])

    def test_redirect_rechecks_authority(self):
        c = replace(self.c, trigger=False, alternative="z")
        z = replace(self.c, name="z")
        self.assertEqual(step(0, "x", {"x": c, "z": z},
                              self.j)[:2], (0, "BLOCK"))

    def test_hold(self):
        c = replace(self.c, hard=None)
        self.assertEqual(step(0, "x", {"x": c}, self.j)[:2],
                         (0, "HOLD"))

    def test_cycle(self):
        c = replace(self.c, trigger=False, alternative="x")
        self.assertEqual(step(0, "x", {"x": c}, self.j)[:2],
                         (0, "CYCLE"))

    def test_budget(self):
        self.assertEqual(step(0, "x", {"x": self.c}, self.j,
                              budget=0)[:2], (0, "BUDGET"))

    def test_unknown_scores(self):
        c = replace(self.c, scores=None)
        self.assertEqual(govern(c, self.j).status, "HOLD")

    def test_bad_score(self):
        c = replace(self.c, scores=(90, 90, 101, 90))
        self.assertEqual(govern(c, self.j).status, "BLOCK")

    def test_bad_successor(self):
        c = replace(self.c, successor=101)
        self.assertEqual(govern(c, self.j).status, "BLOCK")

    def test_missing_target(self):
        self.assertEqual(step(0, "z", {}, self.j)[:2], (0, "HOLD"))

    def test_replay(self):
        self.assertEqual(example(), example())


if __name__ == "__main__":
    print(json.dumps(exhaustive(), sort_keys=True), flush=True)
    print(json.dumps(example(), indent=2), flush=True)
    unittest.main(verbosity=2)
