# The untruncated first logarithmic moment under the original overlap laws

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_proof`. Date: 9 December 2026, Asia/Shanghai.
Task: [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap, existing C14/C18 suppliers. Input main:
`ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
This note changes no ledger or assessment.

## 1. Unchanged objects and the new endpoint

Use exactly the massless thermal family, ordered singular values, original
gauge weight, terminal top insertion and partition functions in
`running_uncapped_logarithmic_spectrum.md`,
`running_overlap_spectral_density.md` and `mirror_join_pressure.md`.
Thus

\[
N=32b,\qquad b=3^j,\qquad V=N^4,\qquad
\beta=4\log N/K_0,\qquad r=12\cdot32^4,
\]

with fixed positive \(K_0\). The \(12V\) singular values of the literal
half-overlap \(D\) are ordered increasingly, including their full complex
multiplicities. \(p(1)\) is its strictly positive free thermal Pfaffian;
\(Z_1,Z_0,Z_T\) are respectively the original pure-gauge, massless vacuum,
and complete terminal-top integrals. Expectations below use either the
original vacuum law or the original terminal-top law, each normalized by
its own strictly positive integral. The original source coefficients
continue to use \(Z_0\) as their denominator.

No new fermionic operator or field restriction is made. The index range
\(i>r\), when used in a scalar inequality, is the existing finite-rank
determinant bound; the physical matrix, Pfaffian, gauge integral, and
terminal source are all complete.

The existing logarithmic-moment theorem covers \(0<q<1\). The endpoint
\(q=1\) also holds:

\[
\lim_{j\to\infty}\mathbb E_0\frac1{12V}
 \sum_i|\log\sigma_i(U)|
=\frac1{(2\pi)^4}\int_{[-\pi,\pi]^4}
 |\log\sqrt{A(k)}|\,d^4k,
\tag{1}
\]
\[
\lim_{j\to\infty}\mathbb E_T\frac1{12V}
 \sum_{i>r}|\log\sigma_i(U)|
=\frac1{(2\pi)^4}\int_{[-\pi,\pi]^4}
 |\log\sqrt{A(k)}|\,d^4k.
\tag{2}
\]

Here \(A(k)\) is the original free squared singular-value symbol. The
stronger matched statements are

\[
\mathbb E_0\frac1{12V}\sum_i
 |\log\sigma_i(U)-\log\sigma_i(1)|
\le C\left[\beta^{-2/15}
 +(1+\log\beta)\beta^{-1/5}\right],
\tag{3}
\]
\[
\mathbb E_T\frac1{12V}\sum_{i>r}
 |\log\sigma_i(U)-\log\sigma_i(1)|
\le C\left[\beta^{-2/15}
 +(1+\log\beta)\beta^{-1/5}\right]
 +\frac{r\log(2\beta^{1/30})}{12V}.
\tag{4}
\]

As in the imported estimates, \(C\) denotes a finite positive constant
independent of \(N\), with the fixed \(K_0\), terminal resolution and
original regulator held fixed. Every inequality below that precedes use
of those inherited constants is stated explicitly.

## 2. Exact entropy inequalities, including zero-mode sectors

The original complete determinant estimates give, pointwise,

\[
p(U)=\prod_i\sigma_i(U)^{1/2},\qquad
0\le T_b(U)\le\prod_{i>r}\sigma_i(U)^{1/2}\le1.
\tag{5}
\]

At a zero of \(p\), the vacuum law has zero density. If a singular value
with index greater than \(r\) is zero, (5) makes the terminal-top density
zero. Logarithms in the following expectations are defined on the support
of the corresponding density; their values on its null set are immaterial.
In particular, terminal-top contributions from vacuum-zero strata with
at most \(r\) zero modes remain present.

Multiplication by the density cancels its reciprocal on its positive
support. Therefore, with the full original pure-gauge integral retained,

\[
\mathbb E_0[1/p]\le Z_1/Z_0,
\qquad
\mathbb E_T[1/T_b]\le Z_1/Z_T.
\tag{6}
\]

The inequalities allow positive-gauge-measure strata where the selected
density is zero. Concavity of the logarithm, first for a truncated
nonnegative logarithm and then by monotone convergence, gives

\[
\mathbb E_0\sum_i|\log\sigma_i|
=2\mathbb E_0[-\log p]\le2\log(Z_1/Z_0),
\tag{7}
\]
\[
\mathbb E_T\sum_{i>r}|\log\sigma_i|
\le2\mathbb E_T[-\log T_b]\le2\log(Z_1/Z_T).
\tag{8}
\]

These statements concern each complete original law. They do not assert
absolute continuity of the full source measure with respect to the vacuum
measure.

## 3. Exact tail accounting and its quantitative consequence

Take \(0<\eta<1\). The difference between an untruncated logarithm and
its capped value is exactly

\[
|\log\sigma|-|\log\max(\sigma,\eta)|
=\log\frac{\max(\sigma,\eta)}{\sigma}\ge0.
\tag{9}
\]

The capped negative logarithm is \(1/\eta\)-Lipschitz. By
Cauchy--Schwarz and the same increasing ordering of the two full spectra,

\[
\left|\mathbb E\sum_i|\log\max(\sigma_i(U),\eta)|
 -\sum_i|\log\max(\sigma_i(1),\eta)|\right|
\le\frac1\eta
\sqrt{12V\,\mathbb E\sum_i|\sigma_i(U)-\sigma_i(1)|^2}.
\tag{10}
\]

Subtract the capped expectation from (7). Since
\(-2\log p(1)=\sum_i|\log\sigma_i(1)|\), the resulting exact bound is

\[
\begin{aligned}
\mathbb E_0\sum_i\log\frac{\max(\sigma_i(U),\eta)}{\sigma_i(U)}
\le{}&2\log\frac{p(1)Z_1}{Z_0}
 +\sum_i\log\frac{\max(\sigma_i(1),\eta)}{\sigma_i(1)}\\
&+\frac1\eta
\sqrt{12V\,\mathbb E_0\sum_i|\sigma_i(U)-\sigma_i(1)|^2}.
\end{aligned}
\tag{11}
\]

For the terminal law, omitting its first \(r\) capped logarithms costs
at most \(r\log(1/\eta)\). The corresponding exact bound is

\[
\begin{aligned}
\mathbb E_T\sum_{i>r}\log\frac{\max(\sigma_i(U),\eta)}{\sigma_i(U)}
\le{}&2\log\frac{p(1)Z_1}{Z_T}
 +\sum_i\log\frac{\max(\sigma_i(1),\eta)}{\sigma_i(1)}\\
&+\frac1\eta
\sqrt{12V\,\mathbb E_T\sum_i|\sigma_i(U)-\sigma_i(1)|^2}
 +r\log(1/\eta).
\end{aligned}
\tag{12}
\]

The imported pressure and spectral statements are

\[
\log\frac{p(1)Z_1}{Z_0}
\le CV(1+\log\beta)\beta^{-1/5},
\qquad Z_T\ge2^{-r/2}Z_0,
\tag{13}
\]
\[
\mathbb E\sum_i|\sigma_i(U)-\sigma_i(1)|^2
\le CV\beta^{-1/3}.
\tag{14}
\]

Equation (14) holds under both laws. The free thermal count, including
its lower spectral gap, bounds the number of free values below \(t\)
by \(CVt^4\) for all \(t>0\). Layer integration thus gives

\[
\sum_i\log\frac{\max(\sigma_i(1),\eta)}{\sigma_i(1)}
=\int_0^\eta\frac{\#\{i:\sigma_i(1)\le t\}}{t}\,dt
\le CV\eta^4.
\tag{15}
\]

Choose \(\eta=\beta^{-1/30}\). Both errors from (14)--(15) have the
same exponent:

\[
\eta^4=\beta^{-2/15},\qquad
\eta^{-1}\beta^{-1/6}=\beta^{-2/15}.
\tag{16}
\]

Equations (11)--(16) therefore bound the full logarithmic tail by

\[
CV\left[\beta^{-2/15}+(1+\log\beta)\beta^{-1/5}\right]
\tag{17}
\]

in the vacuum, and by (17) plus \(r\log(2\beta^{1/30})\) in the
terminal-top law. For each ordered slot, the absolute difference of the
two uncapped logarithms is at most the absolute difference of their
capped logarithms plus their two nonnegative tails. Applying (10),
(15), and (17), and dividing by \(12V\), proves (3)--(4).

The free thermal Riemann sum of \(|\log\sqrt A|\) converges to its
integral: its sole zero is quadratic in four dimensions, and the same
count in (15) uniformly controls the discarded neighborhood of that
zero. Removing \(r\) free slots costs at most \(Cr\log N/(12V)\),
which tends to zero. Equations (3)--(4) prove (1)--(2).

## 4. Improved count in a fixed physical spectral window

Keep the existing \(K_h\), the full complex count of singular values
not exceeding \(h\). For \(0<h<\eta\), each such retained value
contributes at least \(\log(\eta/h)\) to (9). Consequently

\[
\mathbb E_0 K_h\le
\frac{CV[\beta^{-2/15}+(1+\log\beta)\beta^{-1/5}]}{\log(\eta/h)},
\tag{18}
\]
\[
\mathbb E_T K_h\le r+
\frac{CV[\beta^{-2/15}+(1+\log\beta)\beta^{-1/5}]
 +r\log(2\beta^{1/30})}{\log(\eta/h)}.
\tag{19}
\]

At any fixed physical threshold \(h=M/N\), \(M>0\), their denominator
is exactly

\[
\log(\eta/h)=\log N-\tfrac1{30}\log\beta-\log M.
\tag{20}
\]

For sufficiently large \(N\) it is at least \((\log N)/2\).
Moreover, for \(\beta\ge1\), elementary maximization gives

\[
(1+\log\beta)\beta^{-1/5}
\le(1+15/e)\beta^{-2/15}.
\tag{21}
\]

The expected fraction of physical low modes is therefore at most
\(C\beta^{-2/15}/\log N\) in the vacuum, and this bound plus
\(Cr/V\) in the terminal-top law. The earlier
`running_physical_mode_count.md` supplied the upper bound
\(C/\log N\) for the vacuum. The improvement follows from the actual
relative pressure and the full logarithmic tail, not from deleting
physical low modes.

## 5. The exceptional count in original vacuum units

There is also an absolute source estimate, which avoids replacing
\(Z_0\) by \(Z_T\). Take the original energy shell
\(E\le A_0V/\beta\), with \(A_0\) fixed as in
`running_terminal_rank.md`. If \(K_h\ge r+k\), (5) implies

\[
T_b\le\eta^{-r/2}
 \prod_i\max(\sigma_i,\eta)^{1/2}
 (h/\eta)^{k/2}.
\tag{22}
\]

If more than \(r\) values are zero, both the original terminal
density and the right side before replacing a zero by \(h\) vanish;
the asserted upper inequality follows by continuity. No saturated
sector is omitted from the integral.

The fieldwise version of the translated-cell comparison on that shell,
the free cap cost (15), and Cauchy--Schwarz give

\[
\prod_i\max(\sigma_i,\eta)^{1/2}
\le p(1)\exp(CV\beta^{-2/15}).
\tag{23}
\]

Integrating (22)--(23) with the original gauge weight, dividing by
\(Z_0\), and using (13), gives

\[
\begin{aligned}
\frac1{Z_0}\int_{\{K_h\ge r+k,\ E\le A_0V/\beta\}}
 T_b\prod_pW_\beta(U_p)\,dU
\le\exp\Big(&CV[\beta^{-2/15}+(1+\log\beta)\beta^{-1/5}]\\
&+\tfrac r{60}\log\beta
-\tfrac k2\log(\eta/h)\Big).
\end{aligned}
\tag{24}
\]

For each prescribed \(\kappa>0\), the original upper-energy estimate
allows \(A_0\) to be chosen so that the omitted energy complement
contributes at most \(e^{-\kappa V}\), still in \(Z_0\) units.
Thus at \(h=M/N\), take the explicit integer threshold

\[
k=\left\lceil
\frac{2\left\{
CV[\beta^{-2/15}+(1+\log\beta)\beta^{-1/5}]
+(r/60)\log\beta+V\beta^{-2/15}\right\}}
{\log(\eta/h)}\right\rceil,
\tag{25a}
\]

using the same constant as in (24). The whole exceptional source
integral is then at most

\[
e^{-V\beta^{-2/15}}+e^{-\kappa V}.
\tag{25}
\]

Equations (20)--(21) also give
\(k\le CV\beta^{-2/15}/\log N\) for all sufficiently large \(N\),
with a finite constant depending on the fixed \(M,\kappa,r,K_0\).
The full source
domination in `terminal_normalization_equivalence.md` multiplies
(24)--(25) by at most \(2^r3^{r/2}\) for any original terminal
coordinate word and any fine gauge spectator of supremum norm at most
one. Every gauge sector and the original source contact terms remain
in that statement.

## 6. Why the physical source ratio is still open

Neither an untruncated mean logarithm nor (25) bounds the contribution
of a fixed number of exceptional low modes. The following exact
algebraic control makes that distinction explicit, without making any
claim about its occurrence in the original gauge measure.

Use the complete eight-coordinate Ginsparg--Wilson fixture already
proved in `terminal_normalization_equivalence.md`. Its parameter is
\(u\), its eight singular values equal \((1+u^2)^{-1/2}\), and its
full Pfaffian ratio is

\[
\frac{\operatorname{Pf}(C[D+t1])}{\operatorname{Pf}(CD)}
=[(1+t)^2+t^2u^2]^2.
\tag{26}
\]

Put \(u=N^2\), \(b=N/32\), and use the original physical
\(c_b=(1-b^{-1})/2\), \(t=(bc_b)^{-1}\). Then exactly

\[
c_b^4[(1+t)^2+t^2N^4]^2
=\left[\left(\frac{N+32}{2N}\right)^2+1024N^2\right]^2
\ge2^{20}N^4.
\tag{27}
\]

Add identity blocks to retain the full dimension \(12V\). Their
logarithmic contribution is zero. The average absolute logarithm and
the pressure defect per site in this algebraic family are respectively

\[
\frac{\log(1+N^4)}{3V}\longrightarrow0,
\qquad
\frac{2\log(1+N^4)}{V}\longrightarrow0.
\tag{28}
\]

If the fixed terminal rank exceeds eight, its other identity slots
multiply (27) by
\([(1+b^{-1})/2]^{(r-8)/2}\ge2^{-(r-8)/2}\); the divergence
persists. This is an algebraic nonimplication test using the existing
full real and charge structure. It is not an exhibited physical gauge
field or an obstruction to the intended construction.

The required remaining estimate is an upper bound, in original
\(Z_0\) units, for the low-quartet cofactor coefficients with their
actual transported physical rows and all charged saturation sectors.
The bound \(\sup_N Z_T/Z_0<\infty\) is still unproved. C14 and C18
remain partial; the new endpoint grants no further default partial
award and does not establish a continuum interaction or supersymmetry
claim.

## 7. Evidence and reproduction

`logarithmic_endpoint_sources.json` records all immutable input blobs.
The November definition retained here is
`yang-mills-group/OpenAI-chiral-20261115`
at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Overlap.lean`, `WilsonFrame.overlap` and `WilsonFrame.gw`,
lines 52--63. Its formula is the literal half-overlap; no Dirac-to-Majorana
or unproved positivity transfer is used. The source-file theorem inputs
are the existing separately reviewed complete Majorana results listed
above.

The accompanying `check_logarithmic_endpoint_dec09.py` checks the exact
capped-product inequalities, full source factors including zero slots,
the exponent arithmetic, finite rational entropy inequalities, and
(27). Its finite arithmetic is not a substitute for the analytic
gauge-pressure and spectral proofs. A separate signed review is required
before research acceptance.

From the repository root, the local-input replay is

```sh
python3 -I -B n1/research/joint65_20261209/overlap/check_logarithmic_endpoint_dec09.py
```

It verifies ten repository input blobs. When the separate November donor
checkout is available, add
`--external-source-root /path/to/OpenAI-chiral-20261115`; the pinned
`YM/CF/Lattice/Overlap.lean` blob is then also verified. Without that
checkout the result explicitly records the external blob as skipped
and `all_sources_verified` as false. The recorded full replay used
`--source-root /workspace/scratch/cc30ba88ed93/overlap-work/input`,
which contains all eleven immutable source files; it passed 10,738
finite assertions with no skipped input. No local Lean build is claimed.
