"""SSH host identity verification. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    expected='fixture-fingerprint-A'
    results=[resolve('disconnected',[Proposal('connect','connected',hard=None if observed is None else observed==expected)]) for observed in [expected,'fixture-fingerprint-B',None]]
    assert [r['status'] for r in results]==['ADMIT','BLOCK','HOLD']
    return results


if __name__ == "__main__":
    emit(demo())
