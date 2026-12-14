"""Pure human-review gate for trusted, externally verified records.

No execution, authentication, independent risk analysis or legal decision is
performed here. The host must independently verify identity and evidence.
"""
import hashlib
import json
from datetime import datetime, timezone
from .governance import resolve


def digest(record):
    data = json.dumps(record, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def make_request(initial, proposal, *, allowed, phase, version,
                 proposer, analysis):
    """Bind an externally completed independent risk analysis to a proposal."""
    if not proposer or not isinstance(analysis, dict):
        raise ValueError("Proposer and analysis required")
    if (not analysis.get("analyst") or analysis["analyst"] == proposer or
            analysis.get("complete") is not True or
            not isinstance(analysis.get("evidence"), list) or not analysis["evidence"] or
            not isinstance(analysis.get("risks"), list) or
            not isinstance(analysis.get("mitigations"), list)):
        raise ValueError("Independent completed analysis required")
    if allowed is None or not version:
        raise ValueError("Explicit authority and policy version required")
    result = resolve(initial, [proposal], allowed=allowed, phase=phase,
                     version=version)
    request = dict(proposer=proposer, analysis=analysis, policy=version,
                   initial=initial, decision=result)
    # Freeze a JSON snapshot; subsequent input mutation cannot change it.
    return json.loads(json.dumps(request, allow_nan=False))


def review_gate(request, approval, *, current_policy, now):
    """Evaluate a host-verified, unexpired approval for this exact snapshot."""
    result = request["decision"]
    if result["status"] != "ADMIT":
        return result["status"]
    if request["policy"] != current_policy:
        return "HOLD"
    if approval is None:
        return "HOLD"
    reviewer = approval.get("reviewer")
    if (approval.get("identity_verified") is not True or not reviewer or
            reviewer in (request["proposer"], request["analysis"]["analyst"]) or
            approval.get("request_digest") != digest(request)):
        return "HOLD"
    if not isinstance(now, datetime) or now.tzinfo is None:
        raise ValueError("Timezone-aware current time required")
    try:
        expiry = datetime.fromisoformat(approval["expires_at"])
        if expiry.tzinfo is None or now >= expiry:
            return "HOLD"
    except (KeyError, TypeError, ValueError):
        return "HOLD"
    if approval.get("approve") is False:
        return "BLOCK"
    if approval.get("approve") is not True:
        return "HOLD"
    return "ADMIT_FOR_HOST_REVIEW"
