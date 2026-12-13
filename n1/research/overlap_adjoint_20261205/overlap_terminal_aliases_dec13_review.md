# Independent review of overlap terminal aliases

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C18 route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. Review date: 12 December 2026.

## Verdict

I accept the free temporal-alias lower bound and the common terminal-fiber witness construction under the separately pinned suppliers. The temporal sign, finite-(b) bound, alias multiplicities, prescribed-link realization, and coefficient estimates are internally consistent. The result remains conditional and does not provide the gauge-integrated fiber-mass estimate needed for a full C14/C18 conclusion.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | `e787de31989e44e5ccea8551b06e09e6fc748665` |
| Reviewed tree | `d4705c062608080de1af6a3d2ca2cc6e5216ae41` |
| Reviewed parent | `f7a64e5b41cdc07c81ab9781d85227ed1b97d1d8` |
| Input main | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` |
| Input-main tree | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Note | `n1/research/overlap_adjoint_20261205/overlap_terminal_aliases_dec13.md` |
| Note blob | `02b0d415729e337beb8797db8ba1a182a139bbda` |
| Checker blob | `63ff35b897fa934920602c7fa14f64d842e4d3bc` |

The cited supplier blobs are:

```text
free_anchor.md                         a6630ce6ec7a0ac0f3a639699374b2165152c787
uv20_exact_blocking.md                  f1c9be16f985bef85869c7c86f04981537aa3ca4
mesoscopic_gluino_spectrum.md           9ce031a5af9b053d1c4de42bf4c3ec354421f937
terminal_quadratic_response.md         9fc9350c7efc6f221c0be465f6d83882d2768f81
thin_terminal_lines.md                  4d86bcbcf620442b7eed937caa3d8faf03285e17
thermal_mass_response_dec12.md          8ce6b397e8c87036f9fdb1c252c96a0a04980f4c
```

The review treats the thin-line, polynomial, and thermal-grid estimates as pinned suppliers. It does not reprove their analytic operator bounds.

## Replay and independent checks

The immutable checker was replayed:

```text
cd /Users/libotao/.codex/worktrees/susy-both-100/susy
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_terminal_aliases_dec13.py
overlap terminal aliases: 196123 exact assertions passed
```

The input-to-commit whitespace check produced no output:

```text
git diff --check 8df77dd2545b8dd2a37a0cc63685adc439a09f75..e787de31989e44e5ccea8551b06e09e6fc748665
```

Independent finite checks passed:

1. Integer alias enumeration for even n in {2,4,8,32,96} and b in {1,3,9,27,81} verified exactly b aliases, one more positive alias than negative aliases, and strict interlacing of every negative magnitude between consecutive positive angles.

2. Direct double-precision finite sums of the compressed temporal symbol verified the displayed lower bound for all principal-grid samples at (n,b)=(2,1),(2,3),(4,3),(8,9). The tested sample counts were 8, 8, 54, and 500; the observed ratios of the computed value to the stated lower bound were all above 1. The b=27,n=32 random sample check also passed 30 samples.

3. An independent integer path construction checked all endpoints for b=3 and b=9 and 20,000 or more deterministic/random endpoints for each b through 2187. Every hierarchical path ended at its prescribed endpoint, and any changed prescribed link was reached only when the endpoint lay in the final ceil(sqrt(b)) longitudinal layers.

4. The coefficient-product and recurrence arithmetic was independently checked against the fixed terminal rank, with no zero or sign exception.

These tests certify finite alias, path, and scalar algebra only. They do not certify the free-symbol supplier, thin-line perturbation estimate, or gauge-integrated mass.

## Temporal aliases and the sign

The thermal spin period is even because N=32 times a power of three and b=3^h is odd. Thus n=N/b is even, while the terminal temporal momentum is an odd multiple of pi/n. Write its positive representative as P in (0,pi). The b fine aliases are

$$
k_4=\frac{P+2\pi j}{b}
\quad\text{or}\quad
k_4=-\frac{2\pi(j+1)-P}{b},
$$

with j=0,...,(b-1)/2 in the first family and j=0,...,(b-3)/2 in the second. Therefore the number of positive aliases is one larger than the number of negative aliases. With

$$
u_j=\frac{P+2\pi j}{b},
\qquad
v_j=\frac{2\pi(j+1)-P}{b},
$$

one has

$$
u_j<v_j<u_{j+1},
\qquad
u_{(b-1)/2}<\pi.
$$

For fixed spatial alias, put s equal to the spatial Wilson cosine sum and A equal to the spatial sine-square sum. The temporal quantities are

$$
a=s-\cos u,
\qquad
\omega=\sqrt{1+A+s^2-2s\cos u}.
$$

The denominator omega plus a increases on (0,pi), while

$$
\frac{\sin u}{\sin^2(u/2)(\omega+a)}
=\frac{2\cot(u/2)}{\omega+a}
$$

is positive and strictly decreasing. The negative alias contributes with the opposite sine sign, so the pair u_j,-v_j contributes the positive difference of this decreasing function at u_j and v_j. The unpaired u_(b-1)/2 is also positive. This proves the sign for every spatial alias, including seam-free and seam-crossing temporal representatives.

## Finite-b lower bound

For the first pair and the spatial aliases k_mu=p_mu/b, the spatial weight is at least

$$
\prod_{\mu\ \mathrm{spatial}}
\left[\frac{\sin(p_\mu/2)}
 {b\sin(p_\mu/(2b))}\right]^2
\ge\left(\frac2\pi\right)^6.
$$

Here the continuous value is used at a zero numerator and denominator. With u_0=P/b and v_0=(2pi-P)/b,

$$
\cot\frac{u_0}{2}-\cot\frac{v_0}{2}
=\frac{\sin((\pi-P)/b)}
 {\sin(u_0/2)\sin(v_0/2)}
\ge\frac{4b(\pi-P)}{\pi^2P}.
$$

For b>=3, the spatial cosine sum obeys s<=3pi^2/(2b^2), and the first-pair denominator obeys

$$
\omega(u_0)+a(u_0)
\le5s+\frac{u_0^2}{2}
\le\frac{8\pi^2}{b^2}.
$$

Including the temporal weight, the factor b^{-1} in the scaled compression, and the cotangent difference gives

$$
\left(\frac2\pi\right)^6
\frac{2P^2}{\pi^2b^3}
\frac{b^2}{8\pi^2}
\frac{4b(\pi-P)}{\pi^2P}
=\frac{64}{\pi^{12}}P(\pi-P).
$$

All other pairs are positive, so

$$
\sigma(b^{-1}K(p))
\ge\frac{64}{\pi^{12}}|p_4|(\pi-|p_4|).
$$

For b=1, the denominator is bounded by 14 and

$$
\sin P\ge\frac{2P(\pi-P)}{\pi^2},
$$

which gives a stronger constant than 64/pi^{12}. Since the allowed p_4 values are odd multiples of pi/n and exclude both endpoints 0 and pi, the lower bound is at least c/n. The upper bound follows from the fine norm estimate and b|k|>=|p|. The lower estimate is therefore valid on spatial faces and edges as well as in the interior.

## Prescribed links and multiplicities

At terminal spacing N=32b, choose d=ceil(sqrt(b)). For every prescribed straight fundamental product W, select a traceless anti-Hermitian logarithm of norm at most pi for the target relative to the identity product. Conjugating one dth of that logarithm by the original suffix on each of the last d positive fine bonds makes all d exponentials combine to the desired target exactly. Distinct positive terminal links use disjoint fine bonds, and the temporal center sign is retained in the target product.

The changed links have fourth-power displacement O(d^{-3}), affected plaquettes O(d), and action cost O(d^{-1}+N^{-2}). The straight homotopy stays in the positive collar for sufficiently fine N. A hierarchical monotone path can meet a modified bond only after reaching the final d layers in its longitudinal coordinate. Therefore at most C(d+1)/b of the sites in each terminal cell have changed averaging transport, and the disjoint row/Cauchy--Schwarz estimate gives

$$
\|Q_b(U')-Q_b(1)\|
\le C\sqrt{d/b}.
$$

The finite path checks confirm the prescribed-link coverage for every tested hierarchy depth, including all j through the sampled b=2187 case.

## Common terminal-fiber coefficient bounds

At the fixed terminal period n=32, the rank r=12n^4 and l=r/4 are constants. Let x_b=2/(b+1). The free lower and upper singular-value bounds imply that every x_b times singular value of K is between two fixed positive constants. For the positive polynomial, the normalized coefficient is an elementary symmetric sum of the squared singular values. Thus, for 0<=j<=l,

$$
c_r
\le x_b^{2j}\frac{p_{2j}^{Q_b}(1)}{p_0(1)}
\le C_r.
$$

The thin-line perturbation gives

$$
\|(D'-D)D^{-1}\|\le C d^{-3/4},
\qquad
\|Q_b'-Q_b\|\le C\sqrt{d/b},
$$

and hence

$$
b^{-1}\|K'-K\|
\le C_r\left(d^{-3/4}+\sqrt{d/b}\right)
\le C_r b^{-1/4}.
$$

Singular-value perturbation changes each fixed-rank elementary-symmetric coefficient by a multiplicative factor whose logarithm is bounded by C_r b^{-1/4}. The thin-line vacuum estimate controls p_0(U')/p_0(1) with the same scale. Therefore, uniformly over every prescribed terminal W,

$$
\left|\log\frac{p_{2j}^{Q_b}(U')}{p_{2j}^{Q_b}(1)}\right|
\le C_r b^{-1/4},
\qquad 0\le j\le l.
$$

The one field U' is common to all coefficients for the prescribed W. Its construction is pointwise in the terminal fiber; no Haar-volume lower bound is asserted.

## Remaining scope

The result is a free-symbol and pointwise-fiber witness statement. It does not bound the gauge integral of these witnesses, their Haar measure, or the massless vacuum denominator uniformly along the interacting thermal sequence. It does not prove the normalized two-row Ward estimate, a complete source theorem, reflection positivity, continuum reconstruction, or closure of C14/C18.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
