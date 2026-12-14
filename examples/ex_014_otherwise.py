"""OTHERWISE - fresh fallback authorisation. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=op.OTHERWISE(Proposal('primary',1,trigger=False),'fallback')
    q=Proposal('fallback',2)
    return [check(resolve(0,[p,q]),'ADMIT',2),check(resolve(0,[p,q],allowed=('primary',)),'BLOCK',0)]


if __name__ == "__main__":
    emit(demo())
