"""ONLY_IF - prerequisite. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('release','released')
    return [check(resolve('draft',[op.ONLY_IF(p,x)]),s,v) for x,s,v in [(True,'ADMIT','released'),(False,'BLOCK','draft'),(None,'HOLD','draft')]]


if __name__ == "__main__":
    emit(demo())
