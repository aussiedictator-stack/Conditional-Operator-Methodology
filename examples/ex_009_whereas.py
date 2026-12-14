"""WHEREAS - comparison. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    d=op.WHEREAS(12,8)
    assert d['difference']==4
    return check(resolve(None,[Proposal('compare',d)]),'ADMIT',d)


if __name__ == "__main__":
    emit(demo())
