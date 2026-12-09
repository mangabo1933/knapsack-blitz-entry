"""0/1 Knapsack Blitz — exact batch solver.

Reads the batch of cases from the single file in /input and writes one
answer per case to the matching file in /output. Every case is
guaranteed to meet at least one of four bounds, and this solver picks
the exact method that fits each case:

  * all usable items fit            -> their total value
  * n * W small                      -> DP over capacities
  * n * total value small            -> DP over values (min weight)
  * n <= 30 (or so)                  -> meet in the middle

Pure Python 3 standard library.
"""

import os
from bisect import bisect_right

INF = float("inf")


def dp_capacity(items, W):
    """Exact DP over capacities; items are (weight, value), weight<=W.

    dp[c] is the best value at exactly weight c (NEG when unreachable).
    Only capacities up to the total weight packed so far can be
    reachable, so the inner loop starts at that running bound instead
    of W — a large saving while few items are packed. The answer is
    the best value over every capacity up to W.
    """
    NEG = -(10 ** 30)
    dp = [NEG] * (W + 1)
    dp[0] = 0
    hi = 0
    for w, v in items:
        if v == 0:
            continue
        dv = dp
        hi = min(W, hi + w)
        for c in range(hi, w - 1, -1):
            nv = dv[c - w] + v
            if nv > dv[c]:
                dv[c] = nv
    return max(dp)


def dp_value(items, W, total_v):
    """Exact DP over values: dp[x] = min total weight achieving value x."""
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    hi = 0
    for w, v in items:
        if v == 0:
            continue
        dv = dp
        for x in range(hi, -1, -1):
            nw = dv[x] + w
            if nw < dv[x + v]:
                dv[x + v] = nw
        hi += v
    for x in range(total_v, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def _subsets(items):
    """All (weight, value) subset sums of items."""
    out = [(0, 0)]
    for w, v in items:
        out += [(sw + w, sv + v) for sw, sv in out]
    return out


def meet_middle(items, W):
    """Exact meet-in-the-middle for small n."""
    half = len(items) // 2
    left = _subsets(items[:half])
    right = _subsets(items[half:])
    # Pareto frontier of right: increasing weight, strictly increasing value.
    right.sort()
    fw = []
    fv = []
    best = -1
    for w, v in right:
        if v > best:
            fw.append(w)
            fv.append(v)
            best = v
    ans = 0
    for w1, v1 in left:
        if w1 > W:
            continue
        i = bisect_right(fw, W - w1) - 1
        if i >= 0:
            cand = v1 + fv[i]
            if cand > ans:
                ans = cand
        elif v1 > ans:
            ans = v1
    return ans


def solve_case(items, W):
    """items: raw (weight, value) list for one case; returns the optimum."""
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    if n * W <= 2_000_000:
        return dp_capacity(usable, W)
    if n * total_v <= 2_000_000:
        return dp_value(usable, W, total_v)
    if n <= 34:
        return meet_middle(usable, W)
    # Outside the promised bounds (should not occur): use the cheaper DP.
    if W <= total_v:
        return dp_capacity(usable, W)
    return dp_value(usable, W, total_v)


def main():
    names = os.listdir("/input")
    if not names:
        return
    name = names[0]
    with open(os.path.join("/input", name), "rb") as fh:
        nums = iter(map(int, fh.read().split()))
    t = next(nums, 0)
    out = []
    for _ in range(t):
        n = next(nums)
        W = next(nums)
        items = [(next(nums), next(nums)) for _ in range(n)]
        out.append(str(solve_case(items, W)))
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w") as fh:
        fh.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
