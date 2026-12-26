# The conditional counterexample also holds with zero coupling means

The [main proof](PROOF-4159.md) uses independent Gaussian couplings on every cluster with nonzero mean on the strong in-layer bonds. Here we give an alternative with **every coupling centered** and with the required independent Gaussian component on every nonempty finite set. The strong pair laws in this variant are skewed mixtures of two Gaussians. Both the main theorem and the [arbitrary countable depth theorem](TOWER-4159.md) hold.

## 1. Centering the strong bonds

Use the same notation as in the main proof. Fix \(p=\exp(-K^2)\), and, independently of the \(G_A\)'s, take iid Bernoulli variables \(\xi_e\) of parameter \(p\) on \(e\in E\). Set
\[
       J_e=K(1-p^{-1}\xi_e)+g_e\quad (e\in E),\qquad
       J_A=g_A\quad(A\notin E).
\]
Then \(\mathbb E J_A=0\) for every \(A\). The first absolute moment of the new part on a strong edge is \(2K(1-p)\). Even its second moment is finite, though large. Independence, translation invariance in law and all summability conditions persist. The sign identity in Section 5 is unchanged since a whole-layer sign change preserves every pair in \(E\).

Call an edge of \(E\) marked when \(\xi_e=1\). Almost surely all clusters of marked edges under ordinary vertex adjacency are finite. Indeed the chance of a marked simple path of length \(n\) starting at a specified site is at most \((2m p)^n\). The countable union over starting sites suffices.

In all the log partition ratios of Section 3 condition on these marks, keeping the new strong part fixed and changing only the signs of the centered Gaussian terms. The conditional concentration proof and the simultaneous estimate (5) are unchanged and uniform in the marks. The random activation and two-sample exchange in Section 4.1 also apply unchanged since all strong edges are always retained, regardless of sign.

## 2. Modifying a flip to avoid every marked edge

Consider one of the single contours or two-sample chains in Section 4.2 of the main proof, with original sets \(U^r\), total cut size \(Q\) and active cost \(L\). Fix a dyadic \(T\) with \(T/2<Q+L\le T\). For each sample let \(D^r\) be the vertices of all clusters of marked edges which contain an edge of \(\partial_E U^r\). Let \(s\) be the number of distinct marked edges in the union of all those clusters across the samples. Use the modified sets
\[
                           V^r=U^r\setminus D^r .
\]
Each is still inside the appropriate box even if some marked clusters cross the boundary. No marked edge crosses its cut. Indeed, any component containing an old marked cut edge has been entirely removed, and membership is unchanged throughout every other marked component.

There are at most \(4s\) vertices in the \(D^r\)'s summed over the two samples, counting a vertex again if necessary in the other sample. Hence
\[
       \sum_r |\partial_E U^r\triangle\partial_E V^r|\le 8m s .
\]
On the event of interest the original \(Q\) cut edges are all defective. Among the new cut edges at least \(Q-8m s\) are retained original ones. At most \(8m s\) extra edges need be charged with the worst possible sign. The improvement of the non-Gaussian exponent by the modified flips is at least
\[
                             2K(Q-16m s).
\]
This estimate never charges the large magnitude of a marked coupling. The flip is fixed given the old sets and marks, hence injective. With the notation of (8) of the main proof the probability of the original defect event at fixed disorder is at most
\[
                   \exp\!\left[-2K(Q-16m s)+\sum_r X^r_{V^r}\right].
                                                                        \tag{1}
\]

## 3. Counting marked clusters and finishing the bound

For the original chains there was a nearest-neighbor walk of length \(C_0 T\) from the root visiting an endpoint of every cut edge. Add excursions from these endpoints through all the selected marked clusters. For a cluster with \(b\) edges one can traverse its vertices and return in at most \(2b\) steps using a spanning tree. Consequently a walk of length at most \(C_0 T+2s\) visits all the relevant marked vertices. In particular it also visits an endpoint of every modified cut edge.

Fix \(\delta=1/(512m)\). The probability that *any* chain in this cost class has \(s>\delta T\) is at most
\[
                  \sum_{s>\delta T}\exp(C(T+s))p^s
                              \le C e^{-cK^2 T}                       \tag{2}
\]
for sufficiently large \(K\). Indeed the walk just described has at most exponentially many choices in \(T+s\). At each visited site there are only \(2m\) directions in which to record incident marked edges. This codes the required collection of \(s\) distinct edges at the displayed cost, and those edges are simultaneously marked with probability \(p^s\). This union bound does not condition on the spin event that led to the walk.

On the complement of (2) one has \(s\le\delta T\) for every chain. The modified cuts have size at most \(2T\) and the new walks have length \(O(T)\). Apply (5) of the main proof at cost \(2T\) with a sufficiently large fixed walk constant and with \(A\) a sufficiently small fixed multiple of \(K\). Except on a disorder set of probability at most \(C e^{-cK^2 T^{(m-2)/(m-1)}}\), each \(X^r_{V^r}\le KT/16\), simultaneously. The error in (1) from the modified cut is at most \(32m K\delta T=KT/16\).

It remains to count the original choices of \(U^r\)'s and the distinct required active sets, exactly as in Section 4.2. The modified sets are determined by the original ones and the marks. Given the marks, the Gaussian variables are still independent, so the activation bound (10) becomes
\[
                  \exp[-2KQ+3KT/16-(K-\log4)L].
\]
With \(Q+L>T/2\) this still dominates the exponential counting cost for large \(K\). Summing the bounds over \(T\) proves the same connection and wrong-sign estimates, with possibly different constants tending to the same limits.

Thus Lemma 1 of the main proof applies to this centered version. The limiting kernel is a function of the *observed* \(J\) alone and the prescribed signs since it is obtained by limits of ordinary finite-volume laws. The Bernoulli decomposition was only used for the probability estimates. The remaining arguments of both papers apply verbatim. \(\square\)

This version still uses anisotropic laws and a strong typical preference for ferromagnetic alignment within layers. It does not extend the result to identically distributed symmetric Edwards–Anderson bonds.
