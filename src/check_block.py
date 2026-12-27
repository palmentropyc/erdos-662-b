# Second exact check, by a different route: finite blocks of m x m periods, all pairs of points found with a
# grid of square boxes, integers only. E(m) is the number of pairs at distance <= t in the block. For a periodic
# set E(m) = (s/2) m^2 - u m + v for m >= 3 (once every short pair joins cells whose indices differ by at most 2),
# so the second difference E(m+1) - 2E(m) + E(m-1) is s, the sum of the degrees per period.
import json, os, sys
from collections import defaultdict

def fail(msg):
    print("FAIL:", msg); sys.exit(1)

def count(points, t, one):
    box = defaultdict(list)
    for k, (x, y) in enumerate(points): box[(x // t, y // t)].append(k)
    e = 0
    for (u, v), here in box.items():
        for du in (-1, 0, 1):
            for dv in (-1, 0, 1):
                for l in box.get((u + du, v + dv), ()):
                    for k in here:
                        if k < l:
                            d2 = (points[k][0] - points[l][0]) ** 2 + (points[k][1] - points[l][1]) ** 2
                            if d2 < one * one: fail("two points at distance < 1")
                            if d2 <= t * t: e += 1
    return e

data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "crystals.json")))
one = data["scale"]
for c in data["crystals"]:
    A, B, P, t = c["A"], c["B"], c["P"], c["t"]
    if not one * one <= t * t < 3 * one * one: fail("t out of range")
    E = {}
    for m in range(3, 13):
        pts = [(x + a * A[0] + b * B[0], y + a * A[1] + b * B[1]) for a in range(m) for b in range(m) for x, y in P]
        E[m] = count(pts, t, one)
        n = len(pts)
        if 2 * E[m] > 9 * n - 21: fail("Theorem 1 violated")
    second = {E[m + 1] - 2 * E[m] + E[m - 1] for m in range(4, 12)}
    if second != {c["sum"]}: fail("second differences %s" % second)
    n = 144 * len(P)
    print("%s: E(3..12) = %s, second difference %d = sum of degrees; block of %d points has 2E/n = %.4f" % (c["name"], [E[m] for m in range(3, 13)], c["sum"], n, 2 * E[12] / n))
print("check_block: all checks passed")
