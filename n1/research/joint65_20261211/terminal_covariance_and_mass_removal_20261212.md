# Actual terminal covariance and complete source mass removal

Human operator: Li Botao. Derivation of the two compositions below:
ChatGPT GPT-6 Astra Pro, /root/overlap_joint_covariance.
Input main: b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4, including
PR #516 at f4c35ec59924d5e5ec34046bad5876e7e05b7b20 and PR #511.
Workstream: overlap-adjoint-20261205, Issue #305.
This research packet requests no change to any ledger, criterion or score.

The new conclusions are the factor \(b^{-2}\) in the actual physical,
conditional terminal covariance and a larger simultaneous sea-and-source
mass-removal window. The massive Gram and terminal determinant bounds
used below already exist; they are explicitly credited. Neither
composition supplies massless source integrability or next-step admission.

## 1. Exact inputs and common scope

All source paths, contacts, charge matrices, spinors, gauge variables and
Berezin integrals are the original ones. Fine gauge links and spatial
spinors are periodic, temporal spinors are antiperiodic. Use the complete
smooth overlap collar, the positive Majorana orientation and
\[
D_m=m+(1-m)D,\qquad N=32b,\qquad b=3^j,\quad j\ge1,\qquad V=N^4.
\]
The ratio \(\beta/\log N\) belongs to a fixed compact subinterval of
\((0,\infty)\). The numerical whole-coarse covariance constants require
\(\beta\ge960^2\); uses of PR #516 are above its sufficiently-large
cutoff threshold on this same coupling interval.
The physical partition is \(Z_m=\int p(D_m)\,d\mu_\beta\). The source
map \(Q_b\) is the product of the actual successive tree averages, not a
different straight-path average. It satisfies
\[
Q_bQ_b^\dagger=1,\qquad Q_bC^{-1}Q_b^T=C^{-1},\qquad
c_b=(1-b^{-1})/2.
\]
The map \(Q_b\) is real: its entries are real adjoint rotations, the
spin identity and the original real thermal signs. Hence
\(Q_b^T=Q_b^\dagger\) in all determinant and real-part arguments.
The terminal rank \(r=12\cdot32^4\) is fixed. Every one of its coordinates
is retained. The \(12V\) original fine fermion coordinates are fully
integrated; no spectral mode is removed.

| Input | Immutable blob at the stated main |
|---|---|
| Original hierarchical map and all contacts, uv20_exact_blocking.md | f1c9be16f985bef85869c7c86f04981537aa3ca4 |
| Whole-coarse Haar and physical covariance, whole_coarse_haar_covariance_20261212.md | 811434d856895a272c14a55992e59a220797a380 |
| Complete conditional exterior logarithm, overlap_flat_fiber_finite_beta_20261212.md | a73d799a67e3dff80dea8e0c7196de57dd0de10a |
| New zero-mass pressure, overlap_full_pressure_dec12.md | 8bc165e0bf9b4ba6b79d799f3881e03383acb758 |
| New simultaneous tails, overlap_physical_tails_dec12.md | 92039632f5cde84b7544a7acff655c59e5091c05 |
| Prior complete mass-removal proof, ordinary_source_mass_and_crossing_tail.md | 934dbbc6b45c3bd443d4f9d7cc6b67a867bfbf7b |
| Prior massive terminal determinant bound, terminal_link_vanishing_mass.md | 42ac64bb7f334022a2483bfa0c0718c13972389f |
| Prior full massive Gram bound, pfaffian_gram_bound.md | e794fda16bf615a6487418078558eb755806045a |
| Exact terminal normalization criterion, terminal_normalization_equivalence.md | ef6705e3d242dbf45e254e813260a56b1f1575b1 |
| Exact terminal probability criterion, terminal_spectral_probability.md | 30c9097aafdba4f849a8025f04bd95fdcdf19177 |

The full paths and exact provenance are recorded in the companion receipt.
PR #516 attributes its pressure and tail proofs to OpenAI Codex GPT-6.
The whole-coarse source is the maintained GPT-6.2 derivation, with
GPT-6 Astra Pro integration and scope corrections.

## 2. The existing massive source estimate, with every contact

For \(0<m\le1\), the normalized fixed-field terminal source polynomial is
\[
\frac{Z_b(\eta;m;U)}{p(D_m(U))}
=\exp\!\left\{\frac12\eta^T
\left[c_b C^{-1}
 +b^{-1}Q_bD_m(U)^{-1}C^{-1}Q_b^T\right]\eta\right\}.
\tag{1}
\]
The sign is the original positive source contact for left-placed odd
sources. It follows by first integrating the complete normalized kernel
chain, then the fine Gaussian. In particular the source covariance is
not obtained by dropping \(c_b C^{-1}\).
For \(2k\) ordered field insertions, the field contraction is the
negative of the matrix in (1). Moving all \(2k\) left-placed odd
sources past their fields contributes
\((-1)^{(2k)(2k-1)/2}=(-1)^k\). Thus the source coefficient is
\((-1)^k\) times the corresponding ordered-field coefficient.
The checker verifies both conventions and this exact conversion.

Coisometry and \(\|D_m^{-1}\|\le1/m\) give
\[
\left\|c_b C^{-1}
 +b^{-1}Q_bD_m^{-1}C^{-1}Q_b^T\right\|
\le c_b+\frac1{bm}.
\tag{2}
\]
For \(2k\) ordered terminal rows collected in the original row matrix
\(F\), the complete Pfaffian Gram inequality therefore gives
\[
\left|\frac{I_J(U;m)}{p(D_m(U))}\right|
\le \left(c_b+\frac1{bm}\right)^k
       \sqrt{\det(FF^\dagger)}.
\tag{3}
\]
The statement includes dependent and coincident rows; odd degrees vanish
by the complete Gaussian integral. Integrating (3) against the same
positive physical probability introduces no vacuum pressure factor.
Bounded gauge spectators cost only their supremum norm.

For completeness, the same original full terminal top at mass \(m\) has
the exact determinant ratio
\[
\frac{T_{b,m}(U)}{p(D_m(U))}
=\left|\det\!\left[c_b1+
 b^{-1}Q_bD_m(U)^{-1}Q_b^T\right]\right|^{1/2}.
\tag{4}
\]
This is the determinant lemma for the existing source map; it is an
identity for the full fine Pfaffian. Positivity fixes the square-root
branch by the original orientation. No eigenvalue is discarded.

The half-overlap circle implies
\[
\operatorname{Re}D_m-D_m^\dagger D_m
=m(1-m)(1-D^\dagger D)\ge0,
\]
and, since \(m>0\),
\[
\operatorname{Re}D_m^{-1}-1
=(D_m^{-1})^\dagger
 [\operatorname{Re}D_m-D_m^\dagger D_m]D_m^{-1}\ge0.
\]
Thus the matrix in (4) has real part at least
\((c_b+b^{-1})1\). Its smallest singular value is at least that number
by Cauchy--Schwarz in its quadratic form. Equations (2) and (4) yield
\[
\left(\frac{1+b^{-1}}2\right)^{r/2}
\le\frac{T_{b,m}(U)}{p(D_m(U))}
\le\left(c_b+\frac1{bm}\right)^{r/2}.
\tag{5}
\]
The identical two bounds hold after integrating numerator and
denominator with the original gauge measure. For \(bm\ge1\), the upper
bound is at most \((3/2)^{r/2}\).
These massive bounds are credited inputs, with the sharpened lower
contact displayed explicitly; they are not presented as a new
massless theorem. At \(m=1\), both sides of (5) coincide.

## 3. New composition: \(b^{-2}\) in the physical terminal covariance

Use exactly the independent-copy law of section 5 of the whole-coarse
note. Draw the first coarse links and original fine frame variables from
their actual physical marginal at mass \(m>0\). Conditional on these
common values, draw the two complete hard configurations \(U,U'\)
independently. All later coarse links are fixed ordered products of the
shared first coarse links.

The first \(Q_3\) depends only on the common fine tree frames. Every
later average depends only on these shared coarse products. The actual
hierarchical composition therefore gives the exact equality
\[
Q_b(U)=Q_b(U').
\tag{6}
\]
This statement would not hold for an arbitrary replacement path system.
It holds for the original map without fixing additional gauge links.

For a fixed terminal row \(F_j\), the pulled-back full fine row has, at
each fine site in a terminal cell, norm \(b^{-2}\) times the norm of the
row at that cell's root. This is because the actual hierarchical entry
is \(b^{-2}\) times a unitary adjoint transport and the spin identity.
The scalar site profile is deterministic, even though all these
transports depend on the common coarse links and frames. Its squared
sum over fine sites is exactly \(\|F_j\|^2\), since each cell has
\(b^4\) sites.

Consequently the deterministic site envelope in (20) of the whole-coarse
note applies to this correlated row before taking expectation. No
independence between it and a hard endpoint is needed. The left
pulled-back row has norm \(\|F_i\|\). Both means in (1) contribute
\(b^{-1/2}\), while the common contact cancels in their difference.
Using the source notation
\[
\alpha=m/128,\qquad S=(1+2/\alpha)^4,\qquad
M_{\rm phys}=\frac{3072}{\beta}
\left(C+11000+\frac{6\log\beta}{V_c}\right),\qquad V_c=V/81,
\]
the exact proof of the whole-coarse estimate gives
\[
\begin{split}
&\mathbb E_{\rm phys}
\left|b^{-1}F_iQ_b
 [D_m(U)^{-1}-D_m(U')^{-1}]C^{-1}Q_b^TF_j^T\right|^2\\
&\quad\le
\frac{2048(1-m)^2S^2M_{\rm phys}}{b^2m^4}
\|F_i\|^2\|F_j\|^2.
\end{split}
\tag{7}
\]
Here \(C\) in \(M_{\rm phys}\) is the pressure constant from that
source; \(C^{-1}\) is the original charge matrix. This is their
existing distinction. The factor \(2048\) is unchanged. There is no
additional joint-row factor: this map is the single terminal
coisometry with the exact scalar profile just computed.

The conditional variance of each coefficient in (1), averaged over
the shared coarse links and frames, is one-half the right side of
(7). Under \(V_c\ge\log\beta\), the elementary bounds
\[
S\le(257/m)^4,\qquad
M_{\rm phys}\le3072(C+11006)/\beta
\]
therefore yield the explicit copy bound
\[
\frac{6291456\,257^8(C+11006)(1-m)^2}
     {b^2\beta m^{12}}\,
\|F_i\|^2\|F_j\|^2.
\tag{8}
\]
In particular, under the stated positive-mass condition
\[
m\ge b^{-1/6}\beta^{-1/24},\qquad 0<m\le1,
\]
one has \(b^2\beta m^{12}\ge\sqrt\beta\).
Thus (8) decreases at least as \(1/\sqrt\beta\), with its
displayed coefficient. Compared with the fixed fine-row bound, the
factor \(b^{-2}\) permits a smaller positive bare mass. This does not
include a fixed positive terminal mass \(bm\) as \(b\) grows, and does
not include zero mass.

### Every conditional connected terminal source degree

Let \(A_U\) denote the complete terminal quadratic exponent in (1)
with the original rows \(F_i\) and weights \(h_i\). The norm
\(\|\cdot\|_h\) is the same weighted sum of absolute exterior
coefficients as in the finite-coupling source proof. Under
\[
\sqrt{c_b+1/(bm)}\sum_i h_i\|F_i\|\le\frac12,
\tag{9}
\]
one has \(\|A_U\|_h\le1/8\).
The unordered-pair sum and the one-half copy variance identity give
\[
\mathbb E_{\rm coarse,frames}\mathbb E_{\rm hard}
\|A_U-\mathbb E_{\rm hard}A_U\|_h^2
\le
\frac{256(1-m)^2S^2M_{\rm phys}}{b^2m^4}
\left(\sum_i h_i\|F_i\|\right)^4.
\]
In each conditional law, the complete finite exterior exponential
remainder costs \(6/11\), and its logarithm costs at most \(88/85\),
exactly as in section 6 of the finite-coupling note. Hence
\[
\begin{split}
&\mathbb E_{\rm coarse,frames}
\|\log\mathbb E_{\rm hard}e^{A_U}
       -\mathbb E_{\rm hard}A_U\|_h\\
&\le
\min\!\left\{
\frac{12288(1-m)^2S^2M_{\rm phys}}{85b^2m^4},
\frac{48}{85}\left(c_b+\frac1{bm}\right)^2
\right\}
\left(\sum_i h_i\|F_i\|\right)^4.
\end{split}
\tag{10}
\]
Every exterior degree is retained. With the conditions for (8), its
first constant is at most
\[
\frac{37748736\,257^8(C+11006)(1-m)^2}
     {85b^2\beta m^{12}}.
\]
The later coarse and frame integral still acts on the full
conditional exponential. No variance of their means is bounded
by (7)–(10), and no Wick cross contraction is identified with a
variance. Additional field-dependent current prefactors require
their own row-difference terms.

## 4. New composition: simultaneous mass removal at every terminal degree

Now use the new PR #516 bound in the notation of its complete
exterior comparison:
\[
u=\beta^{-1},\qquad
R(u)=\frac{\int C(u)\,d\mu_\beta}{Z_0},\qquad
\varepsilon_\beta=\frac{(1+\log\beta)^2}{\beta}.
\]
In this section, \(C(u)=\prod_{i\ {\rm skew\ pairs}}\max(u,\sigma_i)\)
uses all \(6V\) skew pairs of the massless matrix \(CD\).
It is held fixed as the complex mass varies; it is not the clipped
product of the matrix at the varying mass.
Increase its fixed constant \(C\) once, so that for sufficiently
large \(\beta\)
\[
1\le R(u)\le\exp(CV\varepsilon_\beta).
\tag{11}
\]
The term \(u^4\) is absorbed since \(\beta^{-4}\le\varepsilon_\beta\).
This \(C\) is the constant in (11); it need not equal the constant
in \(M_{\rm phys}\).

Use the existing notation \(F_m(U)\) for the undivided coefficient
of an ordered terminal word of \(k\) rows of norm at most one.
The rows may depend on the original gauge links but are held
fixed when the mass is varied. All ordinary physical factors
\(b^{-1/2}Q_b\) and all contacts \(c_b\) are included.
Assume \(b/\beta\ge12\).

On the complex mass circle \(|m|=1/(6V\beta)\),
\(\|D_m-D\|\le1/(6V\beta)\), because \(\|1-D\|\le1\).
Each ordered singular value is therefore at most
\[
\max(\sigma_i,u)\left(1+\frac1{6V}\right).
\]
There are \(6V\) skew pairs. Inserting \(2j\) mean rows removes
the smallest \(j\) factors in the exterior bound, costing at most
\(u^{-j}\); their physical dilation costs \(b^{-j}\).
The remaining noise rows and the sum over all subsets give,
as in the prior complete mass-removal proof,
\[
\begin{split}
|F_m(U)|
&\le C(u)\left(1+\frac1{6V}\right)^{6V}
 \left(\sqrt{c_b}+(bu)^{-1/2}\right)^k\\
&\le3\,C(u).
\end{split}
\tag{12}
\]
The last step uses
\[
\sqrt{c_b}+(bu)^{-1/2}
\le\frac1{\sqrt2}+\frac1{\sqrt{12}}<1,\qquad
\left(1+\frac1{6V}\right)^{6V}\le e<3.
\]
This is an undivided polynomial estimate on every kernel stratum.
No massless inverse or vacuum quotient at a fixed gauge field is used.
At \(m=0\) the same argument without the perturbation factor gives
\(|F_0(U)|\le C(u)\).

Cauchy's coefficient estimate and the entire geometric tail now give,
for \(0\le m\le1/(12V\beta)\),
\[
|F_m(U)-F_0(U)|
\le3C(u)\frac{6V\beta m}{1-6V\beta m}
\le36V\beta m\,C(u).
\tag{13}
\]
After integration in original vacuum units,
\[
\frac1{Z_0}\int|F_m-F_0|\,d\mu_\beta
\le36V\beta m\,R(u),\qquad
\frac1{Z_0}\int|F_0|\,d\mu_\beta\le R(u).
\tag{14}
\]
Apply (13) also to the vacuum word. For real \(m\ge0\),
\(Z_m\ge Z_0>0\) by the original mass polynomial.
For every spectator \(f\) of supremum norm at most one,
changing the source and its sea denominator together gives
\[
\begin{split}
\left|\frac{\int fF_m\,d\mu_\beta}{Z_m}
       -\frac{\int fF_0\,d\mu_\beta}{Z_0}\right|
&\le36V\beta m\,R(u)\bigl[1+R(u)\bigr]\\
&\le72V\beta m\,R(u)^2.
\end{split}
\tag{15}
\]
The first term is the numerator difference; the second is
\((Z_m-Z_0)/Z_m\) times the absolute zero-mass numerator
in units of \(Z_0\). This explains why there are two factors
of \(R(u)\), and why the normalizing vacuum cannot be changed
independently.

Combining (11) and (15) proves the new explicit window
\[
\boxed{\quad
0\le m\le\frac{\exp[-3CV\varepsilon_\beta]}{72V\beta}
\quad\Longrightarrow\quad
\left|\frac{\int fF_m\,d\mu_\beta}{Z_m}
       -\frac{\int fF_0\,d\mu_\beta}{Z_0}\right|
\le\exp[-CV\varepsilon_\beta].
\quad}
\tag{16}
\]
It is uniform in the degree and in all original widths satisfying
\(b/\beta\ge12\). For section 4 alone, \(b\) may be any original
ternary blocking width on the same fine thermal lattice with
retained spatial periods at least two and retained temporal period
even and at least two; its terminal rank need not be fixed.
For an entire finite row dictionary, homogeneity
and summation of all subwords give the weighted exterior-norm
version of (15), multiplied by precisely
\(\prod_i(1+h_i\|F_i\|)\).
Thus the statement retains the complete terminal source polynomial,
including every coincident contact and saturated kernel coefficient.
It is an absolute approximation result, not a bound on its amplitude.
It is uniform per unit-row word; a summed norm over a growing
dictionary still retains the displayed product and is not claimed
to be rank independent.

The earlier source paper used a window
\(m\le\exp[-V\beta^{-1/80}]\).
For any fixed \(C\), the new exponential cost in (16) is smaller
for all sufficiently large cutoffs on the same logarithmic family:
\(3C(1+\log\beta)^2/\beta\) divided by
\(\beta^{-1/80}\) tends to zero, and
\(\log(72V\beta)/(V\beta^{-1/80})\) tends to zero.
The coefficient proof is credited to that paper; (11) and the
chosen complex circle provide the new quantitative composition.

## 5. The two regimes do not meet

The uniform massive bounds (3)–(5) require \(bm\) to have a
fixed positive lower bound. On the new removal window,
\[
bm\le\frac{\exp[-3CV\varepsilon_\beta]}
               {2304N^3\beta},
\tag{17}
\]
because \(b=N/32\) and \(V=N^4\).
The right side tends to zero. Consequently no fixed positive
lower bound on \(bm\) is compatible with (16) at sufficiently
large \(N\). The terminal covariance window in section 3 is
larger still in terminal mass units.

The exact missing scalar bound at fixed terminal resolution is
\[
\sup_b\frac{\int T_b\,d\mu_\beta}{Z_0}<\infty.
\tag{18}
\]
By the original terminal criterion, (18) is equivalent to a
uniform bound for every terminal coordinate coefficient against
all bounded gauge spectators, including all contacts. By the
original spectral-probability criterion, it is equivalently a
cutoff-independent positive probability, under the normalized
full top-source law, that \(s_{\min}(D_b)\) has a fixed positive
lower bound.

The new massless pressure gives only
\[
2^{-r/2}\le\frac{\int T_b\,d\mu_\beta}{Z_0}
\le\exp(C_r+CV\varepsilon_\beta).
\tag{19}
\]
The simultaneous exceptional-set estimate controls every retained
terminal source coefficient outside its stated common event.
Its low-pair count does not bound the source overlaps of those
pairs or their inverse singular moments on the remaining event.
In particular the original fixed-resolution saturation theorem
exhibits positive-Haar regions with zero vacuum density and
nonzero terminal top density. Equations (7)–(10), proved only
at positive \(m\), cannot be read as expectations of massless
inverses on those regions.

## 6. Exact acceptance boundary and checks

At current ledger blob 247ea74b8bf2b5a803ebe017fe132760790d4cd4:

| Existing clause | Consequence of this packet | Remaining estimate |
|---|---|---|
| B08.5: critical locality and complete physical-source domain, with normalization and contacts | Positive-mass conditional terminal estimate; all terminal contacts and full mass-removal polynomial retained | No uniform massless amplitude, local renormalized soft-mass identification or induced-interaction control |
| C14: physical-resolution source integrability; retain near-zero quartets and saturation | Better conditional covariance and absolute mass removal without deleting a kernel sector | Equation (18), or another actual full normalization mechanism |
| C15: one complete actual step and every output parameter in the next input domain | Exact source algebra remains compatible with the original step | No simultaneous massless bound, local interaction extraction or next-input constants |
| C16: the relevant and marginal recursion at fixed physical data | The original logarithmic coupling family is an input | No additional calibrated parameter recursion or physical output relation |
| C17: arbitrary-depth constants and a summable remainder in fixed physical units | A first-hard conditional estimate for the true hierarchical terminal map | Coarse/frame means, changing-scale derivatives and unrestricted source induction remain unpaid |
| C18: normalized retained sources after all integrations without an uncontrolled volume exponential | The massive source-specific determinant comparison has no pressure factor; the tiny-mass approximation changes both sea and source | The massless upper ratio still carries the exponential in (19); the disjoint windows cannot cancel it |

All these records remain partial. No default or nondefault increment
is justified; the adjoint-overlap score remains \(352/5\).

The two unmodified PR #516 checkers were independently replayed:
66,572 exact finite pressure checks and 162,744 exact tail checks
passed. These counts retain their original authorship.
The new focused checker treats the actual hierarchical path dependence,
finite complete Gaussian/contact coefficients, deterministic constants
and the mass-normalization/window arithmetic. Its receipt states the
finite fixtures and exact source hashes. It does not evaluate the
interacting gauge integral or prove (18).
