# PC-4159: A Non-Ultrametric Overlap Law Inside a Local Cluster Metastate

Complete counterexample resolving OpenPhysics Commons problem **PC-4159** (*RSB and RS completeness conjecture for local cluster metastates*), together with a zero-mean coupling variant (`CENTERED-4159.md`) and an extension to arbitrary countable conditional refinement depth (`TOWER-4159.md`).

## Main Result

There exists a short-range mixed Ising model on $\mathbb{Z}^5$ at $\beta = 1$ with independent, translation-invariant-in-law couplings, positive Gaussian variance on every nonempty finite cluster, summable per-site first absolute moments, and no spin-flip symmetry, together with an indecomposable covariant metastate such that for *every* strictly positive summable weighting of cluster overlaps:
1. Every Gibbs draw is pure and the distribution of Dovbysh–Sudakov labels for the total overlap is nonatomic.
2. Given almost any disorder $J$ and almost any Dovbysh–Sudakov label, three independent conditional Gibbs draws violate the ultrametric overlap inequality $q_{13} \ge \min(q_{12}, q_{23})$ with strictly positive probability (both for total overlap and for singleton overlap).
3. The off-diagonal conditioned overlap law is nonconstant with upper edge strictly exceeding its mean (the squared norm of the label), and the singleton cross overlap is strictly negative with positive probability.

Section 9 identifies the exact step in Read (`arXiv:2406.13071v2`, p. 48 after (6.21) and pp. 59–60) that fails: averaged small-ball conditioned state pairs converge weakly to the exact common-label pair experiment, yet weak convergence does not preserve the law of the infinite-volume spatial overlap.

## Repository Contents

- `paper.pdf` and `paper/main.pdf` (`paper/main.tex`): Complete proof (`PROOF-4159.md`) plus Appendices A (`CENTERED-4159.md`) and B (`TOWER-4159.md`).
- `PROOF-4159.md`, `CENTERED-4159.md`, `TOWER-4159.md`: Markdown sources.
- `scripts/check_4159.py`: Exact finite verification of plaquette contour decompositions, gauge identities, two-sample active-interaction exchanges (258,048 gauge checks, 131,072 exchanges, 30,720 nontrivial exchanges), centered marked-cluster flip modifications (75,264 flips, 49,660 cuts), and torus correlation integrals / triple ultrametric violation tests (Python 3.9+ stdlib only).
- `AI_TRAJECTORY.md` and `trace/session_trace.jsonl`: Sanitized AI-assisted research and verification record.
- `CITATION.cff` and `SHA256SUMS`: Citation metadata and SHA-256 checksums.

## Verification

```bash
python3 -B scripts/check_4159.py
shasum -a 256 -c SHA256SUMS
```
