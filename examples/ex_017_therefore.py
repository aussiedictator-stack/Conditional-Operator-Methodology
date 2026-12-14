"""THEREFORE - governed consolidation. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=op.THEREFORE(Proposal('synth',None),['a','b','a'],True)
    q=op.THEREFORE(Proposal('synth',None),['a','not a'],False)
    return [check(resolve([],[p]),'ADMIT',['a','b']),check(resolve([],[q]),'BLOCK',[])]


if __name__ == "__main__":
    emit(demo())
