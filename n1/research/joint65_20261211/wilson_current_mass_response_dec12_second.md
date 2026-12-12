# Full Wilson current coefficients under every fixed mass differentiation

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), task `november-majorana-source-pressure-20261201`, Wilson–Majorana, C14/C18 and original scalar-response interface. Human operator: Li Botao. Derivation: **ChatGPT GPT-6 Astra Pro**, `/root/wilson_supplier2`, 12 December 2026. Independent analytic review is recorded separately.

Input main: `b9c82d1090e4070ee938f74c128929838f6ef85e`. The new input is [the complete two-sided time-moment theorem](wilson_two_sided_time_dec12_second.md), SHA256 `780ad1c046f396bbb8060cf411b63b38867258125b4187ecaa1f69a0b56600e2`. Its preceding original-current, thermal and static-word sources remain unchanged. The other immutable inputs are [the exact full source metric](../team_20261124/c14/canonical_source_metric_20261125/proof.md), Git blob `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9`, and [the actual action and current](../stage30_20261124/wilson/ward/current_and_ward.md), Git blob `05529a8a27a14f7d99d927dc5f1daac5a51e85f5`.

This supplies mass-response bounds for the original full clover-current coefficients, including contacts. It is distinct from the bounded-operator continuation in PR #521: no bounded operator realization of a complete temporally extended current is assumed here. The bounds grow as the stated power of the volume.

## 1. Original mass and complete insertions

Retain the exact family and notation of the two-sided time theorem: `N=32*3^j`, `V=N^4`, `beta/log N` in its fixed positive compact interval, and real masses in a compact interval `J` inside `(-1,infinity)`. The original current components `O_i=S_mu/g`, or the corresponding complete clover–gluino probes divided by `g`, remain fixed as the mass varies. At every differentiation `N`, `beta`, every gauge variable and the original `lambda` normalization are held fixed.

The original action has `partial_m D_W=1`. With the same complete scalar insertion used in the existing mass-response work,

\[
\Sigma=\frac12\sum_{u=0}^{N-1}\sum_y
\lambda(u,y)^T C\lambda(u,y),
\qquad
\partial_m e^{-\lambda^T C D_W(m)\lambda/2}
=-\Sigma e^{-\lambda^T C D_W(m)\lambda/2}.
\tag{1}
\]

Here `C` is the original charge matrix; scalar bound constants below use the same symbol with their displayed subscripts or in the already established moment inequality. The lattice sum in (1) has exactly `V` spacetime sites. The full oriented Berezin measure is independent of this additive mass. Differentiation is performed before a change to canonical hopping variables, so no mass-dependent source normalization or Jacobian is silently omitted.

Write `A` for the complete current coefficient defined in the two-sided theorem, including its specified time and spatial labels. At each finite cutoff its numerator and `Z_m` are polynomials in `m`, and `Z_m>0` for the real mass range. Therefore all the differentiations below are ordinary exact differentiations of this original ratio.

## 2. Mixed current and scalar rosters

One local scalar in (1) is a gauge-invariant two-row polynomial on a single time slice. In the full coherent coordinates it is the sum of six ordered annihilation–creation pairs. The source metric, equations (7)–(8) and (13), supplies

\[
\left\|\widehat{\tfrac12\lambda(u,y)^TC\lambda(u,y)}\right\|
\le\frac6{1+m}.
\tag{2}
\]

This retains all original spin and adjoint color coordinates. Both adjoints have the same norm. The full unitary change from spatial to kinetic centering used in the temporal-current proof preserves this operator norm, so the scalar mark belongs to the same placement framework. For `ell` such scalars at a common time, map their entire ordered Berezin polynomial first. Expanding each of the six terms and applying the complete `2 ell`-row estimate gives the sufficient joint bound

\[
\left(\frac{12}{1+m}\right)^{\ell}.
\tag{3}
\]

Use the same whole-row map at each coincident time and the physical trace inequality between times. Expanding the original global sum consequently gives

\[
|\langle\Sigma^\ell\rangle_m|
\le\left(\frac{12V}{1+\min J}\right)^\ell,
\qquad \ell\ge0.
\tag{4}
\]

At `ell=1` use the sharper `6V/(1+min J)`. The power in (4) is an ordinary power of the full even scalar insertion, including all repeated-site and same-time products. No replacement by a product of independently mapped coincident rows is used.

Now insert `ell` individually located copies of this scalar together with `k` original currents. For separated center times there are `k+ell` placements. A scalar mark has both Schatten endpoint norms bounded by (2), so it satisfies the same `C sqrt(q)` estimates used for a current, with a constant enlarged for the fixed mass interval. Its high-exponent norm is also bounded by (2). The half-gap allocation and the chain summation from the two-sided theorem therefore apply with `k+ell` placements.

This counts operator placements, not Grassmann parity. A scalar is even; a mixed coefficient with an odd number `k` of currents vanishes, whereas a coefficient with even `k` and odd `k+ell` need not vanish.

At a collision, the complete mixed word has `k+2 ell` original fermionic rows. The scalars add no curvature, temporal link or static leg. Thus the explicit curvature price remains `beta^(k/2)` and the total static spin over transitions remains at most `k`; the complete joint contact estimate is `C_(J,k,ell,contact) beta^(5k/2)`. The fraction of tuples with any short pair is at most `5(k+ell)(k+ell-1)/(2N)`.

For `k>=2` and `k+ell>=3` the full mixed square time moment, with the supremum over all current and scalar spatial positions, is bounded by

\[
\begin{aligned}
&(k+\ell)! C^{2(k+\ell)}3^{k+\ell-2}
 [3(k+\ell)]^2(k+\ell-1)^{k+\ell-1}\\
&\quad+
\frac{5(k+\ell)(k+\ell-1)}{2N}
C_{J,k,\ell,\mathrm{contact}}^2\beta^{5k}.
\end{aligned}
\tag{5}
\]

The first term is the separated bound on `N^(-(k+ell))` times the sum over all `k+ell` center times; the second retains the remaining tuples. The `k=2,ell=0` case uses PR #519's stronger original two-current bound. In every case (5) has a finite uniform upper bound on the stated family, since

\[
\frac{\beta^{5k}}N
\le B_0^{5k}\left(\frac{5k}{e}\right)^{5k}.
\tag{6}
\]

Denote the square root of the resulting full bound by `C_(J,k,ell)`. This is just the mixed fixed-roster constant; it includes the displayed entire contact contribution. It has no asserted bound as `k` or `ell` grows.

Jensen on the `ell` scalar time and spatial averages, followed by the spatial supremum in (5), proves

\[
\left[
\frac1{N^k}\sum_{t_1,\ldots,t_k}
\sup_{x_1,\ldots,x_k}
\left|V^{-\ell}
\langle O_1(t_1,x_1)\cdots O_k(t_k,x_k)\Sigma^\ell\rangle_m\right|^2
\right]^{1/2}
\le C_{J,k,\ell}.
\tag{7}
\]

For clarity, the supremum can be moved outside the absolute scalar sum by the triangle inequality before Jensen. The full average over each scalar spatial label then costs at most its supremum; the scalar time averages remain precisely the extra counting factors in (5). Thus all `V^ell` terms of the global insertion, including every repeated label, have been counted.

## 3. Exact first derivative and every normalization term

Differentiating the original ratio gives

\[
\partial_m A
=-\langle O_1\cdots O_k\Sigma\rangle_m
+\langle O_1\cdots O_k\rangle_m\langle\Sigma\rangle_m.
\tag{8}
\]

The second term is the complete connected subtraction. Minkowski in the original current-time square norm and (2), (7) give the explicit bound

\[
\boxed{
\left[\frac1{N^k}\sum_{t_1,\ldots,t_k}
\sup_{x_1,\ldots,x_k}|\partial_m A|^2\right]^{1/2}
\le V\left(C_{J,k,1}+\frac6{1+\min J}C_{J,k,0}\right).}
\tag{9}
\]

For every integer `r>=0`, retain the whole coefficient rather than iterating a disconnected estimate. The exact formula is

\[
\boxed{\displaystyle
\partial_m^r A
=\sum_{s=0}^r
\ \sum_{\substack{\ell_0\ge0,\ \ell_1,\ldots,\ell_s\ge1\\
                         \ell_0+\ell_1+\cdots+\ell_s=r}}
\frac{(-1)^{r+s}r!}{\ell_0!\ell_1!\cdots\ell_s!}
\langle O_1\cdots O_k\Sigma^{\ell_0}\rangle_m
\prod_{j=1}^s\langle\Sigma^{\ell_j}\rangle_m .}
\tag{10}
\]

The tuple `(ell_1,...,ell_s)` is ordered. When `s=0`, there is just `ell_0=r` and the empty product equals one. This lists every denominator derivative with its exact multiplicity and sign.

To prove (10), take the Taylor series of the original undivided numerator and partition at a real mass where `Z_m>0`. The coefficients of order `ell` in their normalized series are respectively `(-1)^ell <O_1...O_k Sigma^ell>/ell!` and `(-1)^ell <Sigma^ell>/ell!`. Expand the reciprocal of the latter series by the finite-degree geometric-series identity. A product of `s` nonconstant partition terms contributes `(-1)^s`; all mass insertions together contribute `(-1)^r`; the derivative contributes `r!`. This proves (10) as an identity of finite Taylor coefficients. No convergence radius uniform in the cutoff is needed for this finite-order identity.

For example its full second derivative is

\[
\begin{aligned}
\partial_m^2 A={}&
\langle O_1\cdots O_k\Sigma^2\rangle_m
-2\langle O_1\cdots O_k\Sigma\rangle_m\langle\Sigma\rangle_m\\
&-\langle O_1\cdots O_k\rangle_m\langle\Sigma^2\rangle_m
+2\langle O_1\cdots O_k\rangle_m\langle\Sigma\rangle_m^2.
\end{aligned}
\tag{11}
\]

Here coincident scalar contacts reside in each actual `Sigma^2` coefficient. The additive mass has no bare second derivative. For logarithmic mass `tau=log(1+m)`, the different chain rule is exactly `partial_tau^2 A=(1+m)^2 partial_m^2 A+(1+m) partial_m A`; its extra scalar contact cannot be suppressed.

For every fixed `k>=2` and `r>=0`, apply (4), (7) to every term in (10). The result is the complete fixed-order bound

\[
\boxed{\displaystyle
\left[\frac1{N^k}\sum_{t_1,\ldots,t_k}
\sup_{x_1,\ldots,x_k}|V^{-r}\partial_m^r A|^2\right]^{1/2}
\le
\sum_{s=0}^r
\ \sum_{\substack{\ell_0\ge0,\ \ell_1,\ldots,\ell_s\ge1\\
                         \ell_0+\ell_1+\cdots+\ell_s=r}}
\frac{r!C_{J,k,\ell_0}}{\ell_0!\ell_1!\cdots\ell_s!}
\left(\frac{12}{1+\min J}\right)^{r-\ell_0}.}
\tag{12}
\]

This finite sum is cutoff independent for each fixed `k,r`. The powers of `V` cancel exactly because `ell_0+...+ell_s=r`. Every original connected-normalization term is included before taking absolute values. For `k=1` all coefficients and derivatives vanish by the original fermionic parity; for `k=0` the normalized coefficient is one and every positive-order derivative vanishes.

## 4. Real-mass stability of the full current source coefficient

At the same `N` and `beta`, choose two real masses whose connecting segment lies inside `J`. Integrating (9) gives

\[
\begin{aligned}
&\left[\frac1{N^k}\sum_{t_1,\ldots,t_k}
\sup_{x_1,\ldots,x_k}|A_{m_2}-A_{m_1}|^2\right]^{1/2}\\
&\quad\le V|m_2-m_1|
\left(C_{J,k,1}+\frac6{1+\min J}C_{J,k,0}\right).
\end{aligned}
\tag{13}
\]

Thus `V |m_2-m_1|` tending to zero makes the difference tend to zero in this complete original time square norm. All joint profile pairings admitted by the two-sided theorem satisfy the same estimate multiplied by their prescribed square test norm. Taylor's integral remainder and (12) similarly give the stated fixed-order control at scale `V^(-1)` without discarding any source or contact coefficient.

This is volume-dependent bare-current response. It does not imply extensive critical susceptibility, a uniform complex source radius, a critical Ward root or its determinant margin, physical inverse-spacing current control, or full scale induction. No score change is proposed. The new source-response estimate neither transfers Wilson identities to overlap nor assumes the physically required mass trajectory exists.

## 5. Finite diagnostic scope

The accompanying checker compares (10) with independent formal series division in complete six-coordinate Grassmann examples. It keeps all 64 source subsets, all scalar contacts and both signs in a two-term vacuum mixture. Direct Pfaffian polynomial recursion and direct exterior multiplication implement the two sides independently. These exact finite identities support the normalization signs and ordered-composition multiplicities; they do not prove the physical mixed-moment input or integrate the Wilson Haar measure.
