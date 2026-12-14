"""HOWEVER - preserve unresolved contradiction. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    record=op.HOWEVER('increase','measurement error',True)
    p=Proposal('assert_cause','cause established',hard=None)
    return {'record':record,'assertion':check(resolve('unresolved',[p]),'HOLD','unresolved')}


if __name__ == "__main__":
    emit(demo())
