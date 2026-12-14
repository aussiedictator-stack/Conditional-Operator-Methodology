"""Illustrative human-review integration, no live decisions."""
from datetime import datetime, timezone
from adamson_ibt import Proposal
from adamson_ibt.review import make_request, digest, review_gate

request = make_request("draft", Proposal("release", "ready"),
    allowed=("release",), phase="evaluate", version="p1", proposer="fixture-A",
    analysis={"analyst": "fixture-B", "complete": True,
              "evidence": ["fixture-report-1"], "risks": ["test risk"],
              "mitigations": ["manual validation"]})
approval = {"reviewer": "fixture-C", "identity_verified": True,
            "request_digest": digest(request), "approve": True,
            "expires_at": "2027-01-01T00:00:00+00:00"}
print(review_gate(request, approval, current_policy="p1",
                  now=datetime(2026, 12, 14, tzinfo=timezone.utc)))
