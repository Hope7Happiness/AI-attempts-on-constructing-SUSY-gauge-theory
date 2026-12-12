# Original Wilson vacuum pressure with an explicit spatial boundary remainder

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), coordinated with #134. Existing gate C18, Wilson–Majorana. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, /root/wilson_dec09. Input main: 2dfa7aa14f60c34d65ca5c51d4eab31b473c1919. Date: 9 December 2026, Asia/Shanghai.

The new result extracts the actual infinite-spatial-volume vacuum density at fixed temporal period, with an explicit boundary remainder uniform in that period. It also constructs the joint zero-temperature and infinite-spatial-volume pressure at fixed bare parameters. It uses the original compact Wilson integral, one full adjoint Majorana field, the original negative exponent and antiperiodic time boundary, and its actual source normalization. It does not construct a continuum vacuum counterterm or identify the prescribed accumulated renormalization scalar.

## 1. The unchanged finite measure and the actual interpolation

Let \(Z_{N_t,L}(\beta,m)\) be the original canonical Wilson partition function on the spatial periodic cube of side \(L\ge3\), with even temporal period \(N_t\ge2\), \(\beta\ge0\), and \(m\ge0\). Every gauge Haar measure has mass one. The gauge weight is
\[
\exp\!\left[-\beta\sum_p
\left(1-\frac12\operatorname{tr}_{\mathbf2}U_p\right)\right],
\]
and the fermion weight is
\[
\exp\!\left[-\frac12\lambda^TCD_W(m)\lambda\right],
\qquad d_C\lambda=\frac{d\lambda}{\operatorname{Pf}(C)}.
\]
The full operator \(D_W\) and its temporal seam are exactly those in [the original current normalization](../stage30_20261124/wilson/ward/current_and_ward.md), equations (1)–(3), Git blob 05529a8a27a14f7d99d927dc5f1daac5a51e85f5. In particular the onsite coefficient remains \(m+4\) at a spatial boundary.

Choose any time-independent set of spatial bonds to cut. Multiply each selected spatial hopping and its reverse by the same real parameter \(s\in[0,1]\). Multiply the Wilson coupling of every plaquette containing one of these cut spatial bonds by \(s\), counting a plaquette only once. All temporal fermion hoppings, all temporal links, and the antiperiodic seam remain. This defines a single finite original Haar/Berezin integral at every \(s\).

The spatial weighted shifts have operator norm at most one, because they are a unitary transported shift followed by multiplication by numbers in \([0,1]\). At
\[
\kappa=\frac1{2(m+4)}\le\frac18,
\]
the full one-slice matrices of [the physical source-transfer theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md), Git blob 75324f1cb1179284b54652d2eb2dc8f16e2087a5, therefore still satisfy
\[
(1-6\kappa)1\le B\le(1+6\kappa)1,
\qquad \|A\|\le6\kappa.
\tag{1}
\]
The source theorem's proof needs precisely these bounds and its original charge relations; it does not need the weighted shifts to remain unitary. The coherent one-Majorana formula, all coincident source terms, and the temporal trace identity consequently hold throughout this interpolation. Nonuniform spatial plaquette weights are bounded positive multiplication factors. Each temporal plaquette kernel has a nonnegative Wilson coupling, so its character coefficients and convolution operator are nonnegative, also at zero coupling.

Thus there is one nonzero positive trace-class physical transfer operator at every \(s\), and the original thermal normalization is strictly positive. This statement does not factor a physical Hilbert space into independent gauge-invariant spaces.

The pointwise fine Pfaffian is also nonnegative on this interpolation. The Hermitian part of the full weighted Wilson matrix is at least \(m1\). For \(m>0\) it has no zero, and the original real charge symmetry fixes the Pfaffian sign by continuity from large positive mass. At \(m=0\) the nonnegative sign follows by continuity. The real weights preserve the same charge symmetry. This allows bounded real gauge insertions to be bounded under the actual normalized fine marginal, while zero-Pfaffian source coefficients remain in the full source functional.

## 2. A full spatial-bond estimate with all coincident source terms

The exact coherent source map of the cited theorem is linear and is not multiplicative at a coincident time. That distinction is retained here.

Its half-conjugated canonical fermion bound, after the original conversion \(\lambda=\sqrt{2\kappa}\,\chi\), is
\[
4\sqrt{\max\!\left\{
\frac{2\kappa}{1-6\kappa},
\frac{1+6\kappa}{2\kappa}\right\}}
=4\sqrt{m+7}.
\tag{2}
\]
The equality uses
\(2\kappa/(1-6\kappa)=1/(m+1)\) and
\((1+6\kappa)/(2\kappa)=m+7\), with \(m\ge0\).

For arbitrary full one-slice linear rows \(r\) and \(q\), split each row only for the calculation into its original coherent annihilation and creation parts. The exact bilinear source map has four terms. The annihilation–creation term is mapped with the original ordering; the creation–annihilation term is first moved past it with its Grassmann minus sign. The two equal-type terms retain their original order. Each term is bounded by \(16(m+7)\) times the corresponding two Euclidean row norms, by equation (2) and the exact source theorem's equation (8). Summing all four terms gives
\[
\begin{aligned}
\left\|\widehat{\lambda(r)\lambda(q)}\right\|
&\le16(m+7)
 (\|r_{\rm annihilation}\|+\|r_{\rm creation}\|)
 (\|q_{\rm annihilation}\|+\|q_{\rm creation}\|)\\
&\le32(m+7)\|r\|\,\|q\|.
\end{aligned}
\tag{3}
\]
The hat is the original complete local source map. Formula (3) is not the product of two independently mapped fields. All four terms, including their coincident contact, are included. This calculation does not remove a physical spinor or source coordinate.

For a cut spatial bond \(e=(x,i)\), the full derivative of its two Majorana hoppings is the single gauge-invariant bilinear
\[
\partial_s S_{\rm fermion,e}
=-\lambda_x^T
\left[\frac12C(1-\gamma_i)\otimes\operatorname{Ad}U_{x,i}\right]
\lambda_{x+i}.
\tag{4}
\]
The factor follows from the original outer \(1/2\) in the Majorana action: the reverse hopping equals the forward hopping after the full charge and Grassmann transposition. No reverse term is discarded.

The complete matrix between the two full twelve-coordinate fields in (4) has six singular values equal to one and six equal to zero, since \(C\) and \(\operatorname{Ad}U\) are unitary and \(\gamma_i\) is Hermitian with two eigenvalues of each sign. Its nuclear norm, meaning the sum of all singular values, is therefore exactly six. Applying (3) to a full singular-value factorization, and summing every term, proves
\[
\left\|\widehat{\partial_sS_{\rm fermion,e}}\right\|
\le192(m+7).
\tag{5}
\]
The factorization is only a norm calculation for the full bond insertion. It changes neither the measure nor its field content. The whole insertion (4) is gauge invariant and preserves the physical Hilbert space. The normalized trace estimate is applied to that whole operator, not to isolated colored rows. The physical Schatten bound from the source theorem now gives
\[
\left|\left\langle\partial_s S_{\rm fermion,e}\right\rangle_s\right|
\le192(m+7).
\tag{6}
\]

## 3. Exact cutting, factorization, and the boundary remainder

Each positive spatial bond belongs to at most six four-dimensional elementary plaquettes. The full gauge term satisfies
\[
0\le1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\le2.
\]
If \(n_{\rm cut}\) is the number of cut spatial bonds on one time slice, differentiation of the complete partition function and equations (5)–(6) yield
\[
\left|\partial_s\log Z(s)\right|
\le\bigl[192(m+7)+12\beta\bigr]N_t n_{\rm cut}.
\tag{7}
\]
The fermionic term uses the full source map. The gauge term uses the original nonnegative fine marginal proved in section 1. The finite integral and its derivative are continuous on \([0,1]\), and its normalization is strictly positive there, so integration of (7) is legitimate.

At \(s=0\), every cut spatial link occurs in neither the fermion action nor the gauge action. Its normalized Haar integral is one. All remaining terms stay within the connected spatial boxes. Their temporal links and holonomies remain independently integrated, with the same antiperiodic temporal boundary in each box. The complete Grassmann density factors before integration. Every box contains a multiple of twelve Majorana variables; exchanging whole box blocks in the Berezin orientation has sign plus one. The reference charge Pfaffian factors in the same order. Consequently the original integral has the exact equality
\[
Z(0)=\prod_{\rm boxes}Z_{N_t,\,\rm box}^{\rm open}(\beta,m),
\tag{8}
\]
where “open” removes only the spatial hoppings and plaquettes that leave that box and retains the onsite \(m+4\). Equation (8) is established directly in the original Haar/Berezin integral. It makes no assertion that constrained physical trace spaces factor.

Combining (7) and (8) gives the actual vacuum comparison
\[
\boxed{\displaystyle
\left|\log Z_{N_t,\,\rm full}
 -\sum_{\rm boxes}\log Z_{N_t,\,\rm box}^{\rm open}\right|
\le\bigl[192(m+7)+12\beta\bigr]N_t n_{\rm cut}.}
\tag{9}
\]
This is uniform in spatial volume and temporal period, at the fixed bare parameters in the statement. At exactly zero bare mass the coefficient is \(1344+12\beta\).

## 4. An actual extensive vacuum density

Define the finite normalized logarithms
\[
p_{N_t,L}=\frac{\log Z_{N_t,L}}{N_tL^3},\qquad
p^{\rm open}_{N_t,L}=\frac{\log Z^{\rm open}_{N_t,L}}{N_tL^3}.
\]
These are vacuum quantities; they do not normalize away any physical source coefficient.

Tile a periodic cube of side \(M\), where \(L\) divides \(M\), by open cubes of side \(L\). There are exactly \(3M^3/L\) cut spatial bonds, including the periodic closing interfaces. Equation (9) gives
\[
\left|p_{N_t,M}-p^{\rm open}_{N_t,L}\right|
\le\frac{3[192(m+7)+12\beta]}L.
\tag{10}
\]
For two arbitrary cube sizes, use any common multiple for \(M\) in (10). The resulting inequality makes the open-box sequence Cauchy. Therefore its finite limit exists; denote it by \(p_{N_t}(\beta,m)\). Taking larger and larger common multiples proves
\[
\boxed{\displaystyle
\left|p^{\rm open}_{N_t,L}-p_{N_t}\right|
\le\frac{3[192(m+7)+12\beta]}L,\qquad
\left|p_{N_t,L}-p_{N_t}\right|
\le\frac{6[192(m+7)+12\beta]}L.}
\tag{11}
\]
The second inequality also uses (10) at \(M=L\), which cuts exactly the three periodic wrap interfaces.

In particular the original finite canonical normalization has an extensive term with a certified remainder:
\[
\boxed{\displaystyle
\left|\log Z_{N_t,L}
  -N_tL^3p_{N_t}(\beta,m)\right|
\le6[192(m+7)+12\beta]N_tL^2.}
\tag{12}
\]
The density in (12) is defined by the same original interacting gauge–Majorana integral. It is not inferred from a separate pure-gauge pressure, an absolute value of a Grassmann-density norm, or the earlier derivative with respect to bare mass.

## 5. Zero-temperature pressure without an exchanged limit assumption

The exact canonical conversion is essential here. If \(\mathcal T_\chi\) denotes the original hopping-field transfer operator on the physical space, then the canonical transfer on a fixed spatial box is
\[
\mathcal T_\lambda=(2\kappa)^{-6V_s}\mathcal T_\chi,
\qquad
Z_{N_t}=\operatorname{Tr}_{\rm physical}\mathcal T_\lambda^{N_t}.
\tag{13}
\]
This is the original Berezin factor \(d\chi=(2\kappa)^{6V}d\lambda\), with \(V=N_tV_s\). It is kept in every pressure above.

For a nonzero positive trace-class operator, its positive eigenvalues satisfy
\[
\left(\sum_j\lambda_j^{N_t'}\right)^{1/N_t'}
\le\left(\sum_j\lambda_j^{N_t}\right)^{1/N_t}
\quad(N_t'\ge N_t\ge1).
\tag{14}
\]
For completeness, divide the eigenvalues by their \(N_t\)-norm. Each resulting eigenvalue lies in \([0,1]\), so its \(N_t'\)-power is at most its \(N_t\)-power; summing proves (14). Thus \(p_{N_t,L}\), and after (11) also \(p_{N_t}\), is decreasing with temporal period, including along the physical even periods.

A lower bound independent of \(N_t\) is obtained from one fixed open cube, for example side three. Its canonical positive transfer is nonzero, with positive operator norm. Its largest eigenvalue contributes to every trace, giving
\[
p_{N_t}\ge
\frac1{27}\log\|\mathcal T^{\rm open}_{\lambda,L=3}\|
 -[192(m+7)+12\beta].
\tag{15}
\]
Equation (15) uses the first bound in (11) and the largest eigenvalue; no volume-uniform spectral gap is assumed. The right side is finite at fixed \(\beta,m\). Therefore the finite limit
\[
p_\infty(\beta,m)=\lim_{N_t\to\infty,\ N_t\ \mathrm{even}}p_{N_t}(\beta,m)
\tag{16}
\]
exists. Since (11) is uniform in \(N_t\), every joint sequence \(L\to\infty\), \(N_t\to\infty\) at these fixed bare parameters has \(p_{N_t,L}\to p_\infty\). This conclusion uses the spatial error bound and monotone temporal limit, rather than exchanging unproved limits. No rate of the temporal convergence is claimed.

## 6. The same full blocked source law and the precise remaining gap

Every normalized physical Majorana block kernel integrates to one in all retained coordinates. Thus before any optional scalar extraction, its complete zero-source integral equals the original \(Z_{N_t,L}\) at every admitted depth. At \(m=0\), the [conditional valence tower](wilson_conditional_valence_tower_dec09.md) retains the original undivided source coefficients and proves its declared positive-valence-smear and bounded-gauge-spectator bounds after all gauge and fermion integrations in this same original normalization. Its connected source law has degree-zero coefficient zero; the extensive vacuum term is the actual degree-zero logarithm computed in (12). Ordinary unfiltered gluino sources and physical supercurrents remain in the underlying theory but are outside that tower's uniform estimate.

Consequently a complete retained-source generating function is the product of its unchanged original scalar normalization and its full normalized source polynomial. Combining the tower's coefficient norm bound with (12) does not introduce any ratio between distinct volume measures or independent absolute estimates of numerator and denominator. The entire scalar multiplies all coefficients together and cancels exactly from the physical normalized source ratio. This is the same measure and same blocking history, not a comparison with a separately selected mass ray.

If the prescribed induction extracts its already defined scalar \(v_{N,p}\), the exact statement supplied here is only
\[
\left|
\log\widehat Z_{N,p}+v_{N,p}
 -N_tL^3p_{N_t}(\beta,m)
\right|
\le6[192(m+7)+12\beta]N_tL^2.
\tag{17}
\]
The actual cancellation of \(v_{N,p}\) with that extensive density on a continuum trajectory remains to be proved. Equation (17) does not replace the prescribed scalar by a freely chosen counterterm.

The boundary constant must also be tracked on a moving bare-coupling family. For example, at \(m=0\), \(\beta_N=4\log N\), and spatial side \(L=N\), equation (11) gives exactly
\[
\left|p_{N_t,N}(4\log N,0)-p_{N_t}(4\log N,0)\right|
\le\frac{8064+288\log N}{N}.
\tag{18}
\]
This controls the boundary error only. It does not prove convergence of the varying density \(p_{N_t}(4\log N,0)\), a physical vacuum-energy subtraction, a negative critical-mass trajectory, or current source bounds.

The actual November pressure declaration was read in
[Massive/Pressure/Runs.lean](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean),
Git blob b12a6b350499b95c4c2f7d7b79d8650ce16da347. The `Budget` at lines 87–94 assumes its full extracted-integral complex upper bound, nonzero analytic scalar, and common-real-mass lower budget. The `pressure` theorem at lines 122–135 selects a common mass and raises the relative lower budget to power 21. This note does not claim to establish that donor budget or to select the prescribed supersymmetric mass. It instead proves the original Wilson real-measure boundary estimate and vacuum density above. No fresh Lean build is claimed.

The unchanged C18 clauses demand extraction and control of the extensive vacuum contribution in the same induction, inherited uniform normalized retained-source bounds after complete integrations, and exclusion of uncontrolled exponential volume losses in observables. Equations (12), (17) and the separate complete valence tower are distinct new finite-regulator suppliers for those clauses. All physical sources, critical tuning, the prescribed scalar cancellation and continuum uniformity are still required for completion. Only a separately reviewed default partial assessment is proposed. The preexisting bare-mass derivative bound and terminal scalar identity receive no duplicate credit.

The companion `check_wilson_spatial_pressure_dec09.py` was run with
`--source-root /workspace/scratch/5aff62b73364/wilson_dec09_input` and passed 148 exact assertions, including five immutable source audits. It checks the complete four-spinor, three-color bond matrix; a 48-coordinate antiperiodic thermal open-box Pfaffian and its cut factorization; the exact canonical Berezin factor \(4^{24}=281474976710656\) at \(m=0\); all retained and removed plaquettes in four four-dimensional cut geometries; and the rational constants and spectral-power inequalities. The recorded output is `wilson_spatial_pressure_check_dec09.json`. These are finite matrix, orientation and counting checks. The interacting pressure estimate and the infinite-volume assertions are the analytic proof above, not numerical extrapolations from those checks.
