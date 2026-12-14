"""SSH clone failure and approved fallback. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    # Simulated outcomes; neither git nor ssh is executed.
    ssh_exit=255; https_exit=0
    p=Proposal('ssh_clone','cloned',trigger=ssh_exit==0,alternative='https_clone')
    q=Proposal('https_clone','cloned',trigger=https_exit==0,hard=True)
    return [check(resolve('missing',[p,q]),'ADMIT','cloned'),check(resolve('missing',[p,q],allowed=('ssh_clone',)),'BLOCK','missing')]


if __name__ == "__main__":
    emit(demo())
