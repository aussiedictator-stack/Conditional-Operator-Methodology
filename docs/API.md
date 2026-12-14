# API

Import Proposal, resolve and the 18 helpers directly from adamson_ibt.
Proposal(name, value, trigger=True, hard=True, scores=(90,90,90,90),
phase="evaluate", repair="", alternative=""). Values must be JSON-compatible.
Scores are four integer coordinates in [0,100], or None for unresolved.
True/False/None are the three evidence states. Supply real scores and explicit
authority; defaults are educational fixtures.

resolve(initial, proposals, start=None, allowed=None, phase="evaluate",
minimum=(70,70,70,70), budget=8, version="demo-v1") returns a dictionary
with value, status and trace. Only ADMIT changes the modelled state.
HOLD means unresolved evidence; INACTIVE means trigger false; BLOCK means
a known prohibition or failed gate; CYCLE and BUDGET stop bounded traversal.
MODIFY and REDIRECT are trace decisions that select a freshly evaluated
candidate. They do not inherit authority. Never execute an effect merely
because a proposal exists. The library does not perform external effects.

| Helper | Signature / interpretation |
|---|---|
| IF | (p, condition): applicability |
| WHEN | (p, now, start, end): half-open temporal window |
| BECAUSE | (p, evidence_id, verified): evidence-linked proposal and annotation |
| ONLY_IF | (p, requirement): prerequisite |
| UNLESS | (p, exception_applies): applicability exclusion |
| EXCEPT | (p, excluded): hard exclusion |
| BUT | (p, inhibitor): hard inhibition |
| HOWEVER | (primary, rival, unresolved): retain competing record |
| WHEREAS | (a, b): numeric contrast |
| ALTHOUGH | (p, limitation, material): qualification and annotation |
| THEN | (initial, proposals, **policy): resolve |
| SO | (p, consequence): propose successor value |
| SO_THAT | (p, meets_objective): objective predicate |
| OTHERWISE | (p, fallback): name alternative |
| IF_NOT | (p, condition): negated applicability |
| EVEN_IF | (p, perturbation, invariant): invariant qualification and annotation |
| THEREFORE | (p, claims, consistent): consolidate hashable comparable claims |
| UNTIL | (initial, transition, terminal, budget): bounded pure recursion |

HOWEVER and ALTHOUGH are simple illustrative records, not a complete
semantic residue engine. The package does not establish a new mathematical
primitive or implement full autonomous intelligence.
