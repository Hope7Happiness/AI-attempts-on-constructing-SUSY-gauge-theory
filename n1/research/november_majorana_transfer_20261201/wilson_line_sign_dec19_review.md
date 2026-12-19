# Codex-only review

Scope: the revised two-manuscript supplier chain at pin d84b015d0a05188660bfd5f53662803044d8d9d2, including wilson_line_sign_dec19.md, wilson_line_penalty_dec19.md, wilson_line_cuts_dec19.md, and the tracked imported inputs. No network or external review was used. The checkout itself was not edited.

Disposition: conditional acceptance at this supplier scope. The four earlier technical qualifications are resolved by the revised slab proof, orientation table, arbitrary-period cut construction, and revised period statement. The claims remain conditional on the cited signed-transfer, coherent-gluing, full-cells, endpoint-restoration, and inverse suppliers. They do not establish the broader physical conclusions listed below.

## Corrected sign-test algebra

For a unit column \(z\) satisfying \(\|H_{-b}z\|\le b/2\), the real part gives

$$
\langle z,Kz\rangle\le\frac{3b}{2}.
$$

The passing-cell estimate is only the quadratic-form statement

$$
\langle z,\mathcal K z\rangle
\ge-\frac1{10}\langle z,(K+u1)z\rangle
\ge-\frac b4,
$$

where \(u\le b\), \(K=\operatorname{Re}D_W^\eta(0)\ge0\), and \(\langle z,Kz\rangle\le3b/2\). It is not the operator inequality \(H_{-1}^2\ge1+K-\frac1{10}(K+u1)\). The cited WilsonFrame expansion is \(H_{-1}^2=1+\sum_{i<j}S_i^*\operatorname{lap}_jS_i+\mathcal K\); the displayed sum is nonnegative, so \(H_{-1}^2\ge1+\mathcal K\). Therefore

$$
\|H_{-1}z\|^2
\ge1+\langle z,\mathcal K z\rangle
\ge1-\frac b4.
$$

On the other hand,

$$
\|H_{-1}z\|
\le\|H_{-b}z\|+1-b
\le1-\frac b2,
\qquad
\|H_{-1}z\|^2\le1-\frac{3b}{4},
$$

which is the required contradiction. This lower bound is only for the column satisfying the assumed small \(H_{-b}\) norm.

## Rechecked calculations

For the quaternion inner product and conjugation already used in the source,

$$
X\mathbin{\cdot}(tY)=-t\mathbin{\cdot}\operatorname{Im}(YX^*).
$$

Thus the sign of the left multiplication in (3) is correct, and

$$
\beta\left(\sqrt{1-|t|^2/\beta^2}-1\right)X\mathbin{\cdot}Y
+\frac{|t|^2}{\beta}\ge0
$$

for \(|t|\le\beta/2\).

From (8),

$$
s\le\frac{2K_1\ell^2}{\beta u^2},\qquad
r\le2u^{-1/2},\qquad
L_a\ge\beta^{1/3},
$$

and

$$
s\ge\frac{K_1\ell^2}{C_*}\longrightarrow\infty,\qquad
\frac{L_a}{32s}\ge\frac{c_0^2\ell^{14}}{64K_1},\qquad
\frac{L_a}{8r}\ge\frac{\sqrt{c_0}\ell^4}{16}.
$$

Hence the divisibility and \(8r\le L_a\) claims hold eventually. With \(q=\beta^{-4/9}\) and \(\rho=u/\beta\),

$$
\frac{q^4\ell}{\rho}
\le\frac{\beta^{-1/9}}{c_0\ell^7}\longrightarrow0,\qquad
\frac{\beta^{-2}}{\rho}
\le\frac{\beta^{-1/3}}{c_0\ell^8}\longrightarrow0.
$$

The pressure error in (14) is therefore bounded by \(C\rho\).

## Status of the earlier qualifications

1. The new four-slab section gives the missing Hilbert--Schmidt kernels, trace-Hölder inequality, \(D^4/V\) root, reflected orientation table, omitted-gap placement, and multiplicity preservation. The previous reflection/gluing objection is resolved conditionally on the cited transfer framework.

2. The new four-start orientation table and zero-displacement seam count cover the signed path terms, reversed terms, all sixteen real seams, and flat unitary phases. The previous seam/path objection is resolved at the stated supplier scope.

3. The penalty now explicitly uses only deterministic line identities on arbitrary periods. The probability and passage estimates are restricted to regular auxiliary tori. wilson_line_cuts_dec19.md supplies the rounded-slab and preliminary-fold construction for arbitrary periods. The previous period-divisibility objection is resolved.

4. The cut manuscript is now present. Its one-cut statistic bound, growing-count interpolation, label multiplicity bookkeeping, signed small-cell estimate, arbitrary-period folds, and price restoration address the previous absent-cut objection.

## Scientific limitations

These manuscripts do not, by themselves, prove a negative-mass common interval with an admissible zero, critical locality, a tuned physical family, or a renormalized soft coefficient. They also do not complete C14 source integrability and composite bounds, the full C18 induction, D01 two-point convergence with contacts, or E07 force, differentiated-minor, backreaction, and operator-mixing estimates. The finite-cutoff signed products remain within the stated supplier scope.

## Tested commands

The revised checker was run by

    git show d84b015d0a05188660bfd5f53662803044d8d9d2:n1/research/november_majorana_transfer_20261201/check_wilson_covariant_strips_dec19.py | python3 -I -B -

It reported 150027 checks passed. The inherited tracked diagnostics were also run with python3 -I -B:

    check_wilson_curvature_moments_dec16.py
    check_wilson_curvature_penalty_dec16.py
    check_wilson_curvature_pressure_dec16.py
    check_wilson_iterated_transport_dec13.py
    check_wilson_energy_boxes_dec15.py

They reported, respectively, 15418, 60362, 19739, 19146, and 34277 successful checks. These are finite diagnostics and do not replace the cited analytic suppliers.

Signed by OpenAI Codex, GPT-5, /root/luna_scope.
