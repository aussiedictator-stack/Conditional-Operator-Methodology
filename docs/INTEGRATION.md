# Integrating into AI, SSH and institutional workflows

The library is a pure decision evaluator, not a production trust boundary.
A host system observes state, derives candidate actions, independently
validates evidence and risk, supplies an immutable policy snapshot, and
calls resolve. Keep actual execution outside the library. A model that
suggests an action must not also supply its own authorisation.

For human approval use make_request and review_gate from adamson_ibt.review.
The independent risk analysis must already have been completed and verified
by the host. The example requires distinct proposer, analyst and reviewer
identifiers, a completed evidence record, exact request digest, current
policy, and an unexpired human approval. Missing or mismatching approval
holds the request. Explicit rejection blocks. ADMIT_FOR_HOST_REVIEW is an
advisory result, never an execution token. The host must authenticate users,
verify signatures and evidence, enforce scope, manage revocation, protect
records and prevent replay or state changes between review and execution.

Run examples/human_review.py for a synthetic demonstration. SSH examples
only model outcomes and host identity observations; no live SSH runs.
AI examples do not call models. Do not use as the sole control for legal,
safety-critical or other high-impact decisions. Establish independent
security assessment, operational validation, human oversight and applicable
institutional approvals before production deployment.
