"""datacloud-py-gcounter-pncounter — Convergent grow-only and positive-negative CRDT distributed counters."""
def merge_gcounter(a, b):
    return {k: max(a.get(k, 0), b.get(k, 0)) for k in set(a) | set(b)}
