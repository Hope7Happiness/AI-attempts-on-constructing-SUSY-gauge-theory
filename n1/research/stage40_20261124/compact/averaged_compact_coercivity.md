# Whole compact coercivity for the actual normalized averaged block

**24 November 2026. Wilson–Majorana route. New deterministic estimate;
no connected-complement or continuum claim.**

Author: GPT-6 Astra Pro, compact-complement agent. Human operator: Li Botao.
Task: [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).

The earlier compact estimates integrate the 240-link fiber of a fixed thin
coarse edge. The actual averaged kernel in the curved C11 theorem integrates
244 nonforest links. This note proves a new estimate on that actual domain.
All fundamental SU(2) variables and all 81 averaging paths are retained.
The scalar kernel normalization is included exactly.

Input conventions are [averaged_compact_block.md](../../stage35_followup_20261124/gauge/averaged_compact_block.md),
[staircase_reconstruction.md](../../stage35_followup_20261124/compact/staircase_reconstruction.md),
and [local_positive_energy.md](../../stage35_20261124/quartic/local_positive_energy.md),
at proof commit `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
The forest is the increasing-coordinate tree with 80 edges per 81-site cell.
All other 244 links are integrated. The four last links are **not** fixed.

## 1. Exact normalized kernel on its entire compact domain

For one coarse edge, let \(P_r\), \(r\in\{0,1,2\}^4\), be its 81 complete
root–line–root transports and let \(\bar U\) be its actual retained link.
Use the complete arithmetic matrix average and its two real scalar invariants

\[
 M=\frac1{81}\sum_r P_r,\qquad
 t=\sqrt{\det M},\qquad
 q=\frac12\operatorname{Tr}(\bar U^{-1}M).
 \tag{1}
\]

A real average of SU(2) matrices is a quaternion matrix. Thus \(0\le t\le1\)
and \(-t\le q\le t\). Nothing is replaced by a chosen group-valued mean.
In particular \(M=0\) is an allowed configuration.

For \(h\ge0\), write the exact scalar Haar integral as

\[
 Z(h)=\int_{SU(2)}dV\,
                 \exp\!\left[h\,\frac12\operatorname{Tr}V\right].
 \tag{2}
\]

The normalizer of the full matrix average is \(Z(4t/g^2)\). This follows
directly from the rotationally invariant Haar measure on the unit
quaternions; at \(t=0\) both expressions equal one. The exact kernel at
\(\kappa=1\), and its common-path value, are therefore

\[
 K(\bar U\mid U)=\frac{e^{4q/g^2}}{Z(4t/g^2)},\qquad
 K_0=\frac{e^{4/g^2}}{Z(4/g^2)}.
 \tag{3}
\]

The full staircase reference has every \(P_r=\bar U\), so its kernel
value is exactly \(K_0\) for every curved or flat coarse field.
Introduce the actual relative kernel energy

\[
 V_g(\bar U,U)
 =-g^2\log\frac{K(\bar U\mid U)}{K_0}
 =4(1-q)+g^2\bigl[\log Z(4t/g^2)-\log Z(4/g^2)\bigr].
 \tag{4}
\]

Its global estimate does not use a large-argument expansion of \(Z\).
Differentiation of (2) shows \(0\le(\log Z)'(h)\le1\): the upper bound
uses \(\operatorname{Tr}V/2\le1\), and the lower bound follows by pairing
the terms with opposite scalar quaternion coordinates in the numerator.
Integrating this derivative between \(4t/g^2\) and \(4/g^2\) gives

\[
 \boxed{\quad 4(t-q)\le V_g(\bar U,U)\le4(1-q),\qquad V_g\ge0.\quad}
 \tag{5}
\]

This holds for every \(g>0\), every compact configuration and \(M=0\).
At a canceled path average the lower bound can be zero; the Wilson
plaquettes, rather than a false kernel-only penalty, will pay for that
path cancellation below.

## 2. The complete path difference controls the thin link

Let \(T=P_0\) be the straight root-to-root transport. It is one of the
four integrated last links in forest coordinates. The matrix norm below
is the fundamental operator norm, invariant under unitary multiplication.
The exact SU(2) identity gives

\[
 \frac1{81}\sum_r\|\bar U-P_r\|^2=2(1-q),\qquad
 1-t\le\frac1{162}\sum_r\|T-P_r\|^2.
 \tag{6}
\]

For the second inequality, the scalar quaternion pairing with the unit
matrix \(T\) is at most \(t\); subtract that pairing from one. Equations
(5)–(6) give

\[
 \frac1{81}\sum_r\|\bar U-P_r\|^2
 \le\frac1{81}\sum_r\|T-P_r\|^2+\frac12V_g(\bar U,U).
 \tag{7}
\]

For each \(r\), the squared triangle inequality gives
\(\|T-\bar U\|^2\le2\|T-P_r\|^2+2\|P_r-\bar U\|^2\).
Averaging and applying (7) yields the useful complete inequality

\[
 \boxed{\|T-\bar U\|^2
       \le\frac4{81}\sum_r\|T-P_r\|^2+V_g(\bar U,U).}
 \tag{8}
\]

The elementary path \(P_rT^{-1}\) has an exact noncommuting filling by
plaquettes. Interchange adjacent steps in descending coordinate order,
cancel adjacent inverse steps, and retain every conjugated plaquette
introduced by each interchange. The program
[verify_averaged_compact_fillings.py](verify_averaged_compact_fillings.py)
checks the complete word identity for all \(81\cdot4=324\) path types.
It records every occurrence before any coefficient cancellation. Its
[certificate](averaged_compact_fillings_certificate.json) gives

\[
 \max_r\{\text{number of factors}\}=18,\qquad
 \max_p\sum_{(X,\mu,r)}
       \{\text{row length}\}\{\text{multiplicity of }p\}=1134.
 \tag{9}
\]

Telescoping the noncommuting products and applying Cauchy–Schwarz in
each row therefore prove

\[
 \boxed{\sum_{X,\mu}\frac1{81}\sum_r\|P_r-T\|^2
                      \le14\sum_p\|1-U_p\|^2.}
 \tag{10}
\]

Here \(1134/81=14\) exactly. Translation and periodic identification
retain the factor multiplicities, so the bound holds in every compatible
finite volume. The full paths retain their windings. No Abelianized
surface identity has replaced a noncommuting path identity.

Every plaquette used in these fillings has at most one coordinate on
its coarse-cell boundary. Its staircase-reference plaquette is therefore
identity, even when the actual coarse field is curved. The certificate
checks this property for each factor.

## 3. All 244 fine links, including the four integrated last links

Let \(E(\bar U)\) be the exact staircase reference: an internal link is
identity and a boundary link in direction \(\mu\) is the retained coarse
link \(\bar U(X,\mu)\). The relative field is the full matrix
\(E(\bar U)_e^{-1}U_e\); its fundamental distance equals
\(\|U_e-E(\bar U)_e\|\).

The old 240 exact residual fillings still apply before fixing \(T\).
On an internal link their filled word is \(U_e\). On a boundary link
it is \(U_eT^{-1}\). The four last links have residual word identity.
The same exact weighted column count 192 consequently bounds the sum
of the squared residual distances by \(192\sum_p\|1-U_p\|^2\).
This is a word identity on the new unconstrained variables, not a
transfer of the old normalized measure.

For a boundary link,
\(\|U_e-\bar U\|^2\le2\|U_e-T\|^2+2\|T-\bar U\|^2\).
There are exactly 27 such links per coarse edge, including its last
link. Using the harmless factor two on internal residuals as well gives

\[
 \sum_{e\ {\rm nonforest}}\|U_e-E(\bar U)_e\|^2
 \le384\sum_p\|1-U_p\|^2
                         +54\sum_{X,\mu}\|T-\bar U\|^2.
 \tag{11}
\]

Equations (8) and (10) now give the exact global bound

\[
 \boxed{\sum_{e\ {\rm nonforest}}\|U_e-E(\bar U)_e\|^2
 \le3408\sum_p\|1-U_p\|^2+54\sum_{X,\mu}V_g(\bar U,U).}
 \tag{12}
\]

The Wilson normalization is \(S_W(U)=2\sum_p\|1-U_p\|^2\).
Since \(V_g\ge0\), (12) proves, on every actual coarse background,

\[
 \boxed{S_W(U)+\sum_{X,\mu}V_g(\bar U,U)
       \ge\frac1{1704}
                \sum_{e\ {\rm nonforest}}\|U_e-E(\bar U)_e\|^2.}
 \tag{13}
\]

Write the complete relative SU(2) matrix as
\(E(\bar U)_e^{-1}U_e=\exp(iu_e\cdot\sigma/2)\), with principal
\(0\le|u_e|\le2\pi\), retaining all three Lie-algebra coordinates.
The exact chord estimate \(\|1-e^{iu\cdot\sigma/2}\|\ge|u|/\pi\)
turns (13) into

\[
 \boxed{S_W(U)+\sum_{X,\mu}V_g(\bar U,U)
       \ge\frac1{1704\pi^2}\sum_{e\ {\rm nonforest}}|u_e|^2.}
 \tag{14}
\]

There is no small-field or clean-collar hypothesis. The principal
boundary has zero Haar measure; no compact configuration is deleted
from the integral. The fine gauge orbit variables still have their
original unit Haar normalization.

## 4. A global upper bound on the actual vacuum fiber

Set the retained coarse links to identity, so \(E(\bar U)=1\).
The Wilson upper bound is \(S_W(U)\le12\sum_e|u_e|^2\).
In forest gauge the root paths of every \(P_r\) are identity and its
middle segment has exactly three straight fine links. Equations (5)
and (6), followed by the three-factor triangle inequality, give

\[
 V_g(1,U)\le\frac2{81}\sum_r\|1-P_r\|^2
              \le\frac6{81}\sum_r
                    \sum_{e\ {\rm on\ its\ straight\ segment}}
                                           \|1-U_e\|^2.
 \tag{15}
\]

Across all translated coarse edges and all 81 offsets, every fine
link occurs exactly three times. Thus

\[
 \boxed{\sum_{X,\mu}V_g(1,U)
       \le\frac29\sum_{e\ {\rm nonforest}}\|1-U_e\|^2
       \le\frac1{18}\sum_e|u_e|^2.}
 \tag{16}
\]

Combining (14) and (16) proves the complete two-sided vacuum estimate

\[
 \boxed{\frac1{1704\pi^2}\sum_e|u_e|^2
       \le S_W(U)+\sum_{X,\mu}V_g(1,U)
       \le\left(12+\frac1{18}\right)\sum_e|u_e|^2.}
 \tag{17}
\]

It holds on the full 244-link-per-cell domain at every coupling \(g>0\).
Multiplication by the canceled scalar \(K_0^{4V_c}\) recovers the exact
original kernel weight, so its normalized conditional law is unchanged.

## 5. Scope and transfer boundary

Equation (14) is an **unshifted** energy bound on an arbitrary coarse
field. It does not by itself bound its normalized relative probability.
At a curved reference the scalar \(S_W(E(\bar U))=9S_W(\bar U)\)
must be treated in the same numerator and denominator, and the stationary
mean must be kept. Subtracting that scalar from (14) without a local
relative argument would reintroduce an uncontrolled volume term.

The next note applies (17) with the complete fine Pfaffian and proves an
actual averaged-fiber marginal bound. Neither (17) nor that marginal
bound implies connected pair separation, locality of the complete
integrated logarithm, or stability of interacting outputs at later steps.
Those are the remaining C07/C12/C15 obligations.

The determinant-free inequality also transfers to any specified compact
reference action satisfying \(S_j^{\rm ref}(U)\ge cS_W(U)\),
\(0<c\le1\): multiplying (12) by \(c\) gives
\(S_j^{\rm ref}+\sum V_g\ge c\sum|u_e|^2/(1704\pi^2)\).
This corollary does not supply the full fine-Pfaffian or residual-interaction
hypotheses on such a family; those must be proved separately.
