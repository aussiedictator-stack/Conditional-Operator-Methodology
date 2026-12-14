"""WHEN - temporal window. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('window','open')
    return [check(resolve('closed',[op.WHEN(p,t,9,17)]),s,v) for t,s,v in [(9,'ADMIT','open'),(17,'INACTIVE','closed'),(None,'HOLD','closed')]]


if __name__ == "__main__":
    emit(demo())
