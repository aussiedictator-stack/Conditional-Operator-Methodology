"""UNLESS - applicability exception. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('renew','renewed')
    return [check(resolve('old',[op.UNLESS(p,x)]),s,v) for x,s,v in [(False,'ADMIT','renewed'),(True,'INACTIVE','old'),(None,'HOLD','old')]]


if __name__ == "__main__":
    emit(demo())
