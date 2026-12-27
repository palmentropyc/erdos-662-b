**Statement.** For a finite plane set X with minimum distance at least 1 let E_t(X) be the number of pairs at distance ≤ t, and M(t) = limsup over n of the largest 2E_t(X)/n with |X| = n. This is the repaired form of the problem (Chojecki, April 2026). We treat t < √3. This is a partial result.

**Known.** M = 6 on [1, √2) (Chojecki). M = 8 on [√2, φ) and M(φ) = 44/5, where φ = 1.618… is the golden ratio (our submission qctkvu). On (φ, √3) we knew only 44/5 ≤ M(t) ≤ 10 for t < 1.6825 and ≤ 11 for t < √3. Ackerman and Keszegh (arXiv:2309.06507) proved that a straight-line graph in which any two edges that cross the same edge have a common endpoint has at most 5n − 11 edges; together with our lemma that two short segments which cross a third one have a common endpoint (see Method) this gives M(t) ≤ 10 for t < √3. For the two smallest distances 1 < d₂ of a set, with no distance between them, Csizmadia (Discrete Math. 194, 1999) proved at most 4.5n pairs; that is a different condition. Our earlier numerical searches suggested M(t) = 44/5 up to √3. The set with average 44/5 is a crystal of pentagons, rectangles and triangles constructed and studied by Skibinsky et al. (1999, arXiv:cond-mat/9905244). They compare three crystals and write that, at their density 0.857, it "should be the stable phase at T = 0".

**Result.**

1. A set of n ≥ 3 points with minimum distance ≥ 1 has at most (9n − 21)/2 pairs at distance less than √3. Hence **M(t) ≤ 9 for all t < √3**. (Proof by hand.)
2. **M(t) ≥ 80/9 = 8.888… for t ≥ 1.7207**, by a periodic set with 9 points per cell, and M(t) ≥ 62/7 = 8.857… for t ≥ 1.6869, by one with 14 points per cell. (Exact integer check.)

So 80/9 ≤ M(t) ≤ 9 on [1.7207, √3), and M(t) = 44/5 is false there. The 9-point set has energy −40/9 per particle for the square-well potential, below the −4.4 of the crystal above, and its density is 0.8706… > 0.857. So for ranges in [1.7207, √3) that crystal is not a state of least energy, also at density 0.857.

**Method.** Call a pair short if its distance is < √3.

* Main inequality: if aceb is a convex quadrilateral with all distances ≥ 1 and |ab| < √3, then the angles at a and b have sum > 120°.
* The quadrilateral of two crossing short segments contains no other point of X.
* With these two facts: two short segments that cross a third one have a common endpoint; no short segment is crossed three times; no two short segments both cross the same two others. The constant √3 is the right one here, because the triangular lattice violates the first two statements of this bullet when pairs at distance exactly √3 are included.
* So the crossing graph consists of paths and of cycles of length ≥ 5 (a 5-cycle is a pentagon with all diagonals short).
* We delete about half of every path or cycle, extend the rest to a triangulation of least total length, and count at every point. If all sectors at an interior point have angles < 120°, there are at least four of them. An angle ≥ 120° forces a long edge, and each long edge pays for at most one such angle. This gives 9n/2.
* The sets of part 2 were found by listing tilings of the torus by triangles, quadrilaterals and pentagons with four cells at each point and minimising the longest diagonal.

**How to check.** `PROOF.md` has all details. `./run_all.sh` (Python 3, standard library, about three minutes) runs two separately written exact programs for part 2: one lists all neighbours in the periodic set, the other counts pairs in finite blocks and takes second differences. It also gives both programs a wrong set, which they must reject. Three more programs, one of them written by the referee, test the lemmas and the counting on more than 50,000 finite sets in floating point; with 1.75 in place of √3 the last one must find violations. They are tests, not part of the proof.

**What is not ours.** The definition of M(t) and the values below √2 are Chojecki's. The pentagonal crystal and the physical question are from Skibinsky et al. M(√2) = 8 is due to Bétermin, De Luca and Petrache (arXiv:1907.06105). They announced a further paper on such potentials, which we did not find. Counting edges through crossings and triangulations is a standard technique for graphs with few crossings.

**Status.** Partial. M(t) is not known exactly on (φ, √3). We expect 80/9 just below √3: we found no tiling of the above kind with a larger average (all tilings with at most 17 points per cell, by numerical minimisation, which is evidence only; the code of this search is not in the repository). Searches of arXiv, DataCite and GitHub up to 27 December 2026 found no earlier bound on this interval. No human mathematician has checked the proof.
