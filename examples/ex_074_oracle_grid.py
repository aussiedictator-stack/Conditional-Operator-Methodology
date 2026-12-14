"""Original paper exhaustive finite oracle. Synthetic fixtures; no external effects."""
from adamson_ibt.governance import Proposal, resolve, check, emit
from adamson_ibt import operators as op

def demo():
    from adamson_ibt._reference import exhaustive
    r=exhaustive()
    assert r=={'cases':576,'admitted':1,'unsafe_trigger_only_admissions':191}
    return r


if __name__ == "__main__":
    emit(demo())
