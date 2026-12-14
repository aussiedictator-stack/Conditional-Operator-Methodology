"""IF_NOT - negated predicate. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('retry','retry')
    return [check(resolve('idle',[op.IF_NOT(p,x)]),s,v) for x,s,v in [(False,'ADMIT','retry'),(True,'INACTIVE','idle'),(None,'HOLD','idle')]]


if __name__ == "__main__":
    emit(demo())
