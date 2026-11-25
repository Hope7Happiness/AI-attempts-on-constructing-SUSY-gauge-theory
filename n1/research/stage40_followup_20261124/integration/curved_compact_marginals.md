# Simultaneous compact-field moments on intrinsically curved coarse backgrounds

**24 November 2026. Author: ChatGPT, GPT-6 Astra Pro, coordinating agent.**
**Human operator: Li Botao. Wilson–Majorana; Issue 27, C07/C12 input.**

This applies the complete relative stability theorem in
[curved_relative_stability.md](curved_relative_stability.md) to the actual
positive lifted gauge law. The result is uniform over its complete intrinsic
curvature domain, all retained holonomies and compatible finite tori. It is
not a bound for the physical gauge marginal after the retained Majorana field
has also been integrated.

## 1. The common family version of the marginal estimate

The analytic input is D. Ruelle, *Probability Estimates for Continuous Spin
Systems*, Communications in Mathematical Physics 50 (1976), 189–194,
[author-hosted primary text](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B47%5D.pdf),
Theorem 2.2, its proof on pp.190–192, and the normalization arguments in its
Appendix. We use the following uniform-family extension, and explain the
minor changes needed rather than imposing translation invariance on a curved
background.

At every site allow a different positive reference measure. Assume, uniformly
over sites and family members, that all its Gaussian moments have a common
finite upper bound. Assume a fixed bounded cube has a common positive
measure lower bound. For every subset of sites, let its energy mean the
energy with the complementary variables fixed at the specified zero value.
Require a common quadratic lower bound, a common upper bound on the bounded
cube, and a common decreasing summable two-region regularity kernel.
Then, for every positive number strictly below the common quadratic lower
coefficient, all finite marginal densities have the corresponding Gaussian
upper bound with one finite exponential constant per marginal site.

Here is why the extension preserves the proof. Ruelle's geometric
Proposition 2.1 is an estimate on nonnegative site numbers and a fixed
summable kernel; it contains neither the interaction nor the reference
measure. In the Appendix's first conditional replacement, the integrated
one-site denominator is bounded below on the same fixed cube; replace its
constant by the common lower bound. In the larger-region replacement, use
the product of these lower bounds and the product of the common Gaussian
moment upper bounds. The resulting two induction inequalities have the
same constants for every member of the family. The two inductions on the
marginal size therefore apply without change. The translation used to put
one selected large site at the origin is just a relabeling of a member of
this uniformly bounded family; equality of its interaction with the
untranslated interaction is not used in either inequality.

For a rectangular periodic lattice, use periodic maximum-coordinate balls.
Their sizes are exactly the products of `min(L_mu,2 ell+1)`. Increasing a
radius multiplies this size by no more than the corresponding covering-space
ratio, and each shell cardinality and summable-kernel row sum is bounded by
its covering-space value. The same geometric replacement proof terminates
when a ball fills the torus. The terminal event needs a separate estimate:
write `A` for the common quadratic lower coefficient, `A*<A` for the
requested marginal coefficient, `epsilon=(A-A*)/2`, `lambda_0>0` for
the bounded-cube partition lower bound per site, and `M_epsilon` for
the common Gaussian moment upper bound. On the terminal event
`sum_x |phi_x|^2 >= T |torus|`, superstability and
`Z>=lambda_0^{|torus|}` give the marginal integrand bound

\[
 e^{-A^*\sum_{x\in K}|\phi_x|^2}
 \left[\lambda_0^{-1}\max(1,M_\epsilon)e^{-\epsilon T}\right]^{|\mathrm{torus}|}.
\]

Choose the starting large-site threshold at least
`epsilon^{-1} log max(1,lambda_0^{-1} max(1,M_epsilon))`.
When the last partial ball is enlarged to fill the torus, multiply this
starting threshold by the common consecutive-ball growth-ratio bound.
Its energy then implies the displayed terminal event with the same `T`.
The bracket is at most one. This pays the full terminal-volume
normalization cost and ends the induction; no infinite sum of saturated
periodic balls is used. These are common constants. The argument gives
the same bound for all
periods, including periods one and two in coarse units. No fermion boundary
condition changes during a replacement: the full torus matrix is retained
while the specified links are set to their reference values.

The finite exponential constant of this theorem is denoted below by
`delta_R`. It is an existence constant for the explicit common inputs; no
numerically evaluated value is claimed. In particular it is independent of
the coarse background, finite volume, coupling in the stated rectangle, and
bare mass in the stated interval.

## 2. All hypotheses for the actual shifted lifted law

Use the actual full stationary vector `v` and action `mathcal H` from the
relative theorem, including the exact fine Pfaffian. Set
`phi_e=(u_e-v_e)/g`. A coarse cell has 244 links and thus 732 real coordinates.
Its reference measure is exactly

\[
 d\mu_x(\phi_x)=\prod_{e\ {
m in\ cell}\ x}
 \frac1{16\pi^2}
 \left[\frac{\sin(|v_e+g\phi_e|/2)}{|v_e+g\phi_e|/2}\right]^2
 \mathbf1_{|v_e+g\phi_e|\le2\pi}\,d^3\phi_e.
 \tag{1}
\]

For any positive `s`, its Gaussian moment is bounded by
`[(16 pi^2)^{-1}(pi/s)^{3/2}]^{244}`. On the cube where every scalar
coordinate of `phi_x` is between minus one and one, `g<=1` and
`||v||_infinity<=1/1920` give
`|v_e+g phi_e|<=sqrt(3)(1+1/1920)<pi`. Its density per link is at least
`1/(4 pi^4)`, and the cube measure is at least `(2/pi^4)^{244}`.
These are common bounds for the site-dependent measures in (1).

For every subset of cells, define the energy by setting all other
coordinates to `v` in the same complete action and subtracting its value
at `v`. The exact stationary equation removes its linear term. Equation
(26) of the relative theorem gives, on all of the support of (1),

\[
 \frac1{30672\pi^2}\sum_x|\phi_x|^2
 \le\frac{\mathcal H(v+g\phi)-\mathcal H(v)}{g^2}
 \le\left(\frac{217}{18}+\frac1{30672\pi^2}\right)
              \sum_x|\phi_x|^2.
 \tag{2}
\]

The same inequality holds on each subset with the complementary coordinates
zero. The bounded-cube partition lower bound per cell is consequently at
least

\[
 \left(\frac2{\pi^4}\right)^{244}
 \exp\left[-732\left(\frac{217}{18}
                         +\frac1{30672\pi^2}\right)\right].
 \tag{3}
\]

It remains to check two-region regularity; the kernel normalizer cannot
simply be assigned a uniform global Hessian. Subtract the linear part of
each local term at `v`. For a Wilson plaquette the exact second-order
difference is bounded in absolute value by `72 sum_{e in p}|u_e-v_e|^2`.
For an averaged-kernel term, its zero-centered upper bound is
`sum_{e in its support}|u_e-v_e|^2/18`. The shift estimate in the relative
theorem adds less than one times that square sum on rectangle (24).
Thus two is a sufficient bound for the absolute second-order difference
of this kernel term on its complete compact domain.

For disjoint cell sets, the interaction difference is a sum of precisely
the local terms meeting both sets. The three evaluations of such a term
cost twice its square-sum bound. A link meets six Wilson plaquettes and
at most eight kernel supports. The local part is therefore bounded by
the regularity kernel
`(2·2·72·6+2·2·2·8) 1_{r<=1}=1792 1_{r<=1}`. The supports are contained
in neighboring coarse cells. This argument uses the actual nonnegative
kernel and its shift comparison; it remains valid at a canceled path
average.

For the fine Pfaffian, the complete exponentially decaying two-link
Hessian in the published proof applies at every curved compact field.
A cell contains 244 links. Initial fine-site separation is at least
three times the coarse maximum-coordinate distance minus eight. Thus,
with `lambda=1/(512·2592)`, a sufficient common positive decreasing kernel
for the whole scaled action is

\[
 \Psi(r)=\left(2048e^{6\lambda}
             +749568\cdot2592^2e^{20\lambda}\right)e^{-6\lambda r},
 \qquad 749568=244\cdot3072.
 \tag{4}
\]

The factor `g^2<=1` in the rescaled Pfaffian Hessian has been bounded by
one. Twice integrating that mixed Hessian and using `2ab<=a^2+b^2`
gives exactly the regularity convention

\[
 |U(\phi_{J\cup K})-U(\phi_J)-U(\phi_K)|
 \le\frac12\sum_{x\in J}\sum_{y\in K}
       \Psi(\operatorname{dist}_\infty(x,y))
                      (|\phi_x|^2+|\phi_y|^2).
 \tag{5}
\]

Here `U` is only the scaled action in (2), on the same full torus in
all three terms. Equation (4) is summable in four dimensions. Equations
(1)–(5) verify the common-family hypotheses of section 1.

## 3. Complete simultaneous tails and exponential moments

Choose half the lower coefficient in (2). The density of every finite
cell marginal, relative to the product of the **actual shifted measures**
(1), satisfies

\[
 \boxed{\rho_K(\phi_K)
 \le\exp\left[\delta_R|K|
        -\frac1{61344\pi^2}\sum_{x\in K}|\phi_x|^2\right].}
 \tag{6}
\]

Half of this Gaussian remains after multiplying by an exponential
moment of coefficient `1/(122688 pi^2)`. Its complete one-link integral is

\[
 \frac1{16\pi^2}\int_{\mathbb R^3}
    e^{-|\phi|^2/(122688\pi^2)}\,d^3\phi
 =184032\sqrt{213}\,\pi^{5/2}.
 \tag{7}
\]

For use with a set of links, set

\[
 B_R=\max\left\{1,e^{\delta_R}
             (184032\sqrt{213}\,\pi^{5/2})^{244}\right\}.
 \tag{8}
\]

At most `|I|` cells contain a specified set of `|I|` nonforest links.
Equations (6)–(8) prove both exact estimates

\[
 \boxed{\mathbb E_{\rm lift}
    \exp\left[\frac1{122688\pi^2}
                      \sum_{e\in I}|\phi_e|^2\right]
       \le B_R^{|I|},}
 \tag{9}
\]

\[
 \boxed{\mathbb P_{\rm lift}
        (|u_e-v_e|\ge r\text{ for every }e\in I)
       \le B_R^{|I|}
              e^{-|I|r^2/(122688\pi^2g^2)}.}
 \tag{10}
\]

For `I` empty, (9) is the exact normalization one. For a nonempty set of
cells the union over one of its 244 witnessing links gives

\[
 \mathbb P_{\rm lift}
      (\text{each cell in }K\text{ contains such an excursion})
 \le\left[244B_R e^{-r^2/(122688\pi^2g^2)}\right]^{|K|}.
 \tag{11}
\]

There is no supremum over a fixed rough exterior in these statements.
They are simultaneous marginals of the actual full law; all exterior
variables have been integrated with their original weight.

## 4. Fermionic coefficients and the remaining connected estimate

The lifted Majorana gap and the exact Schur identity still give
`||D_out||<=6`. For every fixed set of complete retained rows, the
Pfaffian Gram estimate therefore multiplies (10) by at most
`6^s product_{j=1}^{2s}||v_j||` for a specified retained coefficient of
degree `2s`. This includes source saturation at a zero of the physical
coarse matrix; no division by that matrix has been made.

The stronger full canonical-source statement can use the complete global
atoms and same-exterior density identities in
[global_compact_sources_and_surgery.md](../compact/global_compact_sources_and_surgery.md).
An exterior-dependent reference polynomial must stay inside its exterior
integral. The deterministic same-exterior bound can be multiplied by
(10) only after this exact disintegration; the statement is not a
conditional probability uniform over exterior fields.

Equations (9)–(11) provide precisely the simultaneous moment input needed
by the proposed replica-swap argument. They do not themselves imply
pair separation or a connected logarithm. A complete use of that argument
must additionally prove its exact product representation, control the
oscillation of the complete interactions on hybrid good configurations,
and verify its weighted connectivity criterion. Until those steps are
proved and reviewed, C07 and C12 retain their previous status.
