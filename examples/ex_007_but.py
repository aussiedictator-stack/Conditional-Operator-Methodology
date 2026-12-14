"""BUT - inhibitor. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('commit',1)
    return [check(resolve(0,[op.BUT(p,x)]),s,v) for x,s,v in [(False,'ADMIT',1),(True,'BLOCK',0),(None,'HOLD',0)]]


if __name__ == "__main__":
    emit(demo())
