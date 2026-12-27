# Erdős Problem 662: pairs at distance less than √3

For a finite plane set X with minimum distance at least 1 let E_t(X) be the number of pairs at distance at most t, and let M(t) be the largest asymptotic average degree 2E_t(X)/|X| (the repaired form of the problem in Chojecki's note of April 2026).

- By hand: n ≥ 3 points have at most (9n − 21)/2 pairs at distance less than √3, so M(t) ≤ 9 for all t < √3. Before, 10 (t < 1.6825) and 11 were known to us; the theorem of Ackerman and Keszegh on adjacency-crossing graphs together with Lemma 5 gives 10 on the whole range.
- By an exact finite check: M(t) ≥ 80/9 for t ≥ 1.7207 and M(t) ≥ 62/7 for t ≥ 1.6869. So the value 44/5 at the golden ratio does not persist up to √3, and the five-particle crystal of Skibinsky et al. (1999) is not a state of least energy for ranges in [1.7207, √3).

This is a partial result: M(t) is not known exactly between the golden ratio and √3.

Files: `PROOF.md` (complete proof), `body.md` (summary), `src/crystals.json` (the two periodic sets, integers), `src/check_crystals.py` and `src/check_block.py` (two separately written exact checks), `src/test_lemmas.py`, `src/test_counting.py` and `src/test_counting2.py` (floating-point tests of the hand proof; the last one was written by the referee), `NOTES.md` (sources, searches, failed attempts), `logs/`.

Run `./run_all.sh` (Python 3, standard library only, about three minutes on one core). It exits non-zero if a check fails. Set `PYTHON` to choose the interpreter.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
