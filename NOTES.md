# Notes, Problem 662 on (φ, √3)

## Labels
- Theorem 1 (upper bound 9): proved by hand. The programs test_lemmas and test_counting only test it.
- Theorem 2 (80/9 and 62/7): proved by an exact finite check, two programs.
- "80/9 is the value just below √3": numerical evidence only.

## Thresholds found numerically before the proofs (constrained minimisation, random starts)
- a short segment crossed by two vertex-disjoint ones: longest of the three ≥ 1.732051; three through one point crossing a fourth: 1.732051; three mutually crossing: 1.732051; 4-cycle of crossings: 1.817354. So the lemmas are sharp at √3 except the last one.
- paths of 4 or 5 crossings on distinct points need √3 as well. The proof does not use this.

## Search for the constructions
- Tilings of the torus by triangles, quadrilaterals and pentagons with four cells at each point; k points, p pentagons, q quadrilaterals, 2p + q = k; average 8 + 2p/k. Two enumerators agreed for k = 4, 8, 9. For each tiling the longest diagonal was minimised with all distances in the cells ≥ 1 (SLSQP, 1 to 60 random starts).
- Smallest t found: (k,p,q) = (9,4,1) 1.720680; (14,6,2) 1.686859; (12,5,2) 1.758165; (16,7,2) 1.763600; (11,5,1) 1.775281; (13,6,1), (17,8,1), (8,4,0), (16,8,0) 1.732051 = √3 up to rounding; (15,7,1) 1.765064; (12,6,0) 1.797736; (20,10,0) 1.782518; (10,5,0), (14,7,0), (18,9,0) above 1.82. The lists for (18,8,2) and (20,9,2) are incomplete (time limit); best 1.720680 and 1.758165.
- A Monte Carlo search with 5 to 10 points per cell did not find the 9-point set (it stopped at 76/9 for 9 points). The same weakness explains why the searches in our earlier note suggested 44/5.

## Failed attempts
- First target: M(t) = 44/5 on [φ, √3). False by Theorem 2.
- Upper bound 80/9 by a local rule "every pentagon with all diagonals short has a side in common with a quadrilateral or touches a defect": false for a single pentagon. Patterns of neighbours (T triangle, P pentagon) around one pentagon without quadrilaterals exist from t = 1.618 (PTPTT). A proof would need a rule that averages over larger patches.

## Sources opened
- Our earlier note (submission qctkvu) with its sources.
- Skibinsky et al., arXiv:cond-mat/9905244v2, whole text; reread for the passage on T = 0 (Section III, density 0.857, range b/a = √3, energies −4, −4 2/5, −4 1/3).
- 1337isnot1337/solved-conjectures, branch research, research/erdos-103: two notes on narrow pentagons (all-unit faces; other question, no bound on pairs below √3).

## Searches (27 December 2026)
- DataCite titles 2026: 662, pentagon with crystal/packing/distance, square well, golden ratio with distance, separated points, small distances, near-unit distances, crystallization, disk graphs, hard disks, hard-core, average degree, smallest distances, threshold function. Nothing on this interval. Works on the average degree of unit disk graphs in terms of the clique number (25077431, 25666772) are a different question (titles only).
- GitHub: all repositories with files on 662, with the list of all branches of AItoBit/erdos-662-proof (two branches, same files), firesh/jsp-000537-erdos-662-audit, przchojecki/agentic-erdos, ryantuck/erdos-ai, plasma-ai/erdos, 1337isnot1337/solved-conjectures (54 branches), lefttosolve2/open-math-agents (one branch name with 662, a merge branch), rjwalters/lean-genius (687 branches; mig/Erdos662Problem opened: triangular lattice counts and at most 6 unit neighbours, no bound on pairs below √3). No result file on t between φ and √3 found.
- Web search for square-well ground states at range √3 and for pairs below √3: only the paper of Skibinsky et al.
- The site page of Problem 662 lists only our submission.
- Found by the referee: github.com/CGandGameEngineLearner/goldbach-proofs, issue 7819, and the page on Problem 662 at starfleetmath.com. The referee read the issue and the first part of the page and saw no bound of this kind.

## Review before publication
A second Claude agent rederived the proof of Theorem 1 without these notes and found no gap. With its own programs it looked for counterexamples to every lemma (constrained minimisation: the thresholds are √3 for Lemmas 2, 3, 5, 6 and 1.8173 for Lemma 7) and tested the counting on 155,000 sets, among them about 3,700 with a flip as in Claim A, 14,800 long edges of L, and sets with collinear hull points, which our own test never reaches. That program is now `src/test_counting2.py`. Its best finite sets for n = 3, …, 16 have 3, 6, 10, 12, 15, 19, 22, 26, 29, 33, 36, 40, 43, 48 short pairs (heuristic lower values), all within (9n − 21)/2, with equality only at n = 3.
Corrections made after its report: the credits to Ackerman–Keszegh, Kaufmann–Ueckerdt and Csizmadia; the sentence on Skibinsky et al., who constructed the crystal and did not see it form in simulations; three ambiguous sentences in body.md; the remark that the search over tilings is not included.
