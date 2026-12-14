"""UNTIL - terminal boundary. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    def transition(x):
        return resolve(x,[Proposal('increment',x+1)])
    a=op.UNTIL(0,transition,lambda x:x>=3,5)
    b=op.UNTIL(0,transition,lambda x:x>=3,2)
    assert (a['status'],a['value'],b['status'],b['value'])==('TERMINAL',3,'BUDGET',2)
    return [a,b]


if __name__ == "__main__":
    emit(demo())
