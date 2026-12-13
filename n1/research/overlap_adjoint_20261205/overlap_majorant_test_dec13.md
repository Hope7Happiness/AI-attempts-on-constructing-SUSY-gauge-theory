# A real polynomial test for the fourth-order majorant

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **160addf3f62372f35f9bef81ad3b6382faa6ed7f**.

## 1. What the test decides

Use the [finite hard derivatives (1)–(3)](overlap_hard_jets_dec13.md)
**b7e0a41127edc8aa2d41653fb5dc53826eb0e506**
for the same thermal adjoint half overlap, positive
Majorana sign and exponent, Haar variables and full
gauge weight. Fix $N=32b$, $b=3^i\ge3$, $V=N^4$ and
finite $\beta$. Use the unrestricted reference $dy$
on first coarse links and frames or prescribe the
straight terminal products $W$ and omit the solved
links. Write $z_j$ for the hard integral of the
original gauge density $\omega$ times the Pfaffian
coefficient of $m^{2j}$. On the open set
$U=\{y:\rho(y)=\max_h\omega(y,h)>0\}$ use the
finite hard derivative norms $J_j$ from that proof.
Put $F=J_1^2/J_0$ on $U\cap\{J_0>0\}$ and zero
elsewhere. The following three conditions are equivalent.

1. The uncentered integral $\int_{\{z_0>0\}} z_1^2/z_0\,dy$
   is finite.
2. $F$ is locally integrable everywhere **inside** $U$.
3. For some $\gamma>0$,
   $\int_{\{z_0>0\}} z_1^{2+\gamma}/z_0^{1+\gamma}\,dy$
   is finite.

At this cutoff these are a single finite real polynomial
test, given in §3. In particular the set of prescriptions
$W$ passing the test is semialgebraic, meaning defined
by a finite Boolean combination of polynomial sign
conditions. The test is independent of finite $\beta$.
On a passing integral the actual first conditional
variance with the [moving analytic reading](overlap_fourth_response_dec13.md)
**4f7fa838ded65a7e19e92a4ebf1567b3e84b1313**
is four times continuously differentiable with a
positive Hölder exponent for its fourth derivative.

This decides the **majorant** in principle, without
computing its truth value for the full lattice.
Failure does not imply divergence for a specified
reading. The latter has the additional squared
difference of conditional means. No bound uniform
in $N$ or in $W$ is asserted.

## 2. Geometry of the domain

For [the gauge bump and its convolution §1](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**
positivity of $w(g)$ is equivalent to existence of a
unit quaternion $v$ with both
$240^2(2-\operatorname{Tr}v)<1$ and
$240^2(2-\operatorname{Tr}(g^{-1}v))<1$.
Strict inequalities witness a positive Haar volume.
All link operations, including the solved terminal
words, are polynomial in unit quaternion coordinates.
Thus $U$ is open and semialgebraic by projection
over the hard variables and the finitely many witnesses.
The same description with $W$ variable is uniform.
The graph of $F$ is semialgebraic by the hard derivative
construction. In particular no exponential occurs in
these sets.

Use Euclidean distance in the ambient quaternion
coordinates of the independent variables. Write
$d(y)$ for the distance to the complement of $U$
in the compact product of groups, clipped above at one.
Use one if the complement is empty. This is
semialgebraic by quantifying over the complement.
For every integer $l>0$,

$$
                 \rho(y)\le C_l d(y)^l.                              \tag{1}
$$

Indeed at a point outside $U$ and for every fixed hard
field some face weight is zero. Every derivative of
this face weight is zero there. In the convolution
integral for each integration point either the first
bump vanishes or the second and all its derivatives
vanish. The exponential factor preserves this property.
Taylor's theorem along short group arcs to a nearest
complement point gives (1), with uniform constants by
compactness. Arc lengths are bounded by a constant
times chord distance. For distance one use boundedness.
No differentiability of the maximum is needed.

## 3. A finite volume test without evaluating volumes

Use finitely many closed boxes in stereographic
coordinates covering the compact group product,
with charts defined on larger boxes. For each sphere
take the two projections and boxes $[-1,1]^3$ whose
images cover both hemispheres. These maps are rational,
and the Haar densities are bounded above and below
on the boxes. For $0<r\le1$, $t\ge1$ let $E_{r,t}$
be the part of one such box where $d(y)\ge r$ and
$F(y)\ge t$. For any semialgebraic subset $E$ of a
box $[-1,1]^n$ define $M(E)$ recursively. At $n=0$
take one or zero according as the point is in $E$
or absent. At $n\ge1$ write $E_x$ for the last
coordinate section above $x$ in dimension $n-1$.
Using ordinary length, put

$$
       M(E)=\sup_{0<s\le2}
         s\,M\big(\{x:\operatorname{length}(E_x)\ge s\}\big).
$$

This is semialgebraic in any parameters. After real
quantifier elimination a section is specified by a
fixed list of polynomial sign tests. Discard section
polynomials identically zero after specialization.
The others have at most the sum of their degrees
in distinct roots. Order the roots in the interval,
include the endpoints, and sum lengths of included
intervals testing their midpoints. This expresses the
length by a finite formula. The supremum is likewise
expressible by upper bounds and arbitrarily close
lower approximants.

For every $0<\eta<1$ the Lebesgue volume satisfies

$$
       M(E)\le |E|\le C_{n,\eta}M(E)^{1-\eta}.                       \tag{2}
$$

The lower bound follows by induction on each threshold
$s$. For the upper bound use the inductive estimate
on the threshold set. Its volume is at most
$C_{n-1,\eta}(M(E)/s)^{1-\eta}$. Integrate over
$0<s\le2$ by the layer formula. This also works for
$M(E)=0$.

The test is, **in each box**,

$$
 \boxed{\displaystyle
       \forall\,0<r\le1,\qquad
             \lim_{t\to\infty} t M(E_{r,t})=0 .}                     \tag{3}
$$

A limit here uses the usual positive tolerance,
eventual threshold and all larger real $t$, hence
only real quantifiers. For completeness one can
eliminate one quantified variable at a time as follows.
Branch on degrees after specialization. For a Boolean
sign condition in one variable, form the product of
its nonconstant polynomials. Check the two eventual
sign patterns at infinity and the patterns at all
real roots of that product and of its derivative.
Between consecutive distinct roots there is a derivative
root by Rolle's theorem. Constants are tested directly.
For a nonconstant root polynomial $P$ take its square-free
part by Euclidean division with branching on zero
coefficients. In the quotient by this part, for each
product $q$ of test polynomials with exponents $0,1,2$,
the signature of the real bilinear form

$$
             (u,v)\longmapsto
                  \operatorname{Tr}(\text{multiplication by }quv)
$$

is the sum of signs of $q$ over distinct real roots.
Indeed the quotient splits by evaluation into real
and conjugate-pair factors. A real factor contributes
that sign. A complex factor gives the form twice the
real part of $quv$, of signature zero even if $q=0$.
The three functions $1,s,s^2$ on signs $-1,0,1$
are linearly independent. Their tensor products
therefore recover each sign-pattern count from the
signatures. All these matrices and their signatures
use rational operations and sign tests, by congruence
elimination using a nonzero diagonal pivot or a sum
of two basis vectors for a nonzero off-diagonal entry.
Clear denominators on each branch. Negation handles
universal quantifiers. This proves the finite projection
claim used here and in §2.

## 4. Why the endpoint improves

Condition 1 implies 2 by the lower estimate (3) in
the hard derivative proof, since $\rho$ is continuous
and positive on each compact subset of $U$. Condition
2 implies (3) by (2) and the vanishing integral of
the integrable tail on each such compact set.

Suppose (3) holds. We detail the growth argument
because mere convergence of $t|E_{r,t}|$ to zero
for general measurable sets would not suffice.
There are $a>0$ and a finite $A(r)$ with at most
polynomial growth in $1/r$ such that

$$
              M(E_{r,t})\le A(r)t^{-1-a}\qquad(t\ge1).              \tag{4}
$$

In fact write a quantifier-free description of the
graph of $u=t M(E_{r,t})$ in variables $(r,x,u)$
with $x=1/t$. Hold $r$ fixed. At each graph point
at least one defining polynomial, nonzero as a
polynomial in $(x,u)$, vanishes. Otherwise strict
signs persist on a neighborhood, contradicting the
single value of $u$. Remove all common powers of
$x$ from each nonzero polynomial after specialization.
The remainder has the form $P(u)+xR(x,u)$ with
$P$ nonzero. If $P$ has vanishing order $j$ at
zero, then $|P(u)|\ge c_r |u|^j$ for sufficiently
small positive $u$. The case $j=0$ excludes those
roots when $x$ is sufficiently small. Otherwise
$u\le C_r x^{1/j}$ by boundedness of $R$ near
the origin. Since $u\to0$ and all $j$ are bounded
by the fixed maximum degree in $u$, one may take
$a$ the reciprocal of one plus this maximum degree.
This covers identically zero values too.

Take $A(r)=1+\sup_{t\ge1}t^{1+a} M(E_{r,t})$.
It is finite by the preceding estimate and bounded
box size, semialgebraic by rationality of $a$, and
nonincreasing in $r$. For small $r$ apply the same
graph argument to its value as an unknown. Each
possible nonzero polynomial has highest nonvanishing
coefficient bounded below in modulus by $c r^L$
for some finite $L$ after excluding finitely many
positive roots near zero. All coefficients are bounded.
For a root of modulus larger than one divide the
polynomial by the next-to-highest power of the
unknown to obtain the bound $C r^{-L}$. Constant
polynomials supply no roots. This proves (4).

Choose $\eta$ so $(1+a)(1-\eta)>1$, then choose
$q>1$ with $q<(1+a)(1-\eta)$. Integrating (2)
and (4) against $qt^{q-1}\,dt$ from one to infinity
and adding the bounded lower part yields

$$
       \int_{\{d\ge r\}} F^q\,dy\le C r^{-L'}
$$

for a finite $L'$ after taking all boxes. By (1)
the integral of $\rho^{1/2} F^q$ is finite on $U$.
Indeed sum the shells $2^{-n-1}<d\le2^{-n}$ for
integers $n\ge0$ with $l/2>L'$ in (1).

One more factor is needed. Set $G=1/J_0$ where
$y\in U$ and $J_0>0$, and zero elsewhere. It is
semialgebraic and finite at every point. On the
entire box $M(\{G\ge t\})$ tends to zero by (2)
and continuity of finite volume on decreasing sets.
Apply the small-root proof of (4) directly to this
$M$, without the prefactor $t$ or a parameter $r$.
This gives $M\le Ct^{-a'}$ for some $a'>0$.
Equation (2) with $\eta=1/2$ and the layer formula
give $\int G^\lambda dy<\infty$ for
$0<\lambda<a'/2$.

Take $\gamma>0$ small enough that
$(1+\gamma/2)/q+\gamma/(2\lambda)<1$.
On $\{z_0>0\}$ the hard derivative bounds with
$\epsilon=1/(2+2\gamma)$ give

$$
 \frac{z_1^{2+\gamma}}{z_0^{1+\gamma}}
  \le C\rho^{1/2}\frac{J_1^{2+\gamma}}{J_0^{1+\gamma}}
  = C\rho^{1/2} F^{1+\gamma/2} G^{\gamma/2}.
$$

Hölder with measure $\rho^{1/2}dy$ and boundedness
of $\rho$ prove condition 3. Condition 3 implies 1
by Hölder with the finite measure $z_0\,dy$.
This proves the equivalence and the test.

## 5. Control of the fourth derivative on passing integrals

Use $V(m^2;f_m)$, $D_n$, $I$ and the complex square
completion of the fourth response, with the two
mass sectors of [the fractional estimate §§3–4](overlap_fractional_fibers_dec13.md)
**bd683fe679ea957933f596c60816f7427e81fba2**.
Here $V$ with arguments is the unnormalized integrated
conditional variance. There is $0<\alpha<1$ such that
for all fixed derivative orders $l\ge0$ and small
nonzero real $m$,

$$
 \left|\partial_m^l\left(
 V(m^2;f_m)-\sum_{\substack{0\le n\le4\\\mathrm{Taylor\ orders}}}
                   m^n D_n + m^4 I\right)\right|
                      \le C_l |m|^{4+\alpha-l}.                     \tag{5}
$$

In either sector take complex mass $\zeta$ and write
$s=|\zeta|\le1$. Conjugate the reading at $\bar\zeta$
in the conjugate factor. The integrated loss on strata
with first positive label $k\ge1$ is bounded by
$C s^{4+2\delta}$ by that fractional estimate with
exponent $\delta>0$. On $\{z_0>0\}$ use the finite
measure $z_0\,dy$ and ratios $R_j=z_j/z_0$. Condition
3 puts $R_1$ in $L^{2+\gamma}$, and
$R=\sum_{j\ge1\ \mathrm{marks}}R_j$ lies in
$L^{1+\delta}$ by the fractional estimate.
The denominator divided by $z_0$ is
$Z=1+\sum_{j\ge1\ \mathrm{marks}}\zeta^{2j}R_j$,
with modulus at least
$(1+\sum_{j\ge1\ \mathrm{marks}}s^{2j} R_j)/2$.

After dividing each centered numerator by $z_0$,
its first term is
$\zeta^2 R_1[h_1(f_\zeta)-h_0(f_\zeta)]$ with the
corresponding reflected formula in the second factor.
Here $h_j$ is the conditional mean at label $j$.
The rest has modulus bounded by a constant times
$B=\sum_{j\ge2\ \mathrm{marks}}s^{2j}R_j$.
The squared remainder divided by $|Z|$ is bounded by
$C B^{1+\delta}\le C s^{4+4\delta}R^{1+\delta}$.
The squared first term divided by $|Z|$ integrates
to at most $Cs^4$. Cauchy–Schwarz therefore bounds
the integrated cross terms by $C s^{4+2\delta}$.
Replacing the first-term readings by their values at
zero costs at most $C s^5$ after integration.

Finally $|1/Z-1|\le C\min(1,s^2 R)$.
Choose $0<\theta<1$ with
$2/(2+\gamma)+\theta/(1+\delta)<1$.
The replacement of $1/Z$ by one costs at most

$$
      C s^{4+2\theta}\int_{\{z_0>0\}}
                         R_1^2 R^\theta z_0\,dy
           \le C' s^{4+2\theta}
$$

by Hölder. What remains of the loss is $\zeta^4 I$.
The other term of the completion is analytic with
remainder bounded by $Cs^5$. Apply the sector Cauchy
bound from the fractional proof with
$0<\alpha<\min(1,2\theta,2\delta)$ to obtain (5).
Orders through four extend by real difference quotients.
Integration of the order-five remainder gives the
Hölder estimate for order four. If the partition at
zero is positive the same regularity follows for the
normalized variance by analytic division.

[Finite checks](check_overlap_majorant_test_dec13.py)
test polynomial sign counts, volume recursion,
threshold powers and the response estimates.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
