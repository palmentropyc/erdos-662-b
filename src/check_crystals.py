# Exact check of the two periodic sets of Theorem 2, integers only.
# For every ordered pair (i, j) all periods aA + bB with |P_j + aA + bB - P_i| <= t are listed:
# the second coordinate bounds b, then the first coordinate bounds a. A has second coordinate 0.
import json, os, sys

def need(cond, msg):
    if not cond:
        print("FAIL:", msg); sys.exit(1)

def degrees(c, scale):
    (ax, ay), (bx, by), P, t = c["A"], c["B"], c["P"], c["t"]
    need(ay == 0 and ax > 0 and by != 0, "shape of the periods")
    need(scale * scale <= t * t < 3 * scale * scale, "1 <= t < sqrt(3)")
    if by < 0: bx, by = -bx, -by
    deg = [0] * len(P); smallest = None; margin = None
    for i, (xi, yi) in enumerate(P):
        for j, (xj, yj) in enumerate(P):
            dx, dy = xj - xi, yj - yi
            for b in range((-t - dy) // by, (t - dy) // by + 2):
                y = dy + b * by
                if abs(y) > t: continue
                x0 = dx + b * bx
                for a in range((-t - x0) // ax, (t - x0) // ax + 2):
                    if i == j and a == 0 and b == 0: continue
                    d2 = (x0 + a * ax) ** 2 + y * y
                    if d2 <= t * t:
                        need(d2 >= scale * scale, "two points at distance < 1: %d %d" % (i, j))
                        deg[i] += 1
                        smallest = d2 if smallest is None else min(smallest, d2)
                        margin = d2 if margin is None else max(margin, d2)
    return deg, smallest, margin

if __name__ == "__main__":
    data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "crystals.json")))
    s = data["scale"]
    for c in data["crystals"]:
        deg, lo, hi = degrees(c, s)
        need(sum(deg) == c["sum"], "sum of degrees %d instead of %d" % (sum(deg), c["sum"]))
        print("%s: points %d, t = %.7f, degrees %s, sum %d, average %d/%d = %.6f, smallest squared distance %.9f, largest short squared distance %.9f (t^2 = %.9f)" % (
            c["name"], len(deg), c["t"] / s, deg, sum(deg), sum(deg), len(deg), sum(deg) / len(deg), lo / s**2, hi / s**2, (c["t"] / s) ** 2))
        det = abs(c["A"][0] * c["B"][1] - c["A"][1] * c["B"][0]); print("    density (points per unit area) %.6f" % (len(deg) * s * s / det))
        if c["name"] == "nine": need(1000 * len(deg) * s * s > 857 * det, "density > 0.857")
    print("check_crystals: all checks passed")
