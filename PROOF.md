# Erdős Problem 662: pairs at distance ≤ t for t up to √3

Angles are in degrees. |xy| is the distance. All statements marked (hand) are proved here without computation.

## 1. Statement

For a finite set X in the plane with |xy| ≥ 1 for all distinct x, y in X, let E_t(X) be the number of unordered pairs at distance ≤ t, and

  M(t) = limsup_{n→∞} sup_{|X|=n} 2E_t(X)/n.

This is the repaired form of the problem in Chojecki's note [C]; the printed question lacks a normalisation.

**Theorem 1** (hand). Let X be as above with n = |X| ≥ 3 points. The number of pairs of X at distance **less than √3** is at most (9n − 21)/2. Hence **M(t) ≤ 9 for every t < √3**.

**Theorem 2** (finite exact check by two programs). M(t) ≥ 62/7 = 8.857… for t ≥ 1.6869, and **M(t) ≥ 80/9 = 8.888… for t ≥ 1.7207**.

So 80/9 ≤ M(t) ≤ 9 for 1.7207 ≤ t < √3 = 1.73205….

**What this changes.** Our earlier note [A] proved M(t) = 8 on [√2, φ) and M(φ) = 44/5, where φ = 1.618… is the golden ratio, and left 44/5 ≤ M(t) ≤ 10 (t < 1.6825) or ≤ 11 (t < √3) on (φ, √3). It reported numerical searches that suggested M(t) = 44/5 on all of [φ, √3). Theorem 2 shows that this is false. The set with average 44/5 is the "type I pentagonal crystal" that Skibinsky et al. [S] construct and study for hard disks with a square-well attraction of range √3 (energy −4.4 per particle). In their simulations it does not form spontaneously. They compare three crystals and write that, at their density ρ = 0.857 and low enough temperatures, it "should be the stable phase at T = 0". The 9-point set of Theorem 2 has energy −40/9 = −4.444… per particle for every range in [1.7207, √3) and density 0.8706… > 0.857. So at ρ = 0.857 a large patch of it, with the remaining area left empty, has energy −(40/9)N + O(√N) for N particles, which is below −4.4N. The five-particle crystal is therefore not a state of least energy for these ranges, at that density or without a condition on the density. (This concerns T = 0 only, and distances < √3; at distance exactly √3 the triangular lattice has 12 neighbours.)

**Related bounds.** Ackerman and Keszegh [AK] proved that a graph drawn with straight edges, in which any two edges that cross the same edge have a common endpoint, has at most 5n − 11 edges (for topological drawings 5n − 10; see also Kaufmann and Ueckerdt [KU] on fan-planar graphs). With Lemma 5 below this gives M(t) ≤ 10 for all t < √3. The step from 5n to 9n/2 uses the metric Lemmas 3, 6 and 7 and the counting of Section 5. Csizmadia [Cs] proved that the two smallest distances 1 < d₂ of a set occur at most 4.5n times together if d₂ = φ, and at most 4n times for most other d₂. The coefficient 4.5 is the same, but there no distance lies strictly between 1 and d₂; here all distances in [1, √3) are allowed.

M is still not known exactly on (φ, √3).

## 2. The two sets of Theorem 2

A set is given by integer vectors A, B (periods) and points P_1, …, P_k, all divided by 10⁷:

* k = 9, t = 1.7207: every point pattern P_i + aA + bB; the numbers of neighbours at distance ≤ t are 9, 10, 8, 9, 9, 8, 10, 9, 8, with sum 80.
* k = 14, t = 1.6869: the sum of the numbers of neighbours is 124 = 14 · 62/7.

The coordinates are in `src/crystals.json`. The programs check with integers that all distances are ≥ 1 and count the pairs with distance ≤ t. For a large block of m × m periods all but O(m) points have all their neighbours in the block, so 2E_t/n tends to the average, and M(t) is at least the average. (For other n take the largest such block with at most n points and add the missing O(√n) points far away.) Since E_t grows with t, the bound holds for all larger t.

How they were found: join the points so that the cells are triangles, quadrilaterals and pentagons with all diagonals short, with four cells at every point. With p pentagons and q quadrilaterals per period and k points, the average is 8 + 2p/k. We listed the tilings of the torus of this kind and minimised the longest diagonal numerically. The 9-point set has p = 4, q = 1; the 14-point set has p = 6, q = 2. This search is not part of any proof.

## 3. Lemmas on two and three segments

Fix X with n ≥ 3. A pair of points of X, or the segment joining it, is *short* if its length is < √3. As √3 < 2, no point of X is interior to a short segment. So two different short segments have at most one common point, and if it is not a common endpoint it is interior to both; then they *cross*. More generally two segments cross if they meet in one point that is interior to both.

**Lemma 1.** Let u, v, w be points with mutual distances ≥ 1.
(a) If |vw| < √3, then ∠vuw < 120. (b) If |uv|, |uw| < √3, then ∠vuw > 30.

*Proof.* (a) If ∠vuw ≥ 120, then |vw|² ≥ |uv|² + |uw|² + |uv||uw| ≥ 3. (b) If ∠vuw ≤ 30, then |vw|² ≤ g(p, r) = p² + r² − √3pr with p = |uv|, r = |uw|. g is convex in each variable, so on [1, √3]² it is at most its largest value at the corners, g(1,1) = 2 − √3, g(1,√3) = 1, g(√3,√3) = 6 − 3√3. The value 1 is taken only at the corners (1, √3), (√3, 1), since g is strictly convex in each variable. As p, r < √3, |vw| < 1, a contradiction. ∎

**Lemma 2 (empty quadrilaterals).** Let the short segments ab and cd cross. The closed convex quadrilateral acbd contains no point of X except its vertices.

*Proof.* Let O be the crossing point and let x be another point of X in the quadrilateral. x is not on ab or cd. By symmetry let x be in the closed triangle aOc. The rays from x to c, b, d, a come in this cyclic order, the four angles between neighbours have sum 360, and ∠cxa ≤ 180. Put β = ∠bxd. Since x and b are on different sides of cd, θ₁ := ∠cxd = ∠cxb + ∠bxd, and likewise θ₂ := ∠axb = ∠bxd + ∠dxa. So

  θ₁ + θ₂ = 360 − ∠cxa + β ≥ 180 + β.  (1)

By Lemma 1(a), θ₁, θ₂ < 120, so both are > 60. Put s = |xd|, r = |xb|. The exchange of (a, b) with (c, d) lets us assume r ≤ s.

*Bounds for θ₁, θ₂.* As 60 < θ₂ < 120, 3 > |ab|² ≥ r² sin²θ₂ > 3r²/4, so r < 2, and r cos θ₂ < 1. With u = |xa| ≥ 1, |ab|² − (1 + r² − 2r cos θ₂) = (u − 1)(u + 1 − 2r cos θ₂) ≥ 0. So 1 + r² − 2r cos θ₂ < 3, that is, θ₂ < f(r) with f(r) = arccos((r² − 2)/(2r)). In the same way s < 2 and θ₁ < f(s).

*Bound for β.* As |bd| ≥ 1, β ≥ β₀(r, s) := arccos((r² + s² − 1)/(2rs)), the angle opposite to the side 1 in the triangle with sides r, s, 1 (it exists since s < 2 ≤ 1 + r).

*Claim:* G(r, s) = f(r) + f(s) − 180 − β₀(r, s) ≤ 0 for 1 ≤ r ≤ s < 2. Together with (1) this gives 180 + β₀ ≤ θ₁ + θ₂ < f(r) + f(s) ≤ 180 + β₀, a contradiction.

*Proof of the claim* (radians for the derivatives). f′(r) = −(1/2 + 1/r²)/sin f(r) ≤ −(1/2 + 1/r²). Let γ be the angle opposite to s in the triangle with sides r, s, 1. From cos β₀ = (r² + s² − 1)/(2rs) we get ∂cos β₀/∂r = (r² + 1 − s²)/(2r²s) = cos γ/(rs), and sin β₀ = sin γ/s, so ∂β₀/∂r = −cot γ/r. As s ≥ r, cos γ = (r² + 1 − s²)/(2r) ≤ 1/(2r) ≤ 1/2, so cot γ ≤ 1/√3. Hence ∂G/∂r ≤ −1/2 − 1/r² + 1/(√3 r) < 0, because the quadratic y² − y/√3 + 1/2 in y = 1/r has negative discriminant. So G(r, s) ≤ G(1, s) = 120 + f(s) − 180 − arccos(s/2). Write s = 2cos ψ with 0 < ψ ≤ 60. We need f(s) ≤ 60 + ψ, that is, (s² − 2)/(2s) = cos 2ψ/(2cos ψ) ≥ cos(60 + ψ). After multiplication by 2cos ψ this is cos²ψ − sin²ψ ≥ cos²ψ − √3 sin ψ cos ψ, that is, tan ψ ≤ √3, which holds. ∎

**Lemma 3 (angle sum).** Let a, b, c, e be points with |ce|, |eb|, |ac| ≥ 1 such that the segments ae and bc cross (so aceb is a convex quadrilateral). If |ab| < √3, then ∠cab + ∠abe > 120.

*Proof.* Suppose the sum is ≤ 120. The angles C = ∠ace and D = ∠ceb of the quadrilateral have C + D ≥ 240. By symmetry (reflection, exchanging a with b and c with e) let D ≥ C, so 120 ≤ D < 180. Put ζ = 180 − D ∈ (0, 60], p = |ce|, q = |eb|, s = |cb|, η = ∠ebc. Then s cos η = q + p cos ζ, s sin η = p sin ζ and ∠ecb = ζ − η, so ∠acb = C − ∠ecb ≥ 240 − D − ζ + η = 60 + η. Let r = |ac|. As cos is decreasing on [0, 180], |ab|² ≥ r² + s² − 2rs cos(60 + η) ≥ s² sin²(60 + η). Now

  s sin(60 + η) = (√3/2)(q + p cos ζ) + (1/2)p sin ζ = (√3/2)q + p cos(ζ − 30) ≥ √3/2 + √3/2 = √3,

since |ζ − 30| ≤ 30. So |ab| ≥ √3, a contradiction. ∎

**Lemma 4 (two points on one side).** Let the short segment ab be crossed by the short segments cd and ef, with c ≠ e on one side of ab. After exchanging the names of cd and ef if necessary, ∠cab > ∠eab and ∠abc < ∠abe. Then ae and bc cross.

*Proof.* If ∠eab ≤ ∠cab and ∠abe ≤ ∠abc, then e is in the closed triangle abc, against Lemma 2 for ab, cd. In the same way the two reverse inequalities cannot both hold. This gives the first statement. The rays ae and bc then meet at a point O; c is beyond O on the ray bc because ∠cab > ∠eab, and e is beyond O on the ray ae because ∠abe > ∠abc. ∎

**Lemma 5 (two crossing segments have a common endpoint).** If the short segments cd and ef both cross the short segment ab, then cd and ef have a common endpoint, and they do not cross each other.

*Proof.* The second statement follows from the first. Suppose that there is no common endpoint, with c, e on one side of ab and d, f on the other. By Lemma 4 we may assume ∠cab > ∠eab, ∠abc < ∠abe, and aceb is convex. By Lemma 3, ∠cab + ∠abe > 120. (2)

*Case 1:* ∠dab > ∠fab and ∠abd < ∠abf. Lemmas 4 and 3 give ∠dab + ∠abf > 120. Since cd crosses ab, ∠cab + ∠dab = ∠cad, which is < 120 by Lemma 1(a). Likewise ∠abe + ∠abf = ∠ebf < 120. The sum contradicts (2).

*Case 2:* ∠fab > ∠dab and ∠abf < ∠abd. Now afdb is convex, with ad and bf crossing, and ∠fab + ∠abd > 120. (3) First, cd and ef cross: let O₁, O₂ be the points where they meet ab. The boundary of aceb has the order a, c, e, b and that of afdb the order a, f, d, b. If O₁ is nearer to a than O₂, the pairs {O₁, d} and {O₂, f} separate each other on the boundary of afdb, so the segments O₁d and O₂f cross. If O₂ is nearer to a than O₁, the pairs {O₁, c} and {O₂, e} separate each other on the boundary of aceb, so O₁c and O₂e cross. If O₁ = O₂, cd and ef cross there.

So any two of ab, cd, ef cross. In aceb the rays from c come in the order ca, cd, cb, ce, and in afdb the rays from d in the order db, dc, da, df. Hence ∠dce > ∠dcb, and a, f are on one side of cd and b, e on the other. Apply Lemma 4 to cd, crossed by ab and ef: on the side of b and e, ∠dce > ∠dcb gives ∠cde < ∠cdb, and Lemma 3 gives ∠dce + ∠cdb > 120. On the side of a and f, ∠cdf > ∠cda gives ∠dcf < ∠dca, and ∠dca + ∠cdf > 120. The sum is ∠ace + ∠bdf > 240. In the same way, with ef instead of cd, ∠ceb + ∠afd > 240. With (2) and (3), the eight angles of the convex quadrilaterals aceb and afdb have a sum > 120 + 120 + 240 + 240 = 720. But it is 720. ∎

**Lemma 6.** A short segment ab is crossed by at most two short segments.

*Proof.* Suppose three cross it. Any two have a common endpoint (Lemma 5). Three segments that pairwise have a common endpoint form a triangle or have a point in common; a line that contains no vertex of a triangle meets at most two of its sides, so the three segments are zw₁, zw₂, zw₃, with rays in this order from za to zb. By Lemma 1, ∠w₁zw₂, ∠w₂zw₃ > 30 and ∠azb < 120. If |za|, |zb| < √3, then ∠azb > 4 · 30, a contradiction. If |za| ≥ √3 > |zb|, then ∠azb > 3 · 30, so ab is the longest side of the triangle azb, but |ab| < √3 ≤ |za|; likewise with a and b exchanged. If |za|, |zb| ≥ √3 > |ab|, then ∠azb < 60, but it is > 60. ∎

**Lemma 7 (no 4-cycle).** There are no four short segments e, e′, g, g′ such that each of e, e′ crosses each of g, g′.

*Proof.* Suppose there are. By Lemma 5, e = pq, e′ = pq′, g = yx, g′ = yv. Let O, O′ be the points of e, e′ on g; O ≠ O′. Choose the names of q and q′ so that O is between y and O′, and let W, W′ be the points of e, e′ on g′. The line of e meets the line of e′ only at p, which is not on the segment O′W′. So the line of e, which enters the triangle yO′W′ at O, leaves it through the interior of yW′. Hence W is between y and W′: from y, both g and g′ meet e first and then e′. By this symmetry between g and g′ we can choose the names of x and v so that e′, from p, meets g′ first and then g. By the same argument with p instead of y, e also meets g′ first and then g. The figure is now symmetric under y ↔ p, x ↔ q′, v ↔ q (which exchanges g with e′ and g′ with e). The six points are distinct, because segments that cross have no common endpoint and x ≠ v, q ≠ q′.

*Angles at x and q′.* W′ is between p and O′, so v and p are on the same side of g, and q, q′ are on the other side. ∠xyv < ∠xyp, since the ray yv meets the segment O′p. v is not in the triangle yxp, by Lemma 2 for g, e′; so ∠yxv > ∠yxp, the segments yv and xp cross, and Lemma 3 with base yx gives ∠pyx + ∠yxv > 120. For q and q′, Lemma 4 applies to g, crossed by e and e′. If ∠xyq′ > ∠xyq, then yq′qx is convex with boundary order y, q′, q, x, and since O is between y and O′, the segments Oq and O′q′ would cross; but e and e′ meet only at p. So ∠xyq > ∠xyq′, and Lemma 3 gives ∠xyq + ∠yxq′ > 120. As e crosses g, ∠pyx + ∠xyq = ∠pyq < 120. Therefore

  X := ∠yxv + ∠yxq′ > 120.

Moreover ∠yxq′ + ∠yxp = ∠pxq′ < 120, as e′ crosses g, and ∠yxv − ∠yxp = ∠pxv < ∠yxv < 120. So 120 < X < 240, and X is the angle from the ray xv through xy to the ray xq′. By the symmetry, the angle Q from the ray q′q through q′p to the ray q′x also satisfies 120 < Q < 240.

*|vq| > 2.* Let u be the unit vector from x to q′. The component of x − v along u is −|xv| cos X > 1/2, that of q′ − x is ≥ 1, and that of q − q′ is −|q′q| cos Q > 1/2.

*|vq| < 2.* The short segments yv and pq cross, so ypvq is a convex quadrilateral with these diagonals, and |yp| + |vq| < |yv| + |pq| < 2√3. If |yp| ≥ √3, then |vq| < √3. If |yp| < √3, Lemma 3 with base yp gives ∠pyq + ∠ypv > 120, and both angles are < 120 by Lemma 1(a). The angle between the vectors q − y and v − p is |∠pyq + ∠ypv − 180| < 60, so (q − y)·(v − p) > 1/2. From the identity

  |vq|² = |yv|² + |pq|² − |yp|² − 2(q − y)·(v − p)

we get |vq|² < 3 + 3 − 1 − 1 = 4. Both cases contradict |vq| > 2. ∎

## 4. The crossing graph

Let K be the graph whose vertices are the short segments that are crossed by a short segment, with two of them adjacent if they cross. By Lemmas 5–7, K has maximum degree 2, no triangles and no 4-cycles. So its components are paths with s ≥ 2 vertices and cycles of length ≥ 5.

In every component C choose a set A_C of pairwise non-adjacent vertices: in a path e₁, …, e_s the e_i with i odd; in a cycle of length s a set of ⌊s/2⌋ non-adjacent vertices such that every other vertex is adjacent to one of them. Let N_C be the rest. A and N are the unions of all A_C and N_C. Let H be the set of the short segments that are in A or are not crossed by a short segment. No two segments of H cross, and every segment of N crosses a segment of A.

**Lemma 8 (sides).** Let the short segments g = xy and e = pq cross, and let a segment f between two points of X cross the side xp of the quadrilateral xpyq. Then f crosses g or e. If f is short, then either f crosses g and has the endpoint q, or f crosses e and has the endpoint y.

*Proof.* Let O be the crossing point of g and e. f enters the triangle xpO through an interior point of xp. By Lemma 2 it has no endpoint in the triangle except possibly x or p, which is impossible since f meets the line xp only once. So it leaves through xO or pO at a point different from x and p, and crosses g or e. Let f be short. f is neither g nor e, since these have an endpoint on xp. If f crosses g, then f and e have a common endpoint by Lemma 5. It is not p, since f meets the line xp at an interior point of xp. So it is q. The other case is symmetric. (By Lemma 5 f does not pass through O.) ∎

Let g = xy ∈ A. We call the endpoint x *good* for g if there is a short segment e = pq that crosses g such that neither xp nor xq is crossed by a short segment. Otherwise the pair (g, x) is *bad*.

**Lemma 9.** (a) If g has degree 2 in K, both endpoints are good. (b) If g has degree 1 and its neighbour has degree 1, both endpoints are good. (c) If g has degree 1 and its neighbour has degree 2, at most one endpoint is bad. Consequently the number b_C of bad pairs with g ∈ A_C is 0 for a cycle and for a path with s = 2, at most 1 for a path with s ≥ 4 even, and at most 2 for a path with s odd. In all cases

  |N_C| ≤ (3/2)|A_C| − (3/4)b_C.  (4)

*Proof.* (b), (c) Let e = pq be the only short segment that crosses g = xy. If a short segment f crosses xp or xq, then by Lemma 8 f crosses e and has the endpoint y. If a short segment f crosses yp or yq, it crosses e and has the endpoint x. In both cases f ≠ g is the second neighbour of e. This proves (b). In (c) f is unique, and it does not contain both x and y.

(a) Let g be crossed by pq and pq′ (Lemma 5) at O and O′. By symmetry it is enough to treat the endpoint x such that O′ is between x and O. We show that x is good because of e′ = pq′. Suppose that a short segment f crosses xp or xq′.

If f crosses g, then f = pq =: e, since f ≠ e′. By Lemma 8 for g, e′, f crosses xp and contains q′, which is false for e, or f crosses xq′ and contains p. But x and q′ are on the same side of the line pq: both are on the side of O′. So e does not cross xq′.

So f crosses e′ and has the endpoint y, f = yv. Let W be the point of f on e′; W ≠ O′. e = pq has the point O on the side yO′ of the triangle yO′W, and the line of e meets the line of e′ only at p, which is not on O′W. If W is between O′ and p, then p is outside the triangle, on the same side of g as W. So the part Op of e leaves the triangle through the interior of yW, and e crosses f. Then e, e′ both cross g and f, against Lemma 7. If W is between O′ and q′, then q is on the same side of g as W. The part Oq of e leaves the triangle through the interior of yW, which contradicts Lemma 7 as before, or q is in the triangle yO′W. This triangle is contained in the quadrilateral ypvq′ of the crossing short segments f and e′, and it contains none of its vertices except y; q ≠ y because e crosses g. This contradicts Lemma 2.

*Consequence.* The bad pairs come from vertices g ∈ A_C of degree 1 in a path with s ≥ 3, that is e₁, and e_s if s is odd. For (4): s = 2: 1 ≤ 3/2. s = 2j ≥ 4: j ≤ 3j/2 − 3/4. s = 2j + 1 ≥ 3: |A_C| = j + 1, |N_C| = j ≤ 3(j + 1)/2 − 3/2. Cycle of length 2j ≥ 6: j ≤ 3j/2. Cycle of length 2j + 1 ≥ 5: |A_C| = j ≥ 2, |N_C| = j + 1 ≤ 3j/2. ∎

## 5. Proof of Theorem 1

If X is collinear, only consecutive points can be at distance < 2, so there are at most n − 1 ≤ (9n − 21)/2 short pairs (n ≥ 3; for n = 3, 2 ≤ 3). Let X be not collinear, and let h ≥ 3 be the number of points of X on the boundary of the convex hull.

**The triangulation.** Let L be the set of all segments xp and xq that occur in the definition of "good", one choice of e for every good pair (g, x). They are not crossed by short segments. No point of X is interior to them, by Lemma 2. Two segments of L do not cross: by Lemma 8 a segment that crosses xp crosses the short segment g or e, and segments of L are not crossed by short segments. So H ∪ L is a set of pairwise non-crossing segments. It is contained in the edge set of a triangulation of the convex hull that uses all points of X. Let D be the edge set of such a triangulation with the smallest total length. Then |D| = 3n − 3 − h.

A segment of N crosses one of A ⊂ H, so it is not in D. Hence every edge of D that is not in H is *long* (length ≥ √3). Let m be the number of long edges of D. The number of short pairs is

  E = |H| + |N| = |D| − m + |N|.  (5)

**Claim A.** For every long edge l of D, at most one triangle of D that contains l has an angle ≥ 120 opposite to l.

*Proof.* Suppose l = uv is in the triangles uvw and uvw′ and both angles opposite to l are ≥ 120. First let l ∉ L. In the quadrilateral uwvw′ the angles at u and v have sum ≤ 120, so it is convex. Points that see uv under an angle > 90 are in the open disk with diameter uv, so |ww′| < |uv|. Replacing uv by ww′ gives a triangulation that contains H ∪ L and is shorter, a contradiction. Now let l = xp ∈ L, because of g = xy ∈ A and e = pq. Let xpb be the triangle of D on the side of l that contains the quadrilateral xpyq. As xy ∈ D, the ray xb is in the angle ∠pxy, and it can be the ray xy only if b = y. If b = y, then ∠xyp < ∠pyq < 120. If b ≠ y, then b is not in the quadrilateral, so the segment xb crosses e. So ∠xbp < ∠pbq < 120 by Lemma 1(a). ∎

**Counting at a point.** Let S = D \ A. For x ∈ X let d_x be the number of edges of S at x, b_x the number of bad pairs (g, x), and T_x the number of triangles of D with an angle ≥ 120 at x.

*Claim B.* d_x + b_x + T_x ≥ 4 if x is an interior point of the convex hull, and d_x ≥ 2 if x is on its boundary.

*Proof.* Let x be an interior point. Call the edges of S at x and the g ∈ A with (g, x) bad the *kept* edges. If x is good for g = xy ∈ A because of e = pq, then xp and xq are in L ⊂ D and are not crossed by short segments, so they are in S; they are kept edges on both sides of g, and ∠pxq < 120. So there is at least one kept edge, and the angle between two consecutive kept edges is either < 120 or the angle of a single triangle of D, which is < 180 and is counted in T_x if it is ≥ 120. (A single kept edge is impossible, since the angle would be 360.) With κ = d_x + b_x kept edges, 360 < 120κ + 60T_x ≤ 120(κ + T_x), so κ + T_x ≥ 4. If x is on the boundary of the hull, the two boundary edges at x are in D and are crossed by no segment between points of X, so they are in S. ∎

Let T = ΣT_x and b = Σb_x = Σb_C. An angle ≥ 120 is opposite to a side of length ≥ √3 (Lemma 1(a)), so by Claim A T ≤ m. The sum of Claim B over all points gives

  2(|D| − |A|) ≥ 4(n − h) − b − m + 2h, so |A| ≤ |D| − 2n + h + (b + m)/2 = n − 3 + (b + m)/2.

By (4), |N| ≤ (3/2)|A| − (3/4)b ≤ (3/2)(n − 3) + (3/4)m. With (5),

  E ≤ 3n − 3 − h − m + (3/2)n − 9/2 + (3/4)m ≤ (9/2)n − 15/2 − h ≤ (9n − 21)/2,

as h ≥ 3. For t < √3, E_t(X) ≤ E, so M(t) ≤ 9. ∎

**Remark.** Equality in the main terms needs almost only complete pentagons (5-cycles of K: five points with all ten distances < √3) and triangles, with four of these cells at almost every point. A quadrilateral with two crossing diagonals already loses 1/2. In the 9-point set there is one quadrilateral for four pentagons. We listed all tilings of the torus with four cells (triangles, quadrilaterals, pentagons) at every point, at most 17 points per period and more than 4/9 pentagons per point, and also those with 18 and 20 points and no quadrilateral. A numerical minimisation with a few random starts found none that fits with t < √3. This is numerical evidence only, and the code of the search is not in the repository. It suggests, and does not prove, that M(t) = 80/9 just below √3.

## 6. Sources

* [A] D. Seijo with Claude, *Erdős problem 662: the threshold function M(t) up to the golden ratio*, submission qctkvu on erdosproblemaday.com, December 2026.
* [C] P. Chojecki, note on Problem 662, April 2026 (definition of M(t); M = 6 on [1, √2), M ≥ 8 on [√2, √3)).
* [S] A. Skibinsky, S. V. Buldyrev, A. Scala, S. Havlin, H. E. Stanley, *Quasicrystals in a monodisperse system*, Phys. Rev. E 60 (1999), arXiv:cond-mat/9905244.
* [AK] E. Ackerman, B. Keszegh, *The maximum size of adjacency-crossing graphs*, arXiv:2309.06507 (abstract read).
* [KU] M. Kaufmann, T. Ueckerdt, *The density of fan-planar graphs*, arXiv:1403.6184 (abstract read).
* [Cs] G. Csizmadia, *The multiplicity of the two smallest distances among points*, Discrete Math. 194 (1999), 67–86.
* [BDP] L. Bétermin, L. De Luca, M. Petrache, *Crystallization to the square lattice for a two-body potential*, arXiv:1907.06105 (range √2; M(√2) = 8).
