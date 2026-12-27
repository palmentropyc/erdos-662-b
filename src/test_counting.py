# Numerical test of Section 5: builds A, N, H, L and a triangulation D containing H and L in which no long edge
# outside L has two opposite angles >= 120, then tests Claims A and B and the bounds (floating point; not part of the proof).
import itertools, json, math, os, random, sys, time
from test_lemmas import R3, EPS, d, side, cross, angle, grow, block, fail

def run(X, stat):
    n = len(X); P = list(itertools.combinations(range(n), 2)); key = lambda i, j: (i, j) if i < j else (j, i)
    S = [e for e in P if d(X[e[0]], X[e[1]]) < R3 - EPS]
    if any(abs(side(X[a], X[b], X[c])) < 1e-9 for a, b, c in itertools.combinations(range(n), 3)): return
    X_ = lambda e, f: not set(e) & set(f) and cross(X[e[0]], X[e[1]], X[f[0]], X[f[1]])
    near = {e: [f for f in S if X_(e, f)] for e in S}; K = {e for e in S if near[e]}
    A = []; seen = set()
    for e in sorted(K, key=lambda e: len(near[e])):            # path ends first
        if e in seen: continue
        order = [e]
        while True:
            nx = [f for f in near[order[-1]] if f not in order]
            if not nx: break
            order.append(nx[0])
        seen |= set(order); s = len(order); path = len(near[e]) == 1
        A += order[0::2] if path else order[0:2 * (s // 2):2]
    Aset = set(A); N = [e for e in K if e not in Aset]; H = [e for e in S if e not in K] + A
    L = {}; bad = {x: 0 for x in range(n)}; crossed = lambda p: any(X_(p, f) for f in S)
    for g in A:
        for x in g:
            for e in near[g]:
                a, b = key(x, e[0]), key(x, e[1])
                if not crossed(a) and not crossed(b): L[a] = L[b] = 1; break
            else: bad[x] += 1
    D = set(H) | set(L)
    for e, f in itertools.combinations(D, 2):
        if X_(e, f): fail("H and L cross", X)
    for e in sorted(P, key=lambda e: d(X[e[0]], X[e[1]])):
        if e not in D and not any(X_(e, f) for f in D): D.add(e)
    def triangles():
        nb = {i: set() for i in range(n)}
        for a, b in D: nb[a].add(b); nb[b].add(a)
        T = []
        for a, b in D:
            for c in nb[a] & nb[b]:
                if c > b and not any(z not in (a, b, c) and side(X[a], X[b], X[z]) * side(X[a], X[b], X[c]) > 0 and side(X[b], X[c], X[z]) * side(X[b], X[c], X[a]) > 0
                                     and side(X[a], X[c], X[z]) * side(X[a], X[c], X[b]) > 0 for z in range(n)): T.append((a, b, c))
        return T
    while True:                                                 # flips of the proof of Claim A
        T = triangles(); opp = {e: [] for e in D}
        for t in T:
            for k in range(3): opp[key(t[k - 1], t[k - 2])].append(t[k])
        fl = [e for e in D if e not in L and d(X[e[0]], X[e[1]]) >= R3 - EPS and len(opp[e]) == 2 and all(angle(X[z], X[e[0]], X[e[1]]) >= 120 for z in opp[e])]
        if not fl: break
        e = fl[0]; f = key(*opp[e])
        if d(X[f[0]], X[f[1]]) >= d(X[e[0]], X[e[1]]): fail("flip does not shorten", X)
        D.remove(e); D.add(f); stat["flips"] += 1
    hull = {x for e in D if len(opp[e]) == 1 for x in e}; h = len(hull)
    if len(D) != 3 * n - 3 - h: fail("number of edges of D", X)
    long_ = [e for e in D if d(X[e[0]], X[e[1]]) >= R3 - EPS]; m = len(long_)
    if len(S) != len(D) - m + len(N) or any(e not in set(H) for e in D if e not in long_): fail("formula (5)", X)
    for e in long_:
        if sum(angle(X[z], X[e[0]], X[e[1]]) >= 120 for z in opp[e]) > 1: fail("Claim A", X)
    big = {x: 0 for x in range(n)}
    for t in T:
        for k in range(3):
            if angle(X[t[k]], X[t[k - 1]], X[t[k - 2]]) >= 120: big[t[k]] += 1
    for x in range(n):
        dx = sum(x in e for e in D if e not in Aset)
        if (dx < 2) if x in hull else (dx + bad[x] + big[x] < 4): fail("Claim B", X)
    b = sum(bad.values())
    if 2 * len(A) > 2 * (n - 3) + b + m: fail("bound for |A|", X)
    stat["sets"] += 1; stat["long edges"] += m; stat["A"] += len(A); stat["bad"] += b; stat["L"] += len(L); stat["long L"] += sum(e in L for e in long_)
    stat["least slack"] = min(stat["least slack"], 4.5 * n - 10.5 - len(S))

if __name__ == "__main__":
    t0 = time.time(); limit = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0; rng = random.Random(1662)
    stat = {"sets": 0, "long edges": 0, "A": 0, "bad": 0, "L": 0, "long L": 0, "flips": 0, "least slack": 1e9}
    J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "crystals.json"))); s = J["scale"]
    base = [([c / s for c in x["A"]], [c / s for c in x["B"]], [(p[0] / s, p[1] / s) for p in x["P"]]) for x in J["crystals"]] + [([1, 0], [0, 1], [(0, 0)])]
    for A, B, Q in base:
        for noise in (1e-6, 1e-4, 1e-2, 3e-2): run(block(A, B, Q, 2 if len(Q) > 1 else 5, rng, noise), stat)
    k = stat["sets"]
    if k < 10: fail("too few crystal patches tested")
    while time.time() - t0 < limit or stat["sets"] < k + 40:
        if time.time() - t0 > 20 * limit: fail("time limit")
        run(grow(rng.randint(5, 24), rng, rng.choice([0.01, 0.05, 0.1, 0.2, 0.3])), stat)
    print("test_counting:", stat); print("test_counting: no violation found")
