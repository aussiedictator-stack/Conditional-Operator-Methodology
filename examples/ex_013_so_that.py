"""SO_THAT - objective projection. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('reduce',6)
    return [check(resolve(10,[op.SO_THAT(p,p.value<10)]),'ADMIT',6),check(resolve(5,[op.SO_THAT(p,p.value<5)]),'INACTIVE',5)]


if __name__ == "__main__":
    emit(demo())
