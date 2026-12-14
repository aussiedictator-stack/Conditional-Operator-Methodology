"""Agreement is not independent evidence. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    models=[('A','source-1'),('B','source-1'),('C','source-1')]
    independent=len({source for _,source in models})
    p=Proposal('confirm','confirmed',scores=(90,90,90,90 if independent>=2 else 40))
    return {'models':models,'independent_sources':independent,'decision':check(resolve('unresolved',[p]),'HOLD','unresolved')}


if __name__ == "__main__":
    emit(demo())
