"""Higher authority cannot be overridden. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    parent_allowed={'read'}; child_requested={'read','write'}
    permitted=parent_allowed & child_requested
    return [check(resolve('old',[Proposal('write','new')],allowed=permitted),'BLOCK','old'),check(resolve('old',[Proposal('read','read result')],allowed=permitted),'ADMIT','read result')]


if __name__ == "__main__":
    emit(demo())
