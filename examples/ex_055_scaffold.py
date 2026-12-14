"""Educational explanation and sufficiency. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    p=Proposal('rule','multiply signs',scores=(90,90,90,50))
    q=Proposal('worked_example','(-2)*(-3)=6 by distributive pattern')
    return [check(resolve('learning open',[p]),'HOLD','learning open'),check(resolve('learning open',[q]),'ADMIT',q.value)]


if __name__ == "__main__":
    emit(demo())
