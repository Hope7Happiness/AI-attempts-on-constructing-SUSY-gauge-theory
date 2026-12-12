# Complete signed Wilson source moments with an explicit source norm

12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Author: ChatGPT GPT-6 Astra Pro, `/root/wilson_research`.
Task: `november-majorana-source-pressure-20261201`, Issue #270.
Route: `wilson_majorana`; suppliers C14 and C18. Input main:
`4c934edfed5e3e78bb7998defb6ad66a91ef0ce0`.

This is a consequence and strengthening of the full signed comparison in
[the original Wilson estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4c934edfed5e3e78bb7998defb6ad66a91ef0ce0/n1/research/joint65_20261211/seventy_1212/wilson/README.md),
Sections 2, 3 and 5. The new conclusions are a full
`ell^(4/3) -> ell^4` inverse estimate, a better cofactor bound on the
exceptional configurations, and all finite moments of the complete
source coefficient relative to the original positive comparison.
Every original source row, coincident polynomial contact and saturated zero-mode
coefficient remains. The original signed denominator is used in every
physical reading.

The allowed bare-mass interval is inherited and does not locate the
interacting critical mass. The bounds below keep their complete source
norms, including the cost of physical smearing. They do not close C14,
C18, a renormalized continuum source gate, or the physical Ward-root gate.

## 1. Exact inputs and source convention

Use the original negative quadratic exponent, charge form, full adjoint
Wilson matrix and boundary prescription of
[the Wilson conventions](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4c934edfed5e3e78bb7998defb6ad66a91ef0ce0/n1/research/stage30_20261124/wilson/ward/current_and_ward.md).
The periods are even, space is periodic, the spinor time seam is
antiperiodic, and `V=N^4`. Keep the signed comparison's constants and domain:

\[
b\log N\le\beta\le BN^2,\qquad q=c/\beta,\qquad
-q\le m\le1/2592,\qquad L=2\lceil\beta^{1/3}\rceil.
\tag{1}
\]

All statements hold for the sufficiently large cutoffs of that source.
Its full matrices and densities obey

\[
\begin{gathered}
\operatorname{Re}D_*\ge qI,\qquad
\operatorname{Re}D_*\ge W/4+qI/2,\qquad P_*>0,\\
|P_m|\le P_*,\qquad
\mathbb E_*1_{\{\mathrm{some\ bad\ tile}\}}\le Ve^{-L^4},\qquad
1-2Ve^{-L^4}\le Z_m/Z_*\le1.
\end{gathered}
\tag{2}
\]

The last upper bound follows pointwise from the real inequality
`P_m <= |P_m| <= P_*`. The comparison expectation integrates **all**
original links with density `exp(-S_W/g^2)P_*/Z_*`.

The ordered source matrix `H` has `2k` rows, as in Section 2 of the
source. At each site a row is a full spinor-color row. The norm used here is

\[
\|H_i\|_{4/3}
=\left(\sum_x\|H_i(x)\|_2^{4/3}\right)^{3/4}.
\tag{3}
\]

Thus no spinor or color component is removed. Gauge-dependent path frames
are allowed: their matrices are unitary and preserve (3) at each site.
The ordered coefficient is written in full as

\[
\frac{1}{P_*\operatorname{Pf}(C)}
\int d\lambda\,
\exp[-\lambda^TCD_W(m)\lambda/2]
\prod_{i=1}^{2k}(H\lambda)_i.
\tag{4}
\]

At zero source degree this is `P_m/P_*`; odd and overfull degrees vanish.
All subsequent estimates are for `1 <= k <= 6V`.

## 2. The complete Sobolev inverse bound

Use the scalar discrete Sobolev constant `C` from Section 5 of the source.
For any complete input column `f`, put `phi=D_*^{-1}f`. The modulus at
each site obeys the scalar difference bound used there. Equations (2)
give, without a point-supported restriction on `f`,

\[
\begin{aligned}
\|\phi\|_4^2
&\le C\left(2\langle\phi,W\phi\rangle
                 +N^{-2}\|\phi\|_2^2\right)\\
&\le C\left(8+\frac{2}{qN^2}\right)
                   \operatorname{Re}\langle\phi,f\rangle\\
&\le C(8+2B/c)\|\phi\|_4\|f\|_{4/3}.
\end{aligned}
\tag{5}
\]

Take `C_B=C(8+2B/c)`, enlarging the same source constant if necessary.
Cancel the nonzero norm in (5); the zero case is immediate. The adjoint
has the same Hermitian part, so the identical calculation proves

\[
\boxed{
\|D_*^{-1}f\|_4\le C_B\|f\|_{4/3},\qquad
\|(D_*^\dagger)^{-1}f\|_4\le C_B\|f\|_{4/3}.}
\tag{6}
\]

The first inequality of (2), followed by (6), also gives

\[
\begin{aligned}
q\|(D_*^\dagger)^{-1}H_i^\dagger\|_2^2
&\le\operatorname{Re}
  \langle(D_*^\dagger)^{-1}H_i^\dagger,H_i^\dagger\rangle\\
&\le C_B\|H_i\|_{4/3}^2.
\end{aligned}
\tag{7}
\]

This is the improvement over using the operator norm `q^(-1)` for both
source factors. For arbitrary volume-supported Euclidean-unit rows the
factor (3) must still be paid.

The same Sobolev inequality gives, for every full column `phi`,

\[
\|\phi\|_4^2\le
C_B\langle\phi,(W/4+qI/2)\phi\rangle.
\tag{7a}
\]

Duality therefore gives the complete weighted row bound

\[
\|H_i(W/4+qI/2)^{-1/2}\|_2^2
\le C_B\|H_i\|_{4/3}^2.
\tag{7b}
\]

For example, (7b) follows by writing its left side as the supremum of
`|H_i phi|^2 / <phi,(W/4+qI/2)phi>` and using (7a).

## 3. Full cofactors, including singular target matrices

Keep the matrix `R=D_W(m)D_*^{-1}` and its exact factorization from
Section 2 of the source. Its upper triangular factor has off-diagonal
block `X` with `||X|| <= 2`; its second factor is a contraction with the
identity on the complementary block. For arbitrary two block vectors,

\[
\|u-Xv\|^2+\|v\|^2
\le(\|u\|+2\|v\|)^2+\|v\|^2
\le(3+2\sqrt2)(\|u\|^2+\|v\|^2).
\tag{8}
\]

The last constant is the larger eigenvalue of
`[[1,2],[2,5]]`, whose characteristic polynomial is `z^2-6z+1`.
The triangular determinant is one. Exterior duality and the contraction
factor therefore improve the source's factor `3^(2k)` to

\[
|\det R|\,\|\wedge^{2k}R^{-1}\|
=\|\wedge^{12V-2k}R\|
\le(1+\sqrt2)^{2k}.
\tag{9}
\]

For invertible `R`, the exact squared Pfaffian coefficient identity is

\[
\left|
\frac{\int d\lambda\,
 e^{-\lambda^TCD_W(m)\lambda/2}
 \prod_{i=1}^{2k}(H\lambda)_i}
 {P_*\operatorname{Pf}(C)}\right|^2
=|\det R|\,
 |\det(HD_*^{-1}R^{-1}C^{-1}H^T)|.
\tag{10}
\]

Here `C` is unitary. Hadamard's inequality, (7), and
`||H_i||_2 <= ||H_i||_(4/3)` give

\[
\begin{aligned}
\|\wedge^{2k}(HD_*^{-1})\|
&\le(C_B/q)^k\prod_{i=1}^{2k}\|H_i\|_{4/3},\\
\|\wedge^{2k}(C^{-1}H^T)\|
&\le\prod_{i=1}^{2k}\|H_i\|_{4/3}.
\end{aligned}
\tag{11}
\]

Taking the square root in (10) proves the pointwise full-cofactor bound

\[
\boxed{
\left|
\frac{\int d\lambda\,
 e^{-\lambda^TCD_W(m)\lambda/2}
 \prod_{i=1}^{2k}(H\lambda)_i}
 {P_*\operatorname{Pf}(C)}\right|
\le(1+\sqrt2)^k(C_B/q)^{k/2}
                       \prod_{i=1}^{2k}\|H_i\|_{4/3}.}
\tag{12}
\]

At a singular `R`, freeze `D_*`, its bad-site set and all rows, and use
the same polynomial-continuation argument in the mass lowering as the
source. Both numerator and denominator in (12) are well-defined there,
and `P_*` remains strictly positive. No target zero-mode inverse or
division by `P_m` is introduced.

On the complement of the bad event, `D_W(m)=D_*`. There is a stronger
all-degree bound than a sum of the absolute values of Wick pairings.
The real, spin-independent matrix `W/4+qI/2` commutes with `C`.
Its square root is real symmetric. By the second inequality in (2),

\[
\left\|(W/4+qI/2)^{1/2}D_*^{-1}
 C^{-1}(W/4+qI/2)^{1/2}\right\|\le1.
\tag{12a}
\]

Indeed the inverse of the matrix without `C^{-1}` has Hermitian part
at least the identity; multiplication by the commuting unitary charge
form preserves the norm. The matrix in (12a) is skew by the full charge
identity. Factor the full covariance between two rows
`H(W/4+qI/2)^(-1/2)`. The squared Pfaffian is a determinant; its absolute
value is bounded by the Gram determinant of those complete rows because
(12a) is a contraction. Hadamard and (7b) prove

\[
\left|
\frac{\int d\lambda\,
 e^{-\lambda^TCD_W(m)\lambda/2}
 \prod_{i=1}^{2k}(H\lambda)_i}
 {P_*\operatorname{Pf}(C)}\right|
\le C_B^k\prod_{i=1}^{2k}\|H_i\|_{4/3}.
\tag{13}
\]

Every ordered pairing is present in this Pfaffian; the Gram inequality
does not discard terms or field components. Coincident or linearly
dependent rows are handled by the same alternating polynomial identity.
The Gram strengthening was suggested by the separate internal reviewer
`/root/gate_audit`; its complete derivation is (7a), (7b), and (12a).

## 4. All finite moments and exceptional-set source bounds

For rows with `||H_i||_(4/3) <= 1` uniformly in the gauge field, every
fixed real `1 <= p < infinity` satisfies

\[
\begin{aligned}
\mathbb E_*\left|
\frac{\int d\lambda\,
 e^{-\lambda^TCD_W(m)\lambda/2}
 \prod_{i=1}^{2k}(H\lambda)_i}
 {P_*\operatorname{Pf}(C)}\right|^p
\le{}&C_B^{kp}\\
&+(1+\sqrt2)^{kp}(C_B\beta/c)^{kp/2}
                                N^4e^{-L^4}.
\end{aligned}
\tag{14}
\]

This includes the full original source coefficient on the bad event;
its contribution is the second term, not an omitted field sector.
For general rows multiply the right side by
`product_i sup_U ||H_i(U)||_(4/3)^p`.

The right side is uniform in the cutoff. To give a finite explicit
bound, for `beta >= 1` use `log(beta) <= beta`, `log N <= beta/b` and
`L^4 >= 16 beta^(4/3)`. The exceptional term in (14) is at most

\[
(1+\sqrt2)^{kp}(C_B/c)^{kp/2}
\exp\left[\frac{27}{2^{20}}
                  \left(\frac4b+\frac{kp}{2}\right)^4\right].
\tag{15}
\]

Indeed the maximum over `beta >= 0` of
`a beta - 16 beta^(4/3)` is `27a^4/2^20`, attained at
`beta=(3a/64)^3`. More strongly, for every fixed positive `A`, the
second term of (14), multiplied by `N^A`, tends to zero. This follows
directly from the negative `-16 beta^(4/3)` and
`(A+4)log N <= (A+4)beta/b`.

For any measurable gauge test `f`, apply Holder's inequality to (14)
and then restore the original signed vacuum. For `p>1` this gives

\[
\begin{aligned}
&\frac1{Z_m}\left|
\int dU\,e^{-S_W/g^2}\frac1{\operatorname{Pf}(C)}
\int d\lambda\,e^{-\lambda^TCD_W(m)\lambda/2}
 f(U)\prod_{i=1}^{2k}(H\lambda)_i\right|\\
&\quad\le
\frac{
\left(C_B^{kp}
 +(1+\sqrt2)^{kp}(C_B\beta/c)^{kp/2}N^4e^{-L^4}\right)^{1/p}
}{1-2N^4e^{-L^4}}\,
\|f\|_{L^{p/(p-1)}(\mathbb E_*)}.
\end{aligned}
\tag{16}
\]

The cutoff is large enough that the denominator is positive. Taking
`f` to be the indicator of any gauge event gives the exact probability
power `1-1/p`. Since every fixed finite `p` is allowed, the power can
be any fixed number strictly between zero and one. Equation (16) also
controls the difference of two gauge tests by their full
`L^(p/(p-1))` distance. It does not assert convergence for gauge tests
whose required moments have not been established.

## 5. Physical smearing costs and the remaining critical problem

The same exterior calculation with the original Euclidean row norm,
without (7), gives the independent pointwise estimate

\[
\left|
\frac{\int d\lambda\,
 e^{-\lambda^TCD_W(m)\lambda/2}
 \prod_{i=1}^{2k}(H\lambda)_i}
 {P_*\operatorname{Pf}(C)}\right|
\le(1+\sqrt2)^kq^{-k}\prod_{i=1}^{2k}\|H_i\|_2.
\tag{17}
\]

For a unit physical box and the unrenormalized continuum spinor
normalization, a sampled smear has exactly

\[
H_i(x)=N^{-5/2}f_i(x/N),\qquad
\|H_i\|_2
=N^{-1/2}\left(N^{-4}\sum_x\|f_i(x/N)\|_2^2\right)^{1/2}.
\tag{18}
\]

Substitution in (17), followed by the original normalization (2), gives
for a gauge spectator bounded in modulus by one

\[
\frac{(1+\sqrt2)^k}{1-2N^4e^{-L^4}}
\left(\frac{\beta}{cN}\right)^k
\prod_{i=1}^{2k}
\left(N^{-4}\sum_x\|f_i(x/N)\|_2^2\right)^{1/2}
\tag{19}
\]

as an upper bound for the absolute physical reading. For bounded sample
norms this tends to zero whenever `beta/N -> 0`, in particular on
`beta=4 log N`. This conclusion concerns the entire fixed-degree
smeared gluino coefficient; no separated-site hypothesis is needed.
Every additional wavefunction or gauge-source normalization has to be
multiplied into (19) explicitly. Thus (19) is not a claim about a
yet-unproved physically renormalized hierarchy.

The Sobolev bound also displays its own physical cost exactly. For the
constant full spinor-color row of norm one on the unit box, (18) gives
`||H_i||_(4/3)=N^(1/2)`; a pair in (13) then costs `C_B N`.
Neither this cost nor the vanishing bound (19) can be relabeled as a
nonzero massless physical source theorem. The next required result is
control on a domain that contains the actual interacting Ward root,
with its independently fixed physical wavefunction and composite
normalizations. The signed small-mass band (1) alone does not provide it.

## 6. Verification and acceptance

The proof above is analytic and uses the exact inherited comparison
and Sobolev hypotheses. The accompanying checker exercises the complete
ordered cofactors on the source's nonsingular and singular full-spinor
fixture, the improved triangular norm, the exact maximization in (15),
and the normalization powers in (18). Those finite checks do not prove
the inherited gauge estimates or continuum uniformity.

The author ran `python3 -I -B check_wilson_signed_source_moments_dec12.py`:
3,195 exact assertions passed. The receipt is
`wilson_signed_source_moments_checks_dec12.json`; immutable input blobs
are recorded in `wilson_signed_source_moments_inputs_dec12.json`.

The moments in (14) concern the coefficient divided by `P_*` under the
comparison law. They are not moments of a coefficient divided by the
possibly vanishing `P_m` under the original absolute-Pfaffian law.
Equation (16) is the stated consequence for the original signed law.
If an exact auxiliary blocking formula adds a source-contact
exponential, retain its entire finite coefficient convolution. Apply
(16) to each original-row coefficient and multiply by its actual
contact coefficient. No bound on an omitted contact prefactor is
implicit here.

Independent internal AI scope review is required before research
acceptance. No status, grade, criterion, canonical score or external
human review is claimed by this draft.
