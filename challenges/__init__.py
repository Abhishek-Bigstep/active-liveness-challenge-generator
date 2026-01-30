"""Seeded liveness challenge sequences and verification of the observed actions."""

__all__ = ["DEFAULT_POOL", "make_challenges", "verify_sequence"]

DEFAULT_POOL = ["blink", "turn_left", "turn_right", "look_up", "look_down", "smile", "open_mouth"]
_M = 0xFFFFFFFF


def _imul(a, b):
    return (a * b) & _M


class _Rng:
    """mulberry32, the same generator in every language so a seed gives one sequence."""

    def __init__(self, seed):
        self.a = seed & _M

    def next(self):
        self.a = (self.a + 0x6D2B79F5) & _M
        t = self.a
        t = _imul(t ^ (t >> 15), t | 1)
        t ^= (t + _imul(t ^ (t >> 7), t | 61)) & _M
        return ((t ^ (t >> 14)) & _M) / 4294967296.0


def make_challenges(n, seed, pool=None):
    pool = list(pool or DEFAULT_POOL)
    if not 1 <= n <= len(pool):
        return {"ok": False, "error": "n must be between 1 and %d" % len(pool), "challenges": []}
    rng = _Rng(seed)
    for i in range(n):
        j = i + int(rng.next() * (len(pool) - i))
        pool[i], pool[j] = pool[j], pool[i]
    return {"ok": True, "error": None, "challenges": pool[:n]}


def verify_sequence(challenges, observed, timeout_ms=5000):
    prev_at, pos = 0, 0
    for idx, action in enumerate(challenges):
        found = None
        while pos < len(observed):
            ev = observed[pos]
            pos += 1
            if ev["action"] == action and ev["at_ms"] >= prev_at:
                found = ev
                break
        if found is None:
            return {"passed": False, "completed": idx, "failed_at": idx, "reason": "no %s observed" % action}
        if found["at_ms"] - prev_at > timeout_ms:
            return {"passed": False, "completed": idx, "failed_at": idx, "reason": "%s came too late" % action}
        prev_at = found["at_ms"]
    return {"passed": True, "completed": len(challenges), "failed_at": None, "reason": None}
