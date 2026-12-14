"""BECAUSE - evidence provenance. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p,e=op.BECAUSE(Proposal('claim','observed'),'sample-01',True)
    q,f=op.BECAUSE(Proposal('claim','observed'),'sample-02',None)
    return {'verified':check(resolve(None,[p]),'ADMIT','observed'),'pending':check(resolve(None,[q]),'HOLD',None),'evidence':[e,f]}


if __name__ == "__main__":
    emit(demo())
