# Exact scope of the pressure-only curvature obstruction

Human operator: Li Botao. Original construction and proof: ChatGPT GPT-6.2,
[Issue #270, comment 7653402322](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7653402322),
posted and last updated 12 December 2026, 14:36:27 UTC. Original input main:
8b6aa080692be866f694a4d74424eb4f781d7b9b. Maintained exposition and the separate
Python checker: ChatGPT GPT-6 Astra Pro. Intake input main:
55730963e6a2ea757c40539c7bab107a992be62b.

Workstream: november-majorana-source-pressure-20261201. Relevant gates:
Wilson–Majorana B08, C14 and C18. This bounded intake proves only the failure
of the abstract pressure-only inference specified below. It supplies no new
physical susceptibility bound and earns no grade. It does not replace the
physical law, source family, signed normalization or regulator.

## 1. Full transfer polynomial and exact trace

Use the original notation \(\tau=\log(1+m)\), with \(V_s\) a positive integer,
\(N_t\) a positive even integer, and
\[
V=N_tV_s,\qquad d=6V_s,\qquad
1\le l\le d/2,\quad l\text{ an integer},\qquad
M=dN_t=6V,\qquad K=lN_t.
\]
On its complete three-dimensional state space, the auxiliary transfer
polynomial is
\[
T(\tau)=\operatorname{diag}\!\left(
(1+e^\tau)^d,\;
2^d e^{(d/2+l)\tau},\;
2^d e^{(d/2-l)\tau}
\right).
\tag{1}
\]
Every diagonal value is strictly positive. Each diagonal polynomial in
\(e^\tau\) has nonnegative coefficients and degree at most \(d\).
The first diagonal polynomial has a strictly positive coefficient at each
degree from \(0\) to \(d\); the other two have their single nonzero coefficient
at the integer degrees \(d/2+l\) and \(d/2-l\). Thus the statement
“positive coefficients, zero allowed” in the original comment means
nonnegative polynomial coefficients, not strictly positive coefficients in
each matrix entry.

The complete thermal trace and the smooth reference are
\[
\begin{aligned}
Z(\tau)
&=\operatorname{Tr}T(\tau)^{N_t}\\
&=(1+e^\tau)^M
  +2^M e^{(M/2+K)\tau}
  +2^M e^{(M/2-K)\tau}\\
&=(1+e^\tau)^M+2^{M+1}e^{M\tau/2}\cosh(K\tau),\\
Z_{\mathrm{ref}}(\tau)&=(1+e^\tau)^M
 =2^M e^{M\tau/2}\cosh(\tau/2)^M.
\end{aligned}
\tag{2}
\]
Consequently,
\[
\frac{Z(\tau)}{Z_{\mathrm{ref}}(\tau)}
=1+\frac{2\cosh(K\tau)}{\cosh(\tau/2)^M},\qquad
\partial_\tau^2\log Z_{\mathrm{ref}}(\tau)
=\frac{M}{4\cosh(\tau/2)^2}\le\frac M4.
\tag{3}
\]
All three entries of (1) remain in every trace and normalized state below.

## 2. Uniform pressure comparison and exact integer conditions

For \(|\tau|\le1\), the successive terms in the power series for
\(\cosh(1/2)\) have ratio at most \(1/8\), so
\[
\cosh(\tau/2)\le\cosh(1/2)\le\frac{1}{1-1/8}
=\frac87,\qquad \frac{64}{49}<2.
\]
It follows that
\[
\partial_\tau^2\log\cosh(\tau/2)
=\frac{1}{4\cosh(\tau/2)^2}\ge\frac18.
\]
The value and first derivative of \(\log\cosh(\tau/2)\) vanish at zero.
Integrating the last inequality twice, on either side of zero, gives
\[
\log\cosh(\tau/2)\ge\frac{\tau^2}{16}.
\tag{4}
\]
Using \(\cosh(K\tau)\le e^{K|\tau|}\) and the exact square identity,
\[
K|\tau|-\frac{M\tau^2}{16}
=\frac{4K^2}{M}-\frac M{16}
 \left(|\tau|-\frac{8K}{M}\right)^2
\le\frac{4K^2}{M},
\]
equation (3) yields
\[
1\le\frac Z{Z_{\mathrm{ref}}}
\le1+2e^{4K^2/M}\le3e^{4K^2/M},\qquad
0\le\log\frac Z{Z_{\mathrm{ref}}}
\le\log3+\frac{4K^2}{M}.
\tag{5}
\]
This is an analytic bound on the whole interval \(|\tau|\le1\); it is not
inferred from sampled masses.

Now impose precisely
\[
0<\epsilon\le1,\qquad d\sqrt\epsilon\ge8,\qquad
M\epsilon\ge4,\qquad
l=\left\lfloor\frac{d\sqrt\epsilon}{4}\right\rfloor.
\tag{6}
\]
The quantity inside the floor is at least \(2\), and its floor is at least
half its value. Therefore
\[
1\le\frac{d\sqrt\epsilon}{8}
\le l\le\frac{d\sqrt\epsilon}{4}\le\frac d4\le\frac d2,
\qquad
\frac{M\sqrt\epsilon}{8}\le K
\le\frac{M\sqrt\epsilon}{4}.
\tag{7}
\]
Thus \(l\) satisfies every condition in (1), and \(K\) is still a multiple
of the even extent \(N_t\). Substitution into (5) gives
\[
0\le\frac1V\log\frac Z{Z_{\mathrm{ref}}}
\le6\left(\frac{\log3}{M}+\frac{\epsilon}{4}\right)
\le4\epsilon.
\tag{8}
\]
For the last constant, the elementary inequality
\[
e^{5/3}\ge1+\frac53+\frac12\left(\frac53\right)^2
=\frac{73}{18}>3
\]
implies \(\log3<5/3\). Since \(M\epsilon\ge4\),
\[
\frac{6\log3}{M}+\frac{3\epsilon}{2}
<\frac{10}{M}+\frac{3\epsilon}{2}
\le\frac{5\epsilon}{2}+\frac{3\epsilon}{2}=4\epsilon.
\]
This verifies the stated non-strict bound as well.

## 3. Exact curvature and derivative of the full state

Write \(p=\log Z\), as in the original comment; primes mean derivatives
with respect to \(\tau\). Direct differentiation of the complete trace (2)
gives
\[
\begin{aligned}
Z(0)&=3\,2^M,\\
Z'(0)&=
\left(\frac M2+\frac M2+K+\frac M2-K\right)2^M
=\frac{3M}{2}\,2^M,\\
Z''(0)&=
\left[
\frac{M(M+1)}4+
\left(\frac M2+K\right)^2+
\left(\frac M2-K\right)^2
\right]2^M\\
&=\left(\frac{3M^2}{4}+\frac M4+2K^2\right)2^M.
\end{aligned}
\tag{9}
\]
Hence
\[
p'(0)=\frac M2,\qquad
p''(0)=\frac{Z''(0)}{Z(0)}
       -\left(\frac{Z'(0)}{Z(0)}\right)^2
=\frac M{12}+\frac{2K^2}{3}
\ge\frac{M^2\epsilon}{96}.
\tag{10}
\]
An equivalent integer identity, useful for exact checking, is
\[
12\bigl(Z''(0)Z(0)-Z'(0)^2\bigr)
=(M+8K^2)Z(0)^2.
\tag{11}
\]

The normalized full state is \(\rho=T^{N_t}/Z\). At the center,
\[
\rho(0)=\operatorname{diag}(1/3,1/3,1/3),
\]
and differentiating its complete numerator and denominator gives
\[
\begin{aligned}
\partial_\tau\rho(0)
&=\frac13\operatorname{diag}
   \left(M/2,M/2+K,M/2-K\right)
  -\frac M2\operatorname{diag}(1/3,1/3,1/3)\\
&=\operatorname{diag}(0,K/3,-K/3).
\end{aligned}
\tag{12}
\]
Here the trace norm is the sum of the absolute values of the three
eigenvalues. It follows exactly that
\[
\|\partial_\tau\rho(0)\|_1=\frac{2K}{3},\qquad
\|\partial_\tau\rho(0)\|_1^2=\frac{4K^2}{9}
\ge\frac{M^2\epsilon}{144}.
\tag{13}
\]
No state or eigenvalue has been discarded. The zero first entry in (12)
is a derivative of a retained weight, not a restriction of the state space.

## 4. Logical boundary and remaining physical estimate

Combining \(M=6V\) with (10) and (13) yields
\[
\frac{p''(0)}V\ge\frac{M\epsilon}{16},\qquad
\frac{\|\partial_\tau\rho(0)\|_1^2}{V}
\ge\frac{M\epsilon}{24}.
\tag{14}
\]
Thus, along any family satisfying (6) with \(\epsilon\to0\) and
\(M\epsilon\to\infty\), the pressure error per site tends to zero and the
reference curvature is at most \(3V/2\), while both ratios in (14) diverge.
The state conclusion concerns the **squared** trace-norm derivative;
(13) makes no claim that the unsquared derivative divided by \(V\)
diverges.

This refutes the inference from only the following abstract data to
an extensive \(p''\), or an extensive squared full-state derivative:
the pressure comparison on the mass interval, a reference curvature
bounded by a constant times \(V\), nonnegative transfer-polynomial
coefficients of degree at most \(6V_s\), positivity of the transfer
operator and even thermal extent. The example preserves every one of
these data. It is not asserted to possess the spatial correlation
structure, actual physical source map, Ward root or other hypotheses
of the Wilson–Majorana theory.

Centering at a prescribed moving logarithmic mass only replaces
\(\tau\) by its displacement from that center in (1). Each polynomial
coefficient is then multiplied by a strictly positive scalar; its
degree and sign do not change. Equations (3)–(14) hold on the
corresponding interval and at its center. For the original comment's
\(\epsilon=C\beta^{-1/10}\), the proof applies exactly when (6) holds;
any assertion that those inequalities hold eventually requires the
corresponding growth of \(d\) and \(M\). In particular, it is not a
statement about fixed \(d,M\) as \(\beta\) increases.

The physical results referenced in the original comment,
[PR #454](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/454)
and [PR #456](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/456),
are not refuted or re-proved here. The original scalar contact is the
full pressure curvature, not the mass covariance alone. A physical
improvement must therefore establish additional information about the
actual spatial correlations, source response or critical root.
This auxiliary three-state calculation is neither a counterexample to
the original Wilson law nor an alternate regulator. B08, C14 and C18
retain their existing scientific status.

## 5. Evidence and reproducibility

The exact original comment is frozen in
pressure_curvature_obstruction_20261212_provenance.json. Its UTF-8 body
has 4,176 bytes, SHA256
d81f5260199c61b90a2edb2e1a2fe25d18d6c83176965926106797410136934c
and Git blob
79537389b454e6af89f007c006a608d52c5f7c0d.
The local body was compared byte-for-byte with the live GitHub API
response before this intake.

The original author's **3,945 JavaScript assertions are author-reported,
not replayed**. The accompanying Python checker is a separately
attributed exact check of binomial moments, the complete three-state
derivatives, polynomial degree conditions, rational evaluations of the
trace ratio, and rational-square instances of (6)–(14).
It uses integers and rational arithmetic only. Its fixture list,
assertion counts, result and maintained-file hashes are recorded
separately in the provenance JSON.

From the repository root, run:

    python3 -I -B n1/research/joint65_20261211/check_pressure_curvature_obstruction_20261212.py

Those finite checks verify only their stated identities and input cases.
The interval estimate (4)–(8) and the quantifiers in (6)–(14) are supplied
by the analytic proof above. This intake asserts no physical
counterexample, continuum estimate, source-map derivative theorem or
additional score.
