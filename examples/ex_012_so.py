"""SO - consequence proposal. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=op.SO(Proposal('sum',None),sum([2,3,7]))
    return [check(resolve(0,[p]),'ADMIT',12),check(resolve(0,[op.BUT(p,True)]),'BLOCK',0)]


if __name__ == "__main__":
    emit(demo())
