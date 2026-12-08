"""Fast exact 0/1 knapsack solver.

Reads the batch from /input/<id>.in, writes one answer per case to
/output/<id>.out. Standard library only.

Per case, after dropping unusable (weight > W) and value-0 items and
checking whether everything fits, the cheapest exact method is used:
DP over capacities, DP over values, meet in the middle (n <= 30), or a
Pareto-frontier DP as a safety net. The DP inner loops switch between
a plain descending loop (fast for small capacities) and C-speed list
comprehensions (fast for large ones).
"""

import os
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    """Max value with total weight <= W; cost ~ n * W."""
    dp = [0] * (W + 1)
    if W <= 512:
        for w, v in items:
            for c in range(W, w - 1, -1):
                nv = dp[c - w] + v
                if nv > dp[c]:
                    dp[c] = nv
    else:
        for w, v in items:
            shifted = [x + v for x in dp[:W + 1 - w]]
            dp[w:] = [a if a >= b else b for a, b in zip(dp[w:], shifted)]
    return dp[W]


def dp_value(items, W, V):
    """Min weight for each value; answer is the largest value with
    weight <= W. Cost ~ n * V."""
    dp = [INF] * (V + 1)
    dp[0] = 0
    if V <= 512:
        for w, v in items:
            for vv in range(V, v - 1, -1):
                nw = dp[vv - v] + w
                if nw < dp[vv]:
                    dp[vv] = nw
    else:
        for w, v in items:
            cand = [x + w for x in dp[:V + 1 - v]]
            dp[v:] = [a if a <= b else b for a, b in zip(dp[v:], cand)]
    for vv in range(V, -1, -1):
        if dp[vv] <= W:
            return vv
    return 0


def _subsets(part, W):
    sums = [(0, 0)]
    for w, v in part:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    return sums


def meet_in_middle(items, W):
    """Exact meet in the middle for n <= ~34."""
    half = len(items) // 2
    # Heaviest first: the W prune in _subsets bites earlier, so the
    # intermediate subset lists stay smaller.
    left = _subsets(sorted(items[:half], reverse=True), W)
    right = _subsets(sorted(items[half:], reverse=True), W)
    right.sort()
    bw = []
    bv = []
    best = -1
    for w, v in right:
        if v > best:
            bw.append(w)
            bv.append(v)
            best = v
    ans = 0
    for w, v in left:
        i = bisect_right(bw, W - w) - 1
        if i >= 0:
            tot = v + bv[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    """Exact frontier DP (fallback): keep only non-dominated
    (weight, value) pairs, sorted by weight."""
    front = [(0, 0)]
    for w, v in items:
        new = [(fw + w, fv + v) for fw, fv in front if fw + w <= W]
        merged = sorted(front + new)
        pruned = []
        best = -1
        for fw, fv in merged:
            if fv <= best:
                continue
            if pruned and pruned[-1][0] == fw:
                # Same weight, larger value: replaces the dominated pair.
                pruned[-1] = (fw, fv)
            else:
                pruned.append((fw, fv))
            best = fv
        front = pruned
    return front[-1][1]


def solve_case(items, W):
    # items: list of (weight, value) with 0 < weight <= W, value > 0
    n = len(items)
    if n == 0 or W == 0:
        return 0
    tw = 0
    tv = 0
    for w, v in items:
        tw += w
        tv += v
    if tw <= W:
        return tv
    c_cap = n * W
    c_val = n * tv
    if c_cap <= 2000000 and c_cap <= c_val:
        return dp_capacity(items, W)
    if c_val <= 2000000:
        return dp_value(items, W, tv)
    if n <= 34:
        return meet_in_middle(items, W)
    return pareto(items, W)


def main():
    names = [f for f in os.listdir("/input") if f.endswith(".in")]
    path = os.path.join("/input", names[0])
    with open(path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join(
        "/output", names[0][:-3] + ".out")
    pos = 0
    t = nums[0]
    pos = 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if v > 0 and w <= W:
                items.append((w, v))
        answers.append(str(solve_case(items, W)))
    with open(out_path, "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()
