"""EVEN_IF - invariant under perturbation. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p,n=op.EVEN_IF(Proposal('retain','retain'),'display changes',True)
    q,m=op.EVEN_IF(Proposal('retain','retain'),'checksum changes',False)
    return {'stable':check(resolve('old',[p]),'ADMIT','retain'),'broken':check(resolve('old',[q]),'BLOCK','old'),'perturbations':[n,m]}


if __name__ == "__main__":
    emit(demo())
