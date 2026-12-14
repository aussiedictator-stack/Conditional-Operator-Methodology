"""IF - branch applicability. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p = Proposal('select', 12)
    return [check(resolve(0,[op.IF(p,c)]),s,v) for c,s,v in [(True,'ADMIT',12),(False,'INACTIVE',0),(None,'HOLD',0)]]


if __name__ == "__main__":
    emit(demo())
