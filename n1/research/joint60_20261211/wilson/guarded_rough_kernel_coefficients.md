# Complete coarse coefficients of a rough normalized kernel

Human operator: Li Botao. Authors: ChatGPT GPT-6 Astra Pro /root and
/root/overlap. Date: 11 December 2026, Asia/Shanghai.
Root supplied the exact coarse cancellation argument; overlap checked
the source guard and sharpened the common coefficient bound to two.
Both independently derived the degree-seven guard and its constants.
This bounded repair requires distinct review before use in a full
Wilson coupling theorem. It does not by itself prove that theorem.

Use the original notation of `compact_cycle_homotopy.md` at
`30547abd7e244914dc7db866fa854e93794b83bb`, Git blob
`429570b79834236de30297935413da8b197e912a`, and of
`su2_kernel_coupling_derivatives.md` in this directory.
The norm below is the same complete submultiplicative independent-slot
coarse coefficient norm as in that contour source. Rooted supports are
attached before the factors are joined.

## 1. The exact original guard dichotomy

The contour source's Section 3 proves the following dichotomy for
each original normalized 81-path kernel.

If one fine variable has `b_f >= 2 tau`, every nonforest variable of
that kernel is undeformed by the entire coarse contour. Its complete
arithmetic average `M`, hence `a=sqrt(det M)` and `Z(t a)`, is
independent of the complex coarse argument. On the original compact
cycle `0 <= a <= 1`, including a zero average.

Otherwise, after all contour changes, `||a-1|| < 1/8` in the complete
coefficient norm. This includes transition guards and kernels touching
a cell called bad by the separate, smaller GOOD threshold. A bad cell
does not automatically have zero contour guard.

Take `t=4/g^2 >= 64`. Reduce the same positive coarse domain so the
complete stationary series obeys `||a(u_*|_(g=0))-1|| <= 1/8`.
The restored scalar factor after extracting the exact classical kernel
action and its stationary prefactor is

\[
\frac{K_{3,1,g}Z(t)}{e^t}e^{t(a-f)}
[a(u_*|_{g=0})]^{-3/2}
=e^{t(a-1)}\frac{Z(t)}{Z(ta)}[a(u_*|_{g=0})]^{-3/2}.
\tag{1}
\]

Every external coarse dependence through `f` cancels exactly before
the norm is taken. All original fine variables are retained.

## 2. Undeformed denominators, including zero path average

The real Haar integral has `Z'/Z <= 1`. Therefore

\[
\log Z(t)-\log Z(ta)\le t(1-a),\qquad
0<e^{t(a-1)}Z(t)/Z(ta)\le1.
\tag{2}
\]

This first scalar factor is independent of every coarse slot. The
complete binomial majorant for the remaining stationary inverse gives

\[
\left\|e^{t(a-1)}\frac{Z(t)}{Z(ta)}[a(u_*|_{g=0})]^{-3/2}\right\|
\le(1-1/8)^{-3/2}=(8/7)^{3/2}<2.
\tag{3}
\]

Thus (3) controls all coarse coefficients, not merely real values.
No derivative of the square root at a zero average is used.

## 3. Near-identity denominators, including transition guards

In this branch the exact scalar identity is

\[
e^{t(a-1)}Z(t)/Z(ta)
=a^{3/2}\exp\{-\log(1+\varepsilon(ta))
                     +\log(1+\varepsilon(t))\}.
\tag{4}
\]

The scalar supplier bounds the absolute logarithm by `4/t` on the
full disk `|a-1| <= 1/4`. The difference in the exponent of (4)
has zero constant term at `a=1`. Cauchy's estimate and substitution
in the complete coefficient algebra therefore give

\[
\|\log(1+\varepsilon(ta))-\log(1+\varepsilon(t))\|
\le\frac4t\sum_{n\ge1}(4\|a-1\|)^n
\le\frac4t\le\frac1{16}.
\tag{5}
\]

This step explicitly converts a disk supremum into a coefficient
norm. The complete logarithm majorant of `a` and the binomial
majorant of the stationary inverse give

\[
\|a^{3/2}\|\le(8/7)^{3/2},\qquad
\|[a(u_*|_{g=0})]^{-3/2}\|\le(8/7)^{3/2}.
\tag{6}
\]

Use `exp(1/16) <= 1/(1-1/16)=16/15`. Equations (4)--(6) imply

\[
\left\|e^{t(a-1)}\frac{Z(t)}{Z(ta)}[a(u_*|_{g=0})]^{-3/2}\right\|
\le (8/7)^3\frac{16}{15}
=\frac{8192}{5145}<2.
\tag{7}
\]

Equations (3) and (7) provide one common cost of two for every
touched rough kernel in the full coarse coefficient algebra.
The kernel's original finite fine support and the complete connected
stationary support are retained. The cost follows its actual
incidence in the bad component. It is not multiplied over untouched
kernels or over the entire volume. The original stationary
composition lemma still pays rooted attachment of its coarse slots.

Coupling marks act on the entire original normalized kernel before
positive domination. On the branch containing `a=0`, differentiating
the two factors in (1) separately is invalid. The original Haar
integral cumulant bounds apply to the full factor there. In the
near-identity branch the scalar supplier and reserved coarse radius
give the marked coefficient bounds. No cancellation of rough source
coefficients or deletion of a source degree is used.

## 4. A specified three-times differentiable contour guard

The original cubic cutoff is only once continuously differentiable.
Its pullback Jacobian contains a first derivative of the cutoff, so
two coupling derivatives require three coordinate derivatives.
Keep the original cutoff notation `kappa(b)`, transition interval
`tau <= b <= 2 tau`, and guard supports. Use

\[
\kappa(b)=1-35\frac{(b-\tau)^4}{\tau^4}
 +84\frac{(b-\tau)^5}{\tau^5}
 -70\frac{(b-\tau)^6}{\tau^6}
 +20\frac{(b-\tau)^7}{\tau^7}.
\tag{8}
\]

Extend by one for `b <= tau` and zero for `b >= 2 tau`. Its first
three derivatives vanish at both endpoints. The derivative is
nonpositive, so its values lie in `[0,1]`. Direct differentiation gives

\[
\begin{aligned}
\kappa'(b)&=-\frac{140(b-\tau)^3(2\tau-b)^3}{\tau^7},
 &|\kappa'(b)|&\le\frac{35}{16\tau},\\
\kappa''(b)&=-\frac{420(b-\tau)^2(2\tau-b)^2(3\tau-2b)}{\tau^7},
 &|\kappa''(b)|&\le\frac{105}{4\tau^2},\\
\kappa'''(b)&=-\frac{840(b-\tau)(2\tau-b)
 [\tau^2-5\tau(b-\tau)+5(b-\tau)^2]}{\tau^7},
 &|\kappa'''(b)|&\le\frac{210}{\tau^3}.
\end{aligned}
\tag{9}
\]

For the last bound the bracket in (9) lies between `-tau^2/4`
and `tau^2`; also `(b-tau)(2 tau-b) <= tau^2/4`.

The first derivative budget of the contour Jacobian grows by at most
`35/24 < 2` compared with the original cubic guard. Conservatively
replace equation (22) of the contour source by

\[
M_A\le\frac{\tau e^{-50625\beta}}{210060}.
\tag{10}
\]

It leaves `J_row <= 1/4` and the same complete logarithm bound
`4 J_root/3`, with the new derivative budget. The stationary constant
and the coarse radius are reduced together. All support counts and
the exact denominator dichotomy are unchanged. The original compact
closed-cycle homotopy proof needs precisely these supports, values
and first derivative bounds.

Both coupling derivatives of the full pullback Jacobian now exist
continuously. Product differentiation retains every guard factor
and its complete fine support. The exact logarithm identities are

\[
\begin{aligned}
\partial_g\log\det(1+\mathcal J)
 &=\operatorname{Tr}[(1+\mathcal J)^{-1}\partial_g\mathcal J],\\
\partial_g^2\log\det(1+\mathcal J)
 &=\operatorname{Tr}[(1+\mathcal J)^{-1}\partial_g^2\mathcal J
 -(1+\mathcal J)^{-1}(\partial_g\mathcal J)
  (1+\mathcal J)^{-1}(\partial_g\mathcal J)].
\end{aligned}
\tag{11}
\]

Every matrix order in (11) is retained. The two derivatives of the
Jacobian use at most the third coordinate derivative of the cutoff
in (9). The guards are constant on their inner region, so any
nonzero differentiated guard still has an actual transition mark.
This repairs differentiability without deleting the shell charge.

## 5. Scope

This note proves a complete coarse restoration bound and supplies
an explicit contour guard with the required smoothness. The labelled
classical-limit action matching, simultaneous positive and weak
charges, and complete source integration still require one common
assembly theorem. No terminal inverse or score increment is asserted
by this bounded repair alone.
