# Direct logarithmic transport and factorial low-mode source tails

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_construction`. Date: 9 December 2026, Asia/Shanghai.
Task: [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, original adjoint-overlap C14/C18 suppliers.
Input main: `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
The live Issue and its existing human ownership were read. This note changes
no ledger, criterion, normalization, field or physical source.

## 1. The original objects and exact new inequalities

Use the full thermal operator and ordered singular values in
[`running_overlap_spectral_density.md`](../../overlap_adjoint_20261205/running_overlap_spectral_density.md),
the original partition integrals in
[`mirror_join_pressure.md`](../../overlap_adjoint_20261205/mirror_join_pressure.md),
and the complete terminal source in
[`terminal_normalization_equivalence.md`](../../overlap_adjoint_20261205/terminal_normalization_equivalence.md).
Their notation is retained:

\[
N=32b,\qquad b=3^j,\qquad V=N^4,\qquad
\beta=4\log N/K_0,\qquad r=12\cdot32^4.
\tag{1}
\]

The singular values \(\sigma_i(U)\), with all \(12V\) complex
multiplicities, and \(\sigma_i(1)\) are both increasingly ordered.
The original vacuum and terminal-top densities are \(p\) and \(T_b\);
their integrals are \(Z_0\) and \(Z_T\), and the pure-gauge integral is
\(Z_1\). The existing expectations under the two complete laws are
\(\mathbb E_0\) and \(\mathbb E_T\). All physical source coefficients
continue to have the single original denominator \(Z_0\).

The free thermal spectrum obeys the explicit estimates

\[
\sigma_i(1)\ge\frac1{2N},\qquad
\#\{i:\sigma_i(1)\le t\}
\le12V\min\{1,256t^4\},\qquad
\sum_{i=1}^{12V}\sigma_i(1)^{-2}\le384V.
\tag{2}
\]

Consequently the complete ordered logarithmic displacement has the exact
vacuum bound

\[
\begin{aligned}
\mathbb E_0\sum_i
 |\log\sigma_i(U)-\log\sigma_i(1)|
\le{}&2\log\frac{p(1)Z_1}{Z_0}\\
&+2\sqrt{384V\,
       \mathbb E_0\sum_i|\sigma_i(U)-\sigma_i(1)|^2}.
\end{aligned}
\tag{3}
\]

The terminal version, including vacuum-zero saturated sectors, is

\[
\begin{aligned}
\mathbb E_T\sum_{i>r}
 |\log\sigma_i(U)-\log\sigma_i(1)|
\le{}&2\log\frac{p(1)Z_1}{Z_T}
       +\sum_{i\le r}|\log\sigma_i(1)|\\
&+2\sqrt{384V\,
       \mathbb E_T\sum_i|\sigma_i(U)-\sigma_i(1)|^2}.
\end{aligned}
\tag{4}
\]

Only the scalar inequality uses the index range \(i>r\). The original
operator, integration variables, Pfaffian and terminal source remain complete.
There is no modification of the source by a spectral operation.

## 2. Proof of the explicit free inverse-square estimate

The free half-overlap symbol \(A(k)\), introduced in
[`free_anchor.md`](../../overlap_adjoint_20261205/free_anchor.md), satisfies

\[
A(k)=\frac12\left[
1+\frac{-1+\sum_{\mu=1}^4(1-\cos k_\mu)}
{\sqrt{1+2\sum_{\mu<\nu}(1-\cos k_\mu)(1-\cos k_\nu)}}
\right].
\tag{5}
\]

The square root in (5) lies in \([1,7]\). If the numerator is negative,
division by a number at least one increases it, giving
\(A(k)\ge\frac12\sum_\mu(1-\cos k_\mu)\).
If the numerator is nonnegative, division by a number at most seven gives

\[
A(k)\ge\frac{6+\sum_\mu(1-\cos k_\mu)}{14}
\ge\frac18\sum_\mu(1-\cos k_\mu),
\tag{6}
\]

because \(\sum_\mu(1-\cos k_\mu)\le8\). Thus both cases give

\[
A(k)\ge\frac18\sum_\mu(1-\cos k_\mu)
\ge\frac{|k|^2}{4\pi^2},
\qquad k\in[-\pi,\pi]^4.
\tag{7}
\]

The last inequality follows from
\(1-\cos x=2\sin^2(x/2)\ge2x^2/\pi^2\) for \(|x|\le\pi\).
The temporal momentum is an odd multiple of \(\pi/N\); spatial momenta
are integer multiples of \(2\pi/N\). Therefore \(|k|\ge\pi/N\),
which proves the first bound in (2).

If a free singular value is at most \(t\), (7) puts its four momentum
coordinates, in units \(2\pi/N\), in a ball of radius \(Nt\).
Each coordinate interval contains at most \(2Nt+1\) allowed integers
or half-integers. When \(t<1/(2N)\) there are no such modes. Otherwise
\(2Nt+1\le4Nt\), so there are at most \(256N^4t^4\) allowed
momenta. Each momentum has four spin and three color multiplicities.
The total number is also bounded by \(12V\). This proves the counting
bound in (2) without changing the temporal prescription.

Layer integration, with the exact crossover at \(t=1/4\), now gives

\[
\begin{aligned}
\sum_i\sigma_i(1)^{-2}
&=12V+2\int_0^1t^{-3}\#\{i:\sigma_i(1)\le t\}\,dt\\
&\le12V+6144V\int_0^{1/4}t\,dt
             +24V\int_{1/4}^{1}t^{-3}\,dt\\
&=12V+192V+180V=384V.
\end{aligned}
\tag{8}
\]

## 3. Direct comparison without a logarithmic cap

Write \((x)_+=\max(x,0)\), as in the existing cofactor-tail notes.
For positive \(u,v\), integration of \(1/x\) gives
\((\log(u/v))_+\le(u-v)_+/v\). Apply this to every ordered pair
of singular values and then Cauchy--Schwarz. Equation (2) gives the
fieldwise inequality

\[
\sum_i\left(\log\frac{\sigma_i(U)}{\sigma_i(1)}\right)_+
\le\sum_i\frac{(\sigma_i(U)-\sigma_i(1))_+}{\sigma_i(1)}
\le\sqrt{384V\sum_i|\sigma_i(U)-\sigma_i(1)|^2}.
\tag{9}
\]

At a zero numerator the positive part is zero, by its limiting value.
Thus (9) is valid on every original gauge field, including exact kernels.

For each positive singular-value pair the following identity is exact:

\[
|\log\sigma_i(U)-\log\sigma_i(1)|
=-\log\sigma_i(U)+\log\sigma_i(1)
 +2\left(\log\frac{\sigma_i(U)}{\sigma_i(1)}\right)_+.
\tag{10}
\]

The complete positive densities satisfy

\[
p=\prod_i\sigma_i^{1/2},\qquad
0\le T_b\le\prod_{i>r}\sigma_i^{1/2},\qquad
\mathbb E_0[1/p]\le Z_1/Z_0,\qquad
\mathbb E_T[1/T_b]\le Z_1/Z_T.
\tag{11}
\]

The final two inequalities follow by multiplication by the original
density on its positive support. Jensen's inequality and monotone
convergence give

\[
\mathbb E_0\sum_i(-\log\sigma_i)\le2\log(Z_1/Z_0),
\qquad
\mathbb E_T\sum_{i>r}(-\log\sigma_i)\le2\log(Z_1/Z_T).
\tag{12}
\]

On the support of each law all of its logarithms in (12) are finite
almost everywhere. The density bounds in (11) treat the exceptional
zero sets without division by a vanishing physical Pfaffian.
Sum (10), use (12), then use (9) and Cauchy--Schwarz in the gauge
probability. Since \(\sum_i\log\sigma_i(1)=2\log p(1)\), this
proves (3). For (4) use exactly the same argument on \(i>r\) and
restore the omitted free logarithms explicitly. No actual interacting
inverse spectral moment is assumed.

The imported estimates, with their fixed-\(K_0\), fixed-terminal-resolution
constants, are

\[
\log\frac{p(1)Z_1}{Z_0}
\le CV(1+\log\beta)\beta^{-1/5},\qquad
Z_T\ge2^{-r/2}Z_0,
\tag{13}
\]
\[
\mathbb E_0\sum_i|\sigma_i(U)-\sigma_i(1)|^2\le CV\beta^{-1/3},
\qquad
\mathbb E_T\sum_i|\sigma_i(U)-\sigma_i(1)|^2\le CV\beta^{-1/3}.
\tag{14}
\]

Here and below \(C\) is a finite positive constant independent of
\(N\), obtained from the already proved uniform constants and the
explicit factors above. Its fixed parameters are unchanged. Equations
(3)--(4) therefore give

\[
\frac1{12V}\mathbb E_0\sum_i
 |\log\sigma_i(U)-\log\sigma_i(1)|
\le C\left[\beta^{-1/6}+(1+\log\beta)\beta^{-1/5}\right],
\tag{15}
\]
\[
\frac1{12V}\mathbb E_T\sum_{i>r}
 |\log\sigma_i(U)-\log\sigma_i(1)|
\le C\left[\beta^{-1/6}+(1+\log\beta)\beta^{-1/5}\right]
 +\frac{r\log(4N)}{12V}.
\tag{16}
\]

The terminal correction uses
\(\sum_{i\le r}|\log\sigma_i(1)|\le r\log(2N)\) and the
second inequality of (13). The principal decay exponent in the earlier
[`logarithmic_endpoint_dec09.md`](../../joint65_20261209/overlap/logarithmic_endpoint_dec09.md)
was \(2/15\). The direct inverse-square comparison improves it to
\(1/6\), by the exact difference \(1/6-2/15=1/30\).
It is a stronger leading rate for the same complete laws. The new
terminal finite-size correction \(r\log(4N)/(12V)\) is larger than
the older \(r\log(2\beta^{1/30})/(12V)\); no assertion that the
new terminal right side is smaller at every finite \(N\) is made.
Both proved bounds remain available, and their minimum is valid.

## 4. Improved physical-window count

Keep \(K_h=\#\{i:\sigma_i(U)\le h\}\) from the existing count notes.
For \(0<h<\eta\le1\), every index counted by \(K_h\) but with
\(\sigma_i(1)>\eta\) costs at least \(\log(\eta/h)\) in the
absolute logarithmic displacement. Thus

\[
\mathbb E_0K_h\le12V\min\{1,256\eta^4\}
 +\frac{\mathbb E_0\sum_i|\log\sigma_i(U)-\log\sigma_i(1)|}
 {\log(\eta/h)},
\tag{17}
\]
\[
\mathbb E_TK_h\le r+12V\min\{1,256\eta^4\}
 +\frac{\mathbb E_T\sum_{i>r}|\log\sigma_i(U)-\log\sigma_i(1)|}
 {\log(\eta/h)}.
\tag{18}
\]

At fixed physical threshold \(h=M/N\), take
\(\eta=\beta^{-7/24}\). For sufficiently large \(N\),

\[
\eta^4=\beta^{-7/6},\qquad
\log(\eta/h)=\log N-\frac7{24}\log\beta-\log M
\ge\frac12\log N.
\tag{19}
\]

For \(\beta\ge1\), maximizing \((\log\beta)\beta^{-1/30}\)
gives the explicit inequality

\[
(1+\log\beta)\beta^{-1/5}
\le(1+30/e)\beta^{-1/6}.
\tag{20}
\]

Equations (15)--(20), with \(\log N=K_0\beta/4\), imply

\[
\mathbb E_0K_{M/N}\le CV\beta^{-7/6},\qquad
\mathbb E_TK_{M/N}\le Cr+CV\beta^{-7/6}
\tag{21}
\]

for every sufficiently large \(N\), with fixed \(M,K_0,r\).
The full physical-window count still grows with \(V\); (21) is not
a bound on the inverse weight of a fixed low quartet.

## 5. Exact factorial suppression in original vacuum units

There is a stronger undivided source-tail bound, beyond the expectation
comparison. The free counting bound (2) gives for every ordered index

\[
\sigma_i(1)\ge\left(\frac{i}{3072V}\right)^{1/4}.
\tag{22}
\]

Fix an integer \(1\le k\le12V-r\) and a field with
\(K_h\ge r+k\). In (11), the first \(k\) retained singular values
are at most \(h\). Compare them individually with their free partners.
Use (9) only for the other retained slots. The result is the fieldwise,
complete-source inequality

\[
\begin{aligned}
T_b(U)\le{}&p(1)(2N)^{r/2}
\left[(3072Vh^4)^k\frac{r!}{(r+k)!}\right]^{1/8}\\
&\times\exp\!\left[
\sqrt{96V\sum_i|\sigma_i(U)-\sigma_i(1)|^2}\right].
\end{aligned}
\tag{23}
\]

Indeed the omitted free prefix costs at most \((2N)^{r/2}\).
The first \(k\) retained factors contribute

\[
h^{k/2}\prod_{i=r+1}^{r+k}\sigma_i(1)^{-1/2}
\le h^{k/2}(3072V)^{k/8}
       \left(\frac{r!}{(r+k)!}\right)^{1/8}.
\tag{24}
\]

The remaining positive log ratios cost one half of (9), which is exactly
the exponent in (23). If more than \(r\) exact zero singular values
occur, \(T_b=0\), and (23) remains valid. Vacuum-zero sectors with
at most \(r\) zeros have not been removed.

Take the original energy shell \(\beta E\le A_0V\) from
[`running_terminal_rank.md`](../../overlap_adjoint_20261205/running_terminal_rank.md).
On this shell the deterministic version of the spectral comparison
bounds \(\sum_i|\sigma_i(U)-\sigma_i(1)|^2\) by
\(CV\beta^{-1/3}\), where the same named constant may also depend
on fixed \(A_0\). Integrating (23) over the full gauge law and using
(13) gives

\[
\begin{aligned}
&\frac1{Z_0}\int_{\{K_h\ge r+k,\ \beta E\le A_0V\}}
  T_b(U)\prod_pW_\beta(U_p)\,dU\\
&\quad\le\exp\!\left[
 CV\left\{\beta^{-1/6}+(1+\log\beta)\beta^{-1/5}\right\}
 +\frac r2\log(2N)
 +\frac18\log\left\{(3072Vh^4)^k\frac{r!}{(r+k)!}\right\}
\right].
\end{aligned}
\tag{25}
\]

The constant in (25) is the sum of the actual imported pressure constant
and the square root of 96 times the imported deterministic spectral
constant. Every earlier inequality (2)--(12), (17)--(18), and
(22)--(24) has only explicit numerical factors or original integrals.

For each fixed \(\kappa>0\), the established original-vacuum energy
estimate permits choosing \(A_0\) so that the omitted shell contributes
at most \(e^{-\kappa V}\). At \(h=M/N\), choose \(k\) to be the
least integer in \([1,12V-r]\) satisfying the entirely explicit
factorial condition

\[
\begin{aligned}
\log\frac{(r+k)!}{r!}-k\log(3072M^4)
\ge{}&8CV\left\{\beta^{-1/6}+(1+\log\beta)\beta^{-1/5}\right\}\\
&+4r\log(2N)+8V\beta^{-1/6}.
\end{aligned}
\tag{26}
\]

Here \(C\) is exactly the constant used in (25); it is not replaced
by an unspecified tail threshold. The condition has a solution for all
sufficiently large \(N\), and one can choose it with

\[
k\le\left\lceil
\frac{4\{C(2+30/e)+2\}\,V\beta^{-1/6}}{\log N}
\right\rceil.
\tag{27}
\]

To verify (27), use \((r+k)!/r!\ge k!\) and
\(\log k!\ge k\log k-k\). For the trial integer on the right of
(27), the logarithm \(\log[k/(3072eM^4)]\) is at least
\(2\log N\) eventually. Equation (20) bounds the first term on
the right of (26) by \(8C(2+30/e)V\beta^{-1/6}\). For sufficiently
large \(N\), \(4r\log(2N)\le8V\beta^{-1/6}\). Thus the entire
right side of (26) is at most
\(8\{C(2+30/e)+2\}V\beta^{-1/6}\), whereas the trial integer
makes its left side at least \(2k\log N\), which is no smaller.
The trial integer divided by \(12V-r\) tends to zero, so it is
eventually allowed. This proves (27) with exactly the same \(C\)
as (25)--(26).

For this \(k\), the full, unmodified exceptional source integral obeys

\[
\frac1{Z_0}\int_{\{K_{M/N}\ge r+k\}}
 T_b(U)\prod_pW_\beta(U_p)\,dU
\le e^{-V\beta^{-1/6}}+e^{-\kappa V}.
\tag{28}
\]

For every original terminal coordinate word and every fine gauge
spectator of supremum at most one, its absolute exceptional integral is
bounded by \(2^r3^{r/2}\) times (28), by the complete source
domination theorem. This retains every contact and singular saturation
sector in the original vacuum units.

## 6. Scientific scope and remaining estimate

Equations (3)--(4) replace the capped logarithmic comparison by direct
transport against the integrable free inverse square. Equation (23)
retains the exact factorial dependence on how many low modes must be
paid for by the original terminal source. Equations (26)--(28) give a
smaller count threshold, with \(\beta^{-1/6}\) replacing
\(\beta^{-2/15}\) in its extensive numerator. The displayed
exceptional source integral still tends to zero, but
\(e^{-V\beta^{-1/6}}\) is larger than
\(e^{-V\beta^{-2/15}}\) for \(\beta>1\); it is not a faster decay
bound. The exact factorial inequality (25) supplies the full tradeoff
between the threshold and the chosen source-integral bound.

For fixed \(k\), the factorial factor does not defeat the extensive
positive term in (25). The original bound
\(\sup_N Z_T/Z_0<\infty\), the absolute integrals of charged
low-quartet residues, and the physically calibrated interacting
trajectory remain unproved. This result strengthens already partial
C14/C18; it requests no new partial award and supplies no D08/D09/D12
reconstruction or E09/E11/E16 current closure.

The November source was read directly at
`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Overlap.lean`, lines 52--63, Git blob
`87963f7dd352d0ef4ef29b075298251b2d95ad86`.
Only the literal full half-overlap definition and its Ginsparg--Wilson
identity are inherited; the donor restricted-field construction is not
transferred. The repository source manifest records the immutable blobs
used in this proof. The exact finite checker validates its displayed
algebra and scalar estimates, separately from this analytic proof of
the stated volume and cutoff estimates. No Lean build is claimed.

## 7. Reproduction

From the repository root, the complete nine-source replay is

```sh
python3 -I -B n1/research/joint60_followup_20261209/overlap/check_uncapped_logarithmic_transport.py --external-source-root /path/to/OpenAI-chiral-20261115
```

The author executed this command with the exact donor file under
`/workspace/scratch/1fb31b502fa0/overlap-donor-source`. It passed
**6,615 exact assertions**, including all nine immutable source blobs
and their SHA-256 values. The adjacent JSON receipt records that actual
command, interpreter and result. Omitting `--external-source-root`
explicitly reports the donor as unsupplied and gives 6,613 assertions;
it does not claim a complete source replay.

The 192-slot scalar-source fixtures check the complete undivided
inequalities and include both vacuum-null strata and nonzero saturated
terminal readings. They are exact algebraic controls, not physical gauge
configurations. The thermal counting checks retain all momenta and all
four spin and three color multiplicities. Rational enclosing intervals
for logarithms are obtained from a convergent series with an explicit
rational remainder; no floating-point diagnostic is labeled exact.
