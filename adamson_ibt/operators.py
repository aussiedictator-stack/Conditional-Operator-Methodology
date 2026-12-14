"""Illustrative typed interpretations of the historical 18-operator register.

These helpers generate or qualify proposals. They do not grant authority.
Final state propagation always goes through governance.resolve.
"""
from .governance import Proposal, resolve
from dataclasses import replace


def tri_and(a, b):
    if any(x is not None and type(x) is not bool for x in (a, b)):
        raise ValueError('expected True, False or None')
    if a is False or b is False:
        return False
    if a is None or b is None:
        return None
    return True


def tri_not(a):
    if a is not None and type(a) is not bool:
        raise ValueError('expected True, False or None')
    return None if a is None else not a


def IF(p, condition):
    return replace(p, trigger=tri_and(p.trigger, condition))


def WHEN(p, now, start, end):
    return IF(p, None if now is None else start <= now < end)


def BECAUSE(p, evidence_id, verified):
    return replace(p, hard=tri_and(p.hard, verified)), {'evidence_id': evidence_id, 'verified': verified}


def ONLY_IF(p, requirement):
    return replace(p, hard=tri_and(p.hard, requirement))


def UNLESS(p, exception_applies):
    # An exception disables applicability; it never removes a hard restriction.
    return IF(p, tri_not(exception_applies))


def EXCEPT(p, excluded):
    return ONLY_IF(p, tri_not(excluded))


def BUT(p, inhibitor):
    return ONLY_IF(p, tri_not(inhibitor))


def HOWEVER(primary, rival, unresolved):
    # Preserve competing information separately from authority to assert it.
    return {'primary': primary, 'rival': rival, 'unresolved': unresolved}


def WHEREAS(a, b):
    return {'left': a, 'right': b, 'difference': a - b}


def ALTHOUGH(p, limitation, material):
    return replace(p, hard=tri_and(p.hard, tri_not(material))), {'limitation': limitation, 'material': material}


def THEN(initial, proposals, **policy):
    return resolve(initial, proposals, **policy)


def SO(p, consequence):
    return replace(p, value=consequence)


def SO_THAT(p, meets_objective):
    return IF(p, meets_objective)


def OTHERWISE(p, fallback):
    return replace(p, alternative=fallback)


def IF_NOT(p, condition):
    return IF(p, tri_not(condition))


def EVEN_IF(p, perturbation, invariant):
    # Only the named invariant matters here; existing trigger/hard gates remain.
    return ONLY_IF(p, invariant), {'perturbation': perturbation}


def THEREFORE(p, claims, consistent):
    return ONLY_IF(replace(p, value=sorted(set(claims))), consistent)


def UNTIL(initial, transition, terminal, budget):
    if type(budget) is not int or budget < 0:
        raise ValueError('invalid budget')
    state, trace = initial, []
    for _ in range(budget):
        if terminal(state):
            return {'value': state, 'status': 'TERMINAL', 'steps': trace}
        result = transition(state)
        trace.append(result)
        if result['status'] != 'ADMIT':
            return {'value': state, 'status': result['status'], 'steps': trace}
        state = result['value']
    return {'value': state, 'status': 'TERMINAL' if terminal(state) else 'BUDGET', 'steps': trace}
