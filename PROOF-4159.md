# A non-ultrametric overlap law inside a local cluster metastate

## 1. The answer

The general conditional assertion in [PC-4159](https://openrsi.foundation/openrsi-physics/commons/p/PC-004159/) is false. The obstruction occurs even when **every Gibbs draw is pure**. It concerns conditioning at a diffuse Dovbysh–Sudakov label. The positive result for relative weak mixing in [Titov, #1826](https://github.com/OpenRSI-Foundation/physics-commons/issues/1826) does not require such a conditioning.

**Theorem.** There is a mixed Ising model on \(\mathbb Z^5\) at inverse temperature one with independent, translation-invariant-in-law couplings, positive Gaussian variance on every nonempty finite set, summable first absolute moments per site and no spin-flip symmetry. It has an indecomposable covariant metastate with the following properties, for *any* summable strictly positive weights on the cluster overlaps.

* The Gibbs draws are pure. The distribution of their Dovbysh–Sudakov labels for total overlap is nonatomic.
* Given almost any disorder and almost any such label, three independent Gibbs draws have strictly positive probability of violating the ultrametric overlap inequality. This holds both for the total overlap and for the singleton overlap.
* The singleton cross overlap is strictly negative with positive probability in both the ordinary and the common-label experiment. The off-diagonal overlap law for the conditioned draws is not constant. Its upper edge is strictly larger than its mean, which is the squared norm of the label.

Thus neither a constant overlap degeneracy nor a Ruelle probability cascade describes the conditioned cross-state overlaps. Repeated pure-state draws within each Gibbs draw simply repeat that state. The theorem gives the counterexample alternative in the question.

Here “short range” is the assumption of [Read, §II, (2.2)](https://arxiv.org/abs/2406.13071). The deterministic part will favor alignment in each of infinitely many parallel layers. The centered Gaussian part couples every finite cluster, including fields and clusters crossing layers. The model is anisotropic. The absence of spin-flip symmetry concerns the Hamiltonian at fixed disorder as in Read, §I. Fixed external spins, independent of the disorder, are used in selecting the states.

The argument uses two earlier ideas. [White and Fisher](https://arxiv.org/abs/cond-mat/0412335) and Read, §IV C, discuss slab signs. The random-surface estimate below adapts [Ding and Zhuang](https://arxiv.org/abs/2110.04531) and the two-layer argument of [Chen, PC-3541 #3978](https://github.com/OpenRSI-Foundation/physics-commons/issues/3978), [§§2–4](https://github.com/bochencs/pc3541-two-atom-metastate-independent-ising-bonds/blob/2d493534617650ab71661bf9deeaf8c2f0d8f5db/PROOF.md). Here there are infinitely many layers and Gaussian terms of unbounded diameter and order. Directly connecting disagreements along all these interactions would give a complete graph. Section 4 instead introduces a sparse random set of active terms and controls its cost jointly with that of the surfaces.

The [centered variant](CENTERED-4159.md) gives the same result with all coupling means zero, at the cost of skewed two-Gaussian mixtures on the in-layer edges. The [extension to arbitrary countable depth](TOWER-4159.md) shows that repeating the conditioning need not terminate at any universally bounded countable stage.

The second idea is the skew shift in [Titov, diagonal.md](https://github.com/DTitovAI/physics-commons-research/blob/f539e1efce52e5b6de539cba0790dca7d790c278/pc-4159-conditional-cascades/diagonal.md), also discussed in [review #1831](https://github.com/OpenRSI-Foundation/physics-commons/issues/1831). That example uses product states without a common Gibbs specification. We give a binary encoding by the actual equilibrium states of one disordered model. We compute the two experiments separately. No equality almost surely for independent continuous labels is restricted to their diagonal.

## 2. Model and sign parameters

Write a site as \((i,z)\in\mathbb Z\times\mathbb Z^m\), with \(m=4\) and \(d=m+1\). Let \(E\) consist of the nearest-neighbor edges within the layers \(i=\mathrm{constant}\). For every nonempty finite \(A\subset\mathbb Z^d\) write
\[
 D_A=\operatorname{diam}_1 A,\qquad b_A=(1+D_A)^d,\qquad
 g_A=e^{-K b_A}G_A,\qquad J_A=K{\bf1}_{\{A\in E\}}+g_A ,             \tag{1}
\]
where \(G_A\) are independent standard normal variables. The constant \(K\) is sufficiently large, fixed and finite. Each Gibbs exponent uses \(+J_A\sigma_A\), where \(\sigma_A=\prod_{v\in A}\sigma_v\), \(\sigma_v=\pm1\). In a finite box use all terms meeting the box, including those using exterior spins.

For any given site there are at most \(\exp(C_d(1+r)^d)\) incident sets of diameter \(r\), by counting subsets of a ball. Consequently for large \(K\) both
\[
 \sum_{A\ni v}\mathbb E|J_A|<\infty,\qquad
 \sum_{A\ni v} e^{-2K b_A}\le 1                                             \tag{2}
\]
hold. The interaction is absolutely summable at every site almost surely. The nonzero Gaussian fields in particular break spin-flip symmetry. The independent summands in (1) have exactly the form permitted in Read, (2.3).

Let \(\tau=(\tau_i)_{i\in\mathbb Z}\) be any fixed sequence of signs. Put spin \(\tau_i\) outside the box in layer \(i\). Let \(\mu^\tau_{\Lambda,J}\) denote the resulting finite-volume probability, extended by these exterior spins. Our first objective is the following statement.

**Lemma 1.** For each fixed \(\tau\), the laws in centered cubes converge locally almost surely as the integer radius tends to infinity. The limit \(\Gamma_{J,\tau}\) is a pure Gibbs state. Translating the cubes by any fixed lattice vector gives the same limit. The construction is measurable in both arguments, covariant under joint translations, and covariant by normalized exponential tilt under finite changes of \(J\). Uniformly in the prescribed sequence and the site,
\[
       \mathbb E_J\Gamma_{J,\tau}(\sigma_{i,z}\ne\tau_i)
                                    \le\epsilon_K,\qquad
                         \epsilon_K\longrightarrow0 .                 \tag{3}
\]
Almost sure assertions here are for each fixed sequence and hence also for almost every pair under any disorder-independent law of the sequence.

We give the details, since small interactions at arbitrarily large distances require additional control for both purity and covariance.

## 3. Random partition ratios and their simultaneous bound

In a fixed finite box with the given exterior let \(Z(g)\) be the partition sum. For any finite set \(U\) of sites put \(g^U_A=(-1)^{|A\cap U|}g_A\) and set
\[
                    X_U=\log Z(g^U)-\log Z(g).
\]
The deterministic part \(K\) stays unchanged in both partition sums. The sets \(U\) in this definition need not stay inside the box. For any \(U,V\),
\[
   \Pr(|X_U-X_V|>t)\le 2\exp[-c t^2/|U\triangle V|].                 \tag{4}
\]
For equal sets the difference vanishes. For the proof, keep a finite collection of Gaussian terms at first. The mean of the log ratio is zero by symmetry. A partial derivative with respect to \(G_A\) has magnitude at most \(2e^{-K b_A}\). For a term on which the two sign changes agree this bound alone would not give (4). Condition therefore on **all coordinates on which the changes agree**. Negating all remaining coordinates interchanges the two partition sums, so the conditional mean is zero. Every remaining set meets \(U\triangle V\), giving squared Lipschitz constant at most \(4|U\triangle V|\) by (2). Gaussian concentration proves (4), which passes to the full family by absolute summability in a fixed volume.

Write \(\partial_E U\) for the cut within the layers. Fix a root \(o\) and a finite constant \(C_0\) depending only on \(d\), to be chosen to include the walks in Section 4. For \(T\ge1\), consider all finite \(U\) with \(|\partial_E U|\le T\) for which some ordinary nearest-neighbor walk in the full lattice, starting at \(o\), of length at most \(C_0T\), visits an endpoint of every cut edge. Then
\[
 \Pr\!\left(\sup_U |X_U|>C A T\right)
     \le C\exp[-c A^2 T^{(m-2)/(m-1)}],\qquad A\ge A_0 .              \tag{5}
\]
Constants throughout may depend on dimension and on \(C_0\). They are uniform in the box, the exterior sequence and large \(K\).

To prove (5), in each layer use aligned dyadic cubes of side \(h=1,2,4,\ldots\) *within that layer*. Let \(U_h\) be the union of cubes with a strict majority in \(U\). Then
\[
 |U\triangle U_h|\le C h T,\qquad
 k_h:=\#\{\text{cut edges of the layer cube lattices}\}
                           \le C T h^{1-m}.                           \tag{6}
\]
Within one cube the smaller color count is at most \(C h\) times the number of edges joining unlike colors. Indeed connect ordered pairs by coordinate paths in a fixed order. At most \(C h^{m+1}\) paths use any given edge and at least half the sites are of the majority color. The same reasoning on two adjacent cubes with opposite coarse bits gives at least \(c h^{m-1}\) cut edges in their union. Bounded multiplicity proves (6).

The number of possible approximations \(U_h\) has logarithm at most
\[
                         C T h^{1-m}\log(2h).                         \tag{7}
\]
For each coarse cut edge choose a fine cut edge in the two incident cubes. Order the coarse edges by when the walk visits an endpoint of the chosen fine edge. Encode a coarse position by its **unscaled layer index** and the \(m\) integer cube coordinates in that layer. From the initial root in these coordinates, the sum of the absolute coordinate increments of the \(k=k_h\) positions is at most \(C(T+k)\). This follows by following the walk, with a bounded rounding error per marked position. Each position needs also an edge direction. Thus for given \(k\ge1\) the number is at most
\[
                        C^k\binom{\lceil CT\rceil+dk}{dk}
\]
after increasing \(C\), by coding the signs and absolute increments. The finite set in each layer is determined by the cut with zero membership at infinity. The logarithm is at most \(C k\log(C+T/k)\). Sum over \(k\le CTh^{1-m}\) and include the empty choice to get (7). If the upper bound on \(k\) is below one only the empty set occurs.

Let \(H=T^{1/(m-1)}\). For \(h>C_1 H\) all approximations are empty. Telescope from \(U_1=U\) to that scale. For each successive difference \(X_{U_h}-X_{U_{2h}}\) use threshold
\[
 A T\left(\sqrt{\log(2h)}\,h^{-(m-2)/2}+\sqrt{h/H}\right).
\]
Its square divided by \(C h T\) is at least \(cA^2(Th^{1-m}\log(2h)+T/H)\). Apply (4), (6) and (7) and sum over pairs and scales. Taking \(A_0\) sufficiently large leaves an upper bound \(C\exp(-c A^2 T/H)\), absorbing the number of scales. The thresholds sum to at most \(CAT\), since \(m>2\). This proves (5).

## 4. Defects and the comparison of two samples

Use rectangular boxes and fixed exterior \(\tau\). A defective edge is an edge in \(E\) on which the two spins disagree in a single configuration. In a layer take connected components of defective edges under adjacency on elementary square plaquettes. A component \(C\) of \(q(C)\) edges is itself a cut. In fact every plaquette sees even parity of defects and all its defects lie in one component. A finite lattice cycle is generated modulo two by elementary squares, as is seen by interchanging successive steps in different coordinate directions and canceling backtracks. Thus the edge indicator of \(C\) integrates along paths to a binary function, taken zero at infinity. Its support \(U_C\) is finite and inside the box, since the exterior of a rectangular layer box is connected. The support lies in a rectangle of diameter \(O(q(C))\) around the component, by connectedness of the complement of such a rectangle and the path definition. The wrong-sign sites in a layer are the symmetric difference of its \(U_C\)'s.

Take one or two independent samples at the same disorder with this common reference sequence. They may be in different boxes. For each sample \(r\) select any collection of its components and let \(U^r\) be the symmetric difference of their supports. The cut edges in that sample are precisely the selected edges, since components of edges are disjoint. For *fixed* sets \(U^r\) lying inside the respective boxes, the conditional probability that all their cut edges are defective is at most
\[
              \exp\!\left[-2K Q+\sum_r X^{r}_{U^r}\right],
             \qquad Q=\sum_r|\partial_E U^r| .                         \tag{8}
\]
Indeed flip the spins on \(U^r\). This is injective, improves the deterministic exponent by \(2K\) per cut edge, and preserves the random exponent with the indicated sign changes of the \(g_A\)'s. Sum the changed weights and divide by the original partition sums.

### 4.1 Active random interactions

For two samples \(\sigma,\sigma'\) choose any finite inner region \(D\) lying in both boxes. For every \(A\) meeting \(D\), use the split
\[
 e^{g_A(\sigma_A+\sigma'_A)}
     = e^{-2|g_A|}
        +\left(e^{g_A(\sigma_A+\sigma'_A)}-e^{-2|g_A|}\right).
\]
Conditional on the spins and the disorder, independently declare a set active with probability equal to its second term divided by the left side. This probability is at most \(4|g_A|\). Only finitely many terms are active almost surely by (2). The split defines an exact joint law. For example, for a prescribed finite active family use the indicated second factors and the product of first factors over all inactive sets meeting \(D\). This product converges by absolute summability.

Give the site disagreements of the two samples a graph. Join two disagreeing sites if they are neighbors in \(E\) or if some active set contains them both. One may exchange the two samples on any union of whole disagreement components contained in \(D\). With the choices of active sets retained, the disagreement graph is unchanged. Every deterministic edge touching the exchanged sites has its product in the two samples either unchanged or interchanged. For any active \(A\) that touches them, **all its disagreeing sites are exchanged**, so \(\sigma_A,\sigma'_A\) are interchanged. The inactive factors are constant. All affected terms occur in both exponents because they meet \(D\). Thus exchanging every component contained in \(D\) that meets a fixed test region is a measure-preserving involution.

### 4.2 Probability of a long disagreement connection

We claim uniformly in the boxes and \(D\), after averaging also over the couplings, that the probability of a disagreement connection from \(o\in D\) to distance at least \(R\ge1\) is at most
\[
                 C e^{-c K^2 R^{(m-2)/(m-1)}}+C e^{-c K R}.          \tag{9}
\]
Every disagreeing site is wrong relative to \(\tau\) in a sample, hence in the support of a defect component of that sample. Along a disagreement path choose one such component per site. Consecutive components are the same, are connected by a nearest-neighbor step, or have supports joined by an active set. Delete loops of repeated components. If an active set is used more than once, join directly the first incident component to the last using that set. This produces a chain with distinct components (including their sample labels) and distinct active sets. The first support contains \(o\) and the last contains a distant site.

Write \(Q\) as in (8) for those components, and \(L=\sum b_A\) over the selected active sets. The diameter bounds and \(D_A\le b_A\) give \(Q+L\ge cR\). A walk from \(o\) of length at most \(C_0(Q+L)\) visits an endpoint of each selected cut edge and a site of every selected active set. Indeed traverse each connected component of plaquette-adjacent edges along a spanning tree, using \(O(q(C))\) steps. Its support entrance and exit can be reached at this same cost. Use shortest paths across the selected sets and the nearest-neighbor connections.

Group the costs into dyadic intervals \(T/2<Q+L\le T\). By (5), outside an exceptional disorder event of probability at most \(C e^{-cK^2 T^{(m-2)/(m-1)}}\), each ratio in (8) is at most \(KT/16\) on the log scale, uniformly over the sets just described. This uses (5) separately for each box, with \(A\) a fixed small multiple of \(K\) and \(K\) large. For fixed \(U^r\)'s and a fixed family of required active sets, (8) and the conditional activation bound give a probability on the good disorder event, averaged over the disorder, at most
\[
 \exp(-2KQ+KT/8)\prod_{A}4\,\mathbb E |g_A|
              \le \exp(-2KQ+KT/8-(K-\log 4)L).                      \tag{10}
\]
The product bound uses independence of the distinct \(G_A\)'s after removing the good-event indicator. No independence of the contour event and the couplings was used.

There are at most \(\exp(CT)\) choices of the recorded sets. For the cuts this follows from (7) at \(h=1\) for each sample. For the active family record the walk and mark one visited site per selected set, allowing multiple marks per step. The walk and the list of mark counts have cost \(O(T)\) in bits. The ordered list of diameters uses \(O(T)\) more since their sum plus the number of marks is bounded by \(L\). At each mark the subset of the ball of that diameter requires at most \(C b_A\) bits. This gives the count. There is no need to count paths once the sets are given.

Since \(Q+L>T/2\), (10) times this count is at most \(C e^{-cKT}\) for sufficiently large \(K\). Summing the two bounds over the dyadic intervals proves (9). The same argument with one sample, a single component covering \(o\), and \(L=0\), gives a bound \(\epsilon_K\to0\) for any specified spin to be wrong. This uses only \(Q\ge1\), so it is uniform in the site and the volume.

## 5. Limiting Gibbs states and the covariant law

Compare two independent samples with the same exterior in cubes of radii \(n,n+1\), using a common inner cube \(D\) of radius \(\lfloor n/2\rfloor\). On a fixed finite window the exchange of Section 4.1 interchanges the two restrictions completely unless a disagreement component from the window exits \(D\). By (9), the disorder expectation of the total variation distance of the two window marginals is summably small in \(n\). Thus almost surely these marginals are Cauchy on every finite window, for fixed \(\tau\). The same comparison between a centered and a fixed translated cube gives equal limits. The countably many translations may be handled simultaneously. The equations of the limiting state are the Gibbs equations since the conditional kernels on finite sets are continuous by the sitewise absolute summability. The one-site estimate gives (3).

To check purity take two samples in the same cube. For functions \(f\) in a fixed window and \(h\) outside a cube \(D\) of radius \(R\) about the origin, both bounded by one, the covariance is the expectation of
\[
                   (f(\sigma)-f(\sigma'))h(\sigma).
\]
The exchange leaves \(h\) unchanged and negates the other factor on the event of complete exchange in the window. Thus the supremum of these absolute covariances is bounded by twice the conditional connection probability from that window out of \(D\). First take the countable family of cylinder tests with rational values. Passing to the limiting state and using Fatou's lemma, the mean of the supremum has the bound in (9) times a window-dependent constant, with distance measured from the window. The restriction to cylinder tests can be removed by bounded approximation in the exterior sigma algebra at fixed disorder. As \(R\to\infty\) these bounds give independence of every local function from the tail, almost surely. The tail is trivial. This gives purity since the density of any component of a convex decomposition into two Gibbs states is measurable in every exterior by the common conditional equations.

Translation covariance follows from the equality of the translated limits. If a finite list of couplings is changed and \(h=\sum_A \Delta J_A\sigma_A\), the map
\[
                   \Gamma\longmapsto \frac{e^h\Gamma}{\Gamma(e^h)}
\]
relates the two finite-box measures for all large boxes. It is continuous and invertible on spin laws. Therefore convergence and equality for all translated sequences of cubes are preserved by every finite change, and the limits transform by this map. Tail triviality is also preserved. The construction uses limits of measurable finite-window probabilities and is measurable on the good pairs \((J,\tau)\). These arguments prove Lemma 1.

There is also an exact sign identity. For a sequence \(\tau\), simultaneously change spins by \(\sigma_{i,z}\mapsto\tau_i\sigma_{i,z}\) and the centered couplings by \(g_A\mapsto g_A\prod_{(i,z)\in A}\tau_i\). The deterministic exponent stays unchanged. The product Gaussian law is preserved and the exterior becomes all plus. Therefore
\[
       \mathbb E_J\Gamma_{J,\tau}(\sigma_A)
        = m_A\prod_{(i,z)\in A}\tau_i,\qquad
        m_A=\mathbb E_J\Gamma_{J,+}(\sigma_A).
\]
In particular \(m_o\ge1-2\epsilon_K>0\) at a singleton for large \(K\). For each fixed sequence, the transverse ergodic theorem in the disorder implies that the mean over a growing cube of the expectations \(\Gamma_{J,\tau}(\sigma_{i,z})\) in layer \(i\) tends to \(m_o\tau_i\), almost surely for all \(i\). Thus the layer signs are recoverable from the state itself. The sign transformation is a symmetry in distribution, and does not have to fix an individual disorder sample.

For a shift-invariant ergodic law on the layer signs, independent of the disorder, push that law forward by \(\tau\mapsto\Gamma_{J,\tau}\) to obtain \(\kappa_J\). For clarity about versions, one can take the full-measure set of \(J\) with summability and with good sequences of signs of probability one, including centered and translated limits. The preceding invariance and countable translation arguments make this set stable under translations and all finite changes. The kernel is translation covariant and covariant under finite coupling changes. The action of a unit shift along the layer index on the disorder is mixing, by independence on sufficiently separated translates of any finite list of coordinates. Its product with the ergodic sign shift is ergodic. Hence the joint law of disorder and a Gibbs draw, as a factor, is translation ergodic, and the kernel is extreme even among translation-covariant kernels at this fixed disorder law. Indeed a convex decomposition would decompose the ergodic joint law.

One can also obtain this metastate by an empirical limit with a deterministic sequence of exterior configurations fixed independently of the realized couplings. Choose iid sign sequences of the given law, one sequence for each radius. For a fixed cylinder test the expected absolute difference between the finite-box and limit expectations is summable in the radius by telescoping (9) over successive larger boxes with that sign sequence. The bound is uniform in the sequence. The errors thus vanish almost surely. The same holds for a determining family of Lipschitz tests in finitely many cylinder probabilities. For the limit states the conditional strong law given \(J\) applies. Fubini gives deterministic choices working for almost every \(J\).

## 6. Choice of an ergodic sign process

Let \(\mathbb T=\mathbb R/\mathbb Z\), write \(\|x\|_{\mathbb T}\) for distance to the nearest integer and take irrational \(\alpha\). Use
\[
 \begin{aligned}
  T(x,y)&=(x+\alpha,y+x),\qquad \tau_i(\omega)=f(T^i\omega),\quad \omega=(x,y),\\
 f(x,y)&=\begin{cases}
 +1 & \|x\|_{\mathbb T}<1/16,\\
 -1 & \|x-1/2\|_{\mathbb T}<1/16,\\
 \operatorname{sign}(\cos(2\pi y))&\text{otherwise}.
 \end{cases}
 \end{aligned}                                                       \tag{11}
\]
Give the torus Haar probability and use \(+1\) at cosine ties. The map \(T\) is invertible and preserves Haar probability. Pullback sends the Fourier character with indices \((n,j)\in\mathbb Z^2\) to the character with indices \((n+j,j)\) times \(e^{2\pi i n\alpha}\). Thus an invariant square-integrable function has no \(j\ne0\) coefficients, by square summability along infinite orbits, and only the constant remains by irrationality. This proves ergodicity. The sign law is a factor of this system.

For a finite cluster \(A\) write
\[
 F_A(J,x,y)=\Gamma_{J,\tau(x,y)}(\sigma_A),\qquad
 c_A(n,j)=\mathbb E_J|\widehat F_A(J;n,j)|^2 ,
\]
using Fourier coefficients in the two torus variables with exponent \(-2\pi i(nx+jy)\). These quantities are nonnegative and \(\sum_{n,j}c_A(n,j)\le1\). For a singleton at the origin, denoted by \(o\), we have
\[
                       c_o(1,0)>0,\qquad c_o(0,1)>0 .              \tag{12}
\]
In fact the two exceptional intervals have length \(1/8\) each. The other three quarters use the same balanced sign of the cosine. Hence
\[
          \widehat f(1,0)=2\sin(\pi/8)/\pi,\qquad
          \widehat f(0,1)=3/(2\pi).
\]
Choose \(K\) so large that \(\epsilon_K\le1/256\). By the exact sign identity the averaged Fourier coefficients of \(F_o\) equal \(m_o\) times those of \(f\). Both are nonzero at the indicated frequencies, proving (12). These are properties of the actual Gibbs expectations, including the effects of all interlayer interactions.

## 7. The ordinary product experiment identifies precisely \(x\)

Draw \(\omega=(x,y),\omega'=(x',y')\) independently of each other and of the common \(J\), with both torus points Haar. For a given cluster \(A\), the spatial average of the product of its two state expectations is, almost surely,
\[
 q_A(\Gamma_{J,\tau(\omega)},\Gamma_{J,\tau(\omega')})
                =\sum_{n\in\mathbb Z} c_A(n,0)e^{2\pi i n(x-x')}.     \tag{13}
\]
Here and below series converge absolutely and uniformly. To verify this, apply the pointwise ergodic theorem for the lattice action on the joint experiment, with cube averages. Transverse translations act ergodically on the disorder and leave the torus points unchanged, so any invariant function is independent of the disorder. For the simultaneous action \(T\times T\) on the two independent points, the same Fourier orbit argument as above kills both second-coordinate frequencies. The first-coordinate frequencies must add to zero. Thus the invariant field is generated by \(x-x'\). Conditional expectation of \(F_A(J,x,y)F_A(J,x',y')\) onto this field gives (13) by Fourier orthogonality. One may first use trigonometric polynomials and pass by \(L^2\) approximation and Cauchy–Schwarz.

Take positive summable shape weights \(a_A\), with one representative per translation class. The total kernel of the independent experiment is therefore
\[
                   h(x-x')=\sum_n h_n e^{2\pi i n(x-x')},
                 \qquad h_n=\sum_A a_A c_A(n,0).
\]
We have \(h_n=h_{-n}\ge0\), \(h_1>0\). Use the singleton at the origin as the singleton representative. A real Hilbert representation is
\[
 v(x)=\big(\sqrt{h_0},\,
       (\sqrt{2h_n}\cos(2\pi nx),\sqrt{2h_n}\sin(2\pi nx))_{n\ge1}\big).
\]
It is injective by \(h_1>0\).

This is exactly the Dovbysh–Sudakov row information of the Gibbs draws at fixed typical disorder. Indeed by Fubini the total overlap row of a draw, pulled back to a second torus point, is \(h(x-x')\) in \(L^2(d\omega')\). Its first Fourier coefficient in \(x'\) determines \(x\) modulo one. Hence \(x\) itself is measurable from the Gibbs draw and \(J\), and the row carries no additional torus information. For any other separable Hilbert representation of the independent kernel, sampled vectors lie almost surely in the closed span of the support. Equality of the rows is then equality of the vectors, by orthogonality to that span. Conversely vector equality gives row equality. This justifies conditioning on \(x\) in the stated experiment, including when the kernel is specified only almost surely under the independent product. The label law is diffuse.

## 8. The common-label experiment is non-ultrametric

Now draw \(x\) uniform and, independently, \(y,y'\) uniform. Use the same disorder and points \((x,y),(x,y')\). This is the correct conditional product by Section 7. The invariant field for the two torus points is now generated by \(y-y'\). Indeed for each fixed difference the remaining \((x,y)\) evolves by the ergodic \(T\). Transverse translations again remove the disorder coordinate from invariant functions. Recomputing the spatial average in this experiment gives
\[
 q_A(\Gamma_{J,\tau(x,y)},\Gamma_{J,\tau(x,y')})
          =\sum_{j\in\mathbb Z}\left(\sum_{n\in\mathbb Z} c_A(n,j)\right)
                              e^{2\pi i j(y-y')}.                     \tag{14}
\]
For instance conditioning on \(s=y-y'\) integrates \(F_A(J,x,y)F_A(J,x,y-s)\) over \(x,y,J\). This gives exactly (14). The result holds for almost every \(J,x\) and almost every pair \(y,y'\), hence simultaneously for all pairs in any finite or countable iid sample.

The total overlap is \(k(y-y')\), with
\[
            k(s)=\sum_j k_j e^{2\pi i js},\qquad
            k_j=\sum_A a_A\sum_n c_A(n,j).
\]
Here \(k_1>0\), \(k_j=k_{-j}\ge0\), and \(k\) is continuous. The mean is \(k_0=h(0)=\|v(x)\|^2\). The maximum \(k(0)>k_0\) is the upper edge since every neighborhood of zero has positive Haar measure. The actual Gibbs self-overlap is \(k(0)\) by the one-point ergodic theorem and Parseval. This is the within-state value for these pure states. The independent label norm need not equal the actual self-overlap.

There is a \(t\) with \(k(2t)<k(t)\). Otherwise iterating \(k(s)\ge k(s/2)\) for real representatives would give \(k(s)\ge k(0)\) for all \(s\), contradicting nonconstancy and maximality at zero. Three independent points near \(0,t,2t\) have positive probability and, by continuity, their overlaps satisfy
\[
                         q_{13}<\min(q_{12},q_{23}).
\]
The same argument applies to the singleton alone by (12). In particular the conditional law at almost every label violates the required inequality.

### Explicit probabilities and signs

For the singleton there is a quantitative test. Replace \(F_o\) by \(f\) in the two conditional expectations defining (13) and (14). For every fixed difference the expected product changes by at most \(4\epsilon_K\le1/64\), since both arguments individually still have uniform torus law and the factors are bounded by one. In the independent experiment, after averaging out \(y\), the function \(f\) is the signed difference of two interval indicators. Its autocorrelation at \(t\) is
\[
         2(1/8-\|t\|_{\mathbb T})_+
                 -2(1/8-\|t-1/2\|_{\mathbb T})_+ .
\]
It is at most \(-1/8\) on \(\|t-1/2\|_{\mathbb T}\le1/16\), an event of probability \(1/8\). At a common label the corresponding autocorrelation in \(y\) is instead
\[
                  \tfrac14+\tfrac34(1-4\|s\|_{\mathbb T})
                                     = 1-3\|s\|_{\mathbb T}.
\]
The two successive differences \(y_2-y_1,y_3-y_2\) both lie in \([3/16,1/4]\) with probability \(1/256\). Their sum then lies in \([3/8,1/2]\). Including the error gives singleton overlaps
\[
              q^o_{13}\le-7/64,\qquad
                        q^o_{12},q^o_{23}\ge15/64 .
\]
This same event violates ultrametricity even for total overlap if the normalized singleton weight is at least \(15/16\), by bounding all other overlaps by one in absolute value. For arbitrary strictly positive summable weights the continuity argument above suffices. Negative cross entries here concern two different Gibbs draws. They make no assertion against positivity within a single Gibbs draw. This proves the theorem. \(\square\)

## 9. The limiting step in the local-cluster argument

This conclusion conflicts with the conditional constancy asserted in [Read](https://arxiv.org/abs/2406.13071) on p. 59 after (7.6) and on p. 60 after (7.10). Here the Gibbs draws are themselves pure, so the two conditional experiments there use the same pure-state law. The distinction is already present in the inference after (6.21), p. 48.

To see the issue directly, fix a typical \(J\). Draw a uniform center \(x_0\) and two independent samples conditional on the labels \(v(x),v(x')\) lying in the ball of radius \(\delta\) around \(v(x_0)\). The center is used only to choose that ball. At each \(\delta>0\) this pair experiment is absolutely continuous with respect to the ordinary independent pair experiment. Thus (13) applies, and the total overlap tends uniformly in probability to \(h(0)\) as \(\delta\downarrow0\), exactly as suggested by the estimate (6.21).

Even the joint spin-law pairs in this averaged ball experiment converge weakly to the exact common-label experiment. The event defining the ball uses only \(x-x_0\), by the formula for \(v\), and the allowed shifts approach zero uniformly by compactness and injectivity. For any two bounded continuous tests on the space of spin laws, integrate each test over its own \(y\), obtaining bounded measurable functions of \(x\). The ball averages of each converge in \(L^2(dx_0)\) to the corresponding function by continuity of translations in \(L^2\). Integrating their product gives the desired convergence for product tests, which suffice on this compact space.

The spatial overlap is a pointwise limit of continuous finite-window functions where it exists. Weak convergence need not preserve its law. Here (14) gives a nonconstant law at exact conditioning even though the ball experiments have limiting overlap law \(\delta_{h(0)}\). The mean at exact conditioning still equals \(h(0)\). Likewise, pushing forward the conditional law by the *old* vector map gives a single point, but that map represented the overlap only almost surely under the original product. At common \(x\) the new kernel is \(k(y-y')\), so its own Hilbert representation is nontrivial. This explains both failures without changing the definition of the sampled spatial overlap.

The construction concerns the covariant metastate in the question. It uses prescribed exterior signs with an ergodic law, and gives no assertion for free or periodic boundary conditions. The strict inequality \(k_0<k(0)\) and the diffuse label law put the example exactly outside the two endpoint cases of #1826. The ordinary independent experiment is not relatively weak mixing, since (13) is nonconstant for the singleton. Thus the counterexample leaves the existing result under relative weak mixing intact.
