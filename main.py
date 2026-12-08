import os
from bisect import bisect_right

INF = 1 << 62


def weight_dp(items, W):
    dp = [0] * (W + 1)
    if W < 300:
        for w, v in items:
            for c in range(W, w - 1, -1):
                nv = dp[c - w] + v
                if nv > dp[c]:
                    dp[c] = nv
    else:
        for w, v in items:
            dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def value_dp(items, tv, W):
    dp = [INF] * (tv + 1)
    dp[0] = 0
    if tv < 300:
        for w, v in items:
            for t in range(tv, v - 1, -1):
                nw = dp[t - v] + w
                if nw < dp[t]:
                    dp[t] = nw
    else:
        for w, v in items:
            dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    for t in range(tv, -1, -1):
        if dp[t] <= W:
            return t
    return 0


def _subsets(part, W):
    res = [(0, 0)]
    for w, v in part:
        res = res + [(w + a, v + b) for a, b in res if w + a <= W]
    return res


def _prune(pairs):
    pairs.sort()
    pr = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            pr.append((w, v))
    return pr


def mitm(items, W):
    m = len(items) // 2
    a = _prune(_subsets(items[:m], W))
    b = _prune(_subsets(items[m:], W))
    ws = [w for w, _ in b]
    best = 0
    for w1, v1 in a:
        j = bisect_right(ws, W - w1) - 1
        if j >= 0:
            tot = v1 + b[j][1]
            if tot > best:
                best = tot
    return best


def pareto(items, W):
    front = [(0, 0)]
    for w, v in items:
        new = []
        for fw, fv in front:
            nw = fw + w
            if nw <= W:
                new.append((nw, fv + v))
        merged = sorted(front + new)
        pr = []
        best = -1
        for mw, mv in merged:
            if mv > best:
                best = mv
                pr.append((mw, mv))
        front = pr
    return front[-1][1]


def solve_case(items, tw, tv, W):
    n = len(items)
    if n == 0:
        return 0
    if tw <= W:
        return tv
    cw = n * W if n * W <= 2000000 else None
    cv = n * tv if n * tv <= 2000000 else None
    cm = (1 << (n // 2)) + (1 << (n - n // 2)) if n <= 30 else None
    if cw is not None and (cv is None or cw <= cv) and (cm is None or cw <= cm):
        return weight_dp(items, W)
    if cv is not None and (cm is None or cv <= cm):
        return value_dp(items, tv, W)
    if cm is not None:
        return mitm(items, W)
    return pareto(items, W)


def main():
    names = os.listdir('/input')
    name = None
    for x in names:
        if x.endswith('.in'):
            name = x
            break
    if name is None:
        name = names[0]
    cid = name[:-3] if name.endswith('.in') else name
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    p = 0
    t = nums[0]
    p = 1
    out = []
    for _ in range(t):
        n0 = nums[p]
        W = nums[p + 1]
        p += 2
        items = []
        tw = 0
        tv = 0
        for _ in range(n0):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= W and v > 0:
                items.append((w, v))
                tw += w
                tv += v
        out.append(str(solve_case(items, tw, tv, W)))
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + cid + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


main()
