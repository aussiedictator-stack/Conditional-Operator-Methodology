"""ALTHOUGH - qualification. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p,annotation=op.ALTHOUGH(Proposal('claim','local observation'),'small sample',False)
    q,material=op.ALTHOUGH(Proposal('claim','general claim'),'invalid instrument',True)
    return {'qualified':check(resolve(None,[p]),'ADMIT','local observation'),'blocked':check(resolve(None,[q]),'BLOCK',None),'notes':[annotation,material]}


if __name__ == "__main__":
    emit(demo())
