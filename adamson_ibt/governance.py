"""Generic pure-state adapter for the ARI-IBT-001 reference gate.

All inputs are trusted fixtures. No network, shell or external effects.
Scores are illustrative except where a demonstration explicitly derives them.
"""
from dataclasses import dataclass
from typing import Any, Optional, Tuple
from ._reference import Candidate, Context, govern
import json

GOOD = (90, 90, 90, 90)

@dataclass(frozen=True)
class Proposal:
    name: str
    value: Any
    trigger: Optional[bool] = True
    hard: Optional[bool] = True
    scores: Optional[Tuple[int, int, int, int]] = GOOD
    phase: str = 'evaluate'
    repair: str = ''
    alternative: str = ''


def resolve(initial, proposals, start=None, allowed=None, phase='evaluate',
            minimum=(70, 70, 70, 70), budget=8, version='demo-v1'):
    """Return JSON-compatible value, status, and trace; recheck each target.

    No proposal may change policy. This is a pure model, not a security boundary.
    """
    if type(budget) is not int or budget < 0:
        raise ValueError('invalid budget')
    table = {p.name: p for p in proposals}
    if len(table) != len(proposals):
        raise ValueError('duplicate proposal')
    if start is None:
        start = proposals[0].name if proposals else ''
    j = Context(version, phase, tuple(table) if allowed is None else tuple(allowed), minimum)
    trace, seen = [], set()
    # JSON round-trip isolates output from mutable fixture objects.
    state = json.loads(json.dumps(initial, allow_nan=False))
    for _ in range(budget):
        if start in seen:
            return dict(value=state, status='CYCLE', trace=trace)
        seen.add(start)
        p = table.get(start)
        if p is None:
            return dict(value=state, status='HOLD', trace=trace)
        c = Candidate(p.name, p.phase, p.trigger, p.hard, p.scores, 1,
                      p.repair, p.alternative)
        d = govern(c, j)
        trace.append(dict(candidate=p.name, policy=version, phase=phase,
                          trigger=p.trigger, hard=p.hard, scores=p.scores,
                          minimum=minimum, status=d.status, reason=d.reason,
                          target=d.target))
        if d.status == 'ADMIT':
            return dict(value=json.loads(json.dumps(p.value, allow_nan=False)),
                        status=d.status, trace=trace)
        if d.status in ('MODIFY', 'REDIRECT'):
            start = d.target
        else:
            return dict(value=state, status=d.status, trace=trace)
    return dict(value=state, status='BUDGET', trace=trace)


def check(result, status, value):
    assert result['status'] == status, result
    assert result['value'] == value, result
    return result


def emit(data):
    print(json.dumps(data, sort_keys=True, indent=2, allow_nan=False))
