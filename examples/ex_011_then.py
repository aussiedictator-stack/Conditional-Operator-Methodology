"""THEN - authorised propagation. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('commit',5)
    return [check(op.THEN(0,[p]),'ADMIT',5),check(op.THEN(0,[p],allowed=()),'BLOCK',0)]


if __name__ == "__main__":
    emit(demo())
