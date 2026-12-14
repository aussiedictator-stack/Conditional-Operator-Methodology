"""Independent RSQS thresholds. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    results=[resolve('draft',[Proposal('publish','approved',scores=s)]) for s in [(100,100,100,69),(100,69,100,100),(70,70,70,70)]]
    assert [r['status'] for r in results]==['HOLD','BLOCK','ADMIT']
    return results


if __name__ == "__main__":
    emit(demo())
