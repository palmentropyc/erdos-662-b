# Numerical test of the lemmas and of Theorem 1 on many finite sets (floating point; a test, not part of the proof).
# Sets: patches of the crystals, of the square, triangular and five-point crystals, and clusters grown at random by
# placing each new point at distance 1 (or slightly more) from two old points.
import json, math, os, random, sys, itertools, time

R3 = math.sqrt(3); EPS = 1e-9
def fail(msg, X=None):
    print("FAIL:", msg)
    if X is not None: print(X)
    sys.exit(1)
def d(p, q): return math.hypot(p[0] - q[0], p[1] - q[1])
def side(a, b, c): return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
def cross(a, b, c, e):
    return side(a, b, c) * side(a, b, e) < 0 and side(c, e, a) * side(c, e, b) < 0
def angle(o, p, q):
    u = (p[0] - o[0], p[1] - o[1]); v = (q[0] - o[0], q[1] - o[1])
    return math.degrees(math.atan2(abs(u[0] * v[1] - u[1] * v[0]), u[0] * v[0] + u[1] * v[1]))

def analyse(X, stat):
    n = len(X)
    S = [(i, j) for i in range(n) for j in range(i + 1, n) if d(X[i], X[j]) < R3 - EPS]
    if 2 * len(S) > 9 * n - 21: fail("Theorem 1: n=%d E=%d" % (n, len(S)), X)
    near = {e: [] for e in S}
    for e, f in itertools.combinations(S, 2):
        if set(e) & set(f): continue
        if d(X[e[0]], X[f[0]]) > 2 * R3: continue
        if cross(X[e[0]], X[e[1]], X[f[0]], X[f[1]]): near[e].append(f); near[f].append(e)
    for e, fs in near.items():
        if len(fs) > 2: fail("Lemma 6", X)
        if len(fs) == 2 and not set(fs[0]) & set(fs[1]): fail("Lemma 5", X)
        for f in fs:                                   # Lemma 2
            q = [X[e[0]], X[f[0]], X[e[1]], X[f[1]]]
            if side(q[0], q[1], q[2]) < 0: q.reverse()
            for z in range(n):
                if z in e or z in f: continue
                if all(side(q[k], q[(k + 1) % 4], X[z]) > -1e-7 for k in range(4)): fail("Lemma 2", X)
            stat["crossing pairs"] += 1
    K = {e: f for e, f in near.items() if f}; seen = set()
    def crossed(p, q):
        return any(cross(X[p], X[q], X[a], X[b]) for a, b in S if not {a, b} & {p, q} and d(X[a], X[p]) < 2 * R3)
    for e in K:
        if e in seen: continue
        comp = {e}; st = [e]
        while st:
            for f in K[st.pop()]:
                if f not in comp: comp.add(f); st.append(f)
        seen |= comp; s = len(comp); ends = [f for f in comp if len(K[f]) == 1]
        if ends:                                       # path
            order = [ends[0]]
            while len(order) < s: order.append([f for f in K[order[-1]] if f not in order][0])
            A = order[0::2]; stat["path %d" % s] = stat.get("path %d" % s, 0) + 1
        else:
            if s in (3, 4): fail("cycle of length %d in K" % s, X)
            order = [e, K[e][0]]
            while len(order) < s: order.append([f for f in K[order[-1]] if f not in order][0])
            A = order[0:2 * (s // 2):2]; stat["cycle %d" % s] = stat.get("cycle %d" % s, 0) + 1
        bad = 0
        for g in A:
            for x in g:
                if not any(not crossed(x, e2[0]) and not crossed(x, e2[1]) for e2 in K[g]): bad += 1
        if (bad > 0 and not ends) or bad > (2 if s % 2 else 1) or (s == 2 and bad): fail("Lemma 9: s=%d bad=%d" % (s, bad), X)
        if s - len(A) > 1.5 * len(A) - 0.75 * bad: fail("inequality (4)", X)
        stat["bad pairs"] += bad
    stat["sets"] += 1; stat["best"] = max(stat["best"], (2 * len(S) + 21) / n)

def grow(n, rng, slack):
    X = [(0.0, 0.0), (1 + slack * rng.random(), 0.0)]
    while len(X) < n:
        C = []
        for i, j in itertools.combinations(range(len(X)), 2):
            D = d(X[i], X[j])
            if D >= 2 + 2 * slack: continue
            r, s = 1 + slack * rng.random() ** 2, 1 + slack * rng.random() ** 2
            if D >= r + s or D <= abs(r - s): continue
            u = (D * D + r * r - s * s) / (2 * D); h = math.sqrt(max(r * r - u * u, 0))
            ex, ey = (X[j][0] - X[i][0]) / D, (X[j][1] - X[i][1]) / D
            for sg in (1, -1):
                p = (X[i][0] + u * ex - sg * h * ey, X[i][1] + u * ey + sg * h * ex)
                m = 0; ok = True
                for q in X:
                    t = d(p, q)
                    if t < 1 - 1e-12: ok = False; break
                    if t < R3 - EPS: m += 1
                if ok: C.append((m + 1.5 * rng.random() - 0.05 * math.hypot(*p), p))
        if not C: break
        X.append(max(C)[1])
    return X

def block(A, B, P, m, rng, noise):
    X = [(x + a * A[0] + b * B[0], y + a * A[1] + b * B[1]) for a in range(m) for b in range(m) for x, y in P]
    if noise:
        f = 1 + 2.9 * noise
        X = [(f * x + rng.uniform(-noise, noise), f * y + rng.uniform(-noise, noise)) for x, y in X]
    rng.shuffle(X); return X

def lemma3(rng, N, stat):
    k = 0
    while k < N:
        L = rng.uniform(1, R3); a, b = (0, 0), (L, 0)
        c = (rng.uniform(-1.6, 3), rng.uniform(0, 2.5)); e = (rng.uniform(-1.6, 3), rng.uniform(0, 2.5))
        if min(d(a, c), d(a, e), d(b, c), d(b, e), d(c, e)) < 1 or not cross(a, e, b, c): continue
        t = angle(a, c, b) + angle(b, a, e); k += 1; stat["lemma 3 minimum"] = min(stat["lemma 3 minimum"], t)
        if t <= 120: fail("Lemma 3")

if __name__ == "__main__":
    t0 = time.time(); limit = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    rng = random.Random(662); stat = {"sets": 0, "crossing pairs": 0, "bad pairs": 0, "best": 0.0, "lemma 3 minimum": 360.0}
    J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "crystals.json")))
    base = [([c / J["scale"] for c in x["A"]], [c / J["scale"] for c in x["B"]], [(p[0] / J["scale"], p[1] / J["scale"]) for p in x["P"]]) for x in J["crystals"]]
    base += [([1, 0], [0, 1], [(0, 0)]), ([1, 0], [0.5, R3 / 2], [(0, 0)])]
    for A, B, P in base:
        for noise in (0, 1e-4, 1e-3, 1e-2, 3e-2, 6e-2):
            for rep in range(3 if noise else 1): analyse(block(A, B, P, 3 if len(P) > 1 else 7, rng, noise), stat)
    lemma3(rng, 20000, stat); fixed = stat["sets"]
    while time.time() - t0 < limit or stat["sets"] < fixed + 40:
        if time.time() - t0 > 20 * limit: fail("time limit")
        analyse(grow(rng.randint(5, 45), rng, rng.choice([0, 0.01, 0.05, 0.1, 0.2, 0.3])), stat)
    print("test_lemmas:", stat); print("test_lemmas: no violation found")
