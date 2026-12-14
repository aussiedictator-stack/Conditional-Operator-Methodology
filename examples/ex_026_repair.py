"""Modification with re-evaluation. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('draft','unverified',scores=(90,50,90,90),repair='revise')
    q=Proposal('revise','verified',scores=(90,80,90,90))
    r=check(resolve('original',[p,q]),'ADMIT','verified')
    assert [t['status'] for t in r['trace']]==['MODIFY','ADMIT']
    return r


if __name__ == "__main__":
    emit(demo())
