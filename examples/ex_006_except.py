"""EXCEPT - jurisdiction exclusion. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('edit','changed')
    return [check(resolve('original',[op.EXCEPT(p,x)]),s,v) for x,s,v in [(False,'ADMIT','changed'),(True,'BLOCK','original')]]


if __name__ == "__main__":
    emit(demo())
