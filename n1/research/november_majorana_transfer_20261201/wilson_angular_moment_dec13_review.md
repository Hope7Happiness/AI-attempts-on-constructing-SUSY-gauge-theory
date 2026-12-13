# Analytic review of the one-link Wilson angular and truncated moment bounds

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4).** The estimates apply to the auxiliary absolute conditional law at positive conditional normalization. The lower moment constant is sharp given the limiting density ceiling alone.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `2d52866867a67410928b43a1cee60bc93e99553d` | `1b77608e8822184e17414121d127527e4dacd99e` |
| [Original pair](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/eff60933194d9f215e877e6e050a39ab2c395ea3) | `eff60933194d9f215e877e6e050a39ab2c395ea3` | `9f4b4d7e21328f8cf05eb50fde5691c3d1be6af4` |
| Parent of correction | `3a968abefd65e6506df0d61e4e39910dbf1708f1` | `7cac89860f4ea2b39a7e682f9a796c04b63a6fea` |
| [Reviewed final pair](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/94ad49639d54d6a2d0deb5a787c7b785a9ac4022) | `94ad49639d54d6a2d0deb5a787c7b785a9ac4022` | `f236d9bc1f72dd3e61e237dd08235652f75f9876` |

The original checker blob was `0c260787ad9770ccc68ef4b3d8a24bf48fe14dfa`. The proof stayed unchanged. The intervening covariant-edge pair is outside this review. All file pins below refer to the corrected revision.

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_angular_moment_dec13.md` | `8c61d191f92e930d7d02bc487107a062a5aeb294` |
| `check_wilson_angular_moment_dec13.py` | `55d37ae032a155ee881165f2b88b2dcca1ab5dd5` |
| `../wilson_compact_ward_root/README.md` | `db24747377d456be179062246e3d747adc75891a` |
| `../wilson_bare_coupling_window/README.md` | `0b2c221f2abd5a6dc5f7b3740922d7f1220f0f41` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../stage30_20261124/wilson/scope_and_packets.md` | `c845963c19bcebc787cc6ddb26e0b7c98f6037ce` |
| `../wilson_compact_ward_root/verify_ward.py` | `6effd630050cf8504db9a401c5c075ea4543adbb` |
| `../wilson_bare_coupling_window/verify_window.py` | `ef6b7d97607388fc3055e6fee111ad40527f26ac` |

## All coordinate insertions

Keep the original compact links, Wilson parameter one, full negative Majorana exponent $-\lambda^T C D_W(m)\lambda/2$, charge form $C$ and thermal spin seam. For a link from $x$ to $x+\hat\mu$ write $R=\operatorname{Ad}U$ and let $\epsilon$ be its spin sign. From $C^T=-C$ and $\gamma_\mu^T C=-C\gamma_\mu$,

$$
 \left(C\frac{1-\gamma_\mu}{2}\right)^T
 =-C\frac{1+\gamma_\mu}{2}.
$$

Transposing the reverse hop exchanges the Grassmann variables and supplies a second minus sign. Thus the two hops in the exponent add to

$$
 \epsilon\lambda_x^T
 \left(C\frac{1-\gamma_\mu}{2}\otimes R\right)\lambda_{x+\hat\mu}.
$$

Each $\gamma_\mu$ squares to one and is conjugate to its negative by a different Clifford generator. Hence the spin rank is two. Factor the spin matrix through two columns to get two even bilinears, which commute. For one bilinear $\xi^T R\psi$ the coefficient of the ordered product with $k$ left variables followed by $k$ right variables in its exponential is the corresponding minor of $R$ times $(-1)^{k(k-1)/2}$, by moving the right variables past the later left variables and antisymmetrizing. The spin sign contributes $\epsilon^k$.

The minors at sizes $0,1,2,3$ reduce respectively to one, entries, signed entries and one, since $\det R=1$ and $\operatorname{cof}R=R$. Each factor is affine in $R$. Their product has degree at most two in $R$ and four in the link quaternion. These are representatives on the unit sphere. All other link factors can be reduced independently before taking any ordered coordinate coefficient. The vacuum, every source degree, and identically vanishing insertions are covered, for all sixteen spin signs. A general link-dependent source multiplier would require its own degree check.

## Gaussian evaluation

For the total-degree-eight space in two real variables there are $9\cdot10/2=45$ basis monomials. As an independent calculation I used the monomial Gram matrix in $v=\sqrt{96}\,z$. After extracting the common factor $\pi/96$, the matrix entries are products of the one-dimensional moments

$$
 \frac1{\sqrt\pi}\int_{\mathbb R} v_1^{2j} e^{-v_1^2}\,dv_1
 =\frac{(2j)!}{4^j j!},\qquad
 \int_{\mathbb R}v_1^{2j+1} e^{-v_1^2}\,dv_1=0 .
$$

Contracting both sides of the inverse with the monomial vector gives the radial polynomial in $t=|v|^2$,

$$
 B(t)=5+20t^2-\frac{80}{3}t^3+20t^4-\frac{112}{15}t^5
       +\frac{68}{45}t^6-\frac{16}{105}t^7+\frac{2}{315}t^8 .
$$

The evaluation kernel diagonal is $(96/\pi)B(t)$. I independently recovered the Bernstein coefficients of the submitted degree-eleven $A$ by interpolating $A(a+2s)$ at the twelve equally spaced points $s=i/11$ for $0\le i\le11$. The minima and their first positions are

| $a$ | Minimum | Position |
|---|---|---|
| 0 | $49/99$ | 3 |
| 2 | $251672/93555$ | 0 |
| 4 | $1671037/93555$ | 0 |
| 6 | $42698/385$ | 0 |

At $a=8$ ordinary power interpolation gives minimum coefficient $1/95800320$. An independent exact real-root count gives zero roots of $A$ on $[0,\infty)$ and $A(0)=5$. Thus $e^{-t}B(t)\le5$. For a complex polynomial $P$ of degree at most eight put $M=\sup_z |P(z)|e^{-48|z|^2}$. Cauchy–Schwarz in the evaluation kernel gives

$$
 M^2\le\frac{96\cdot5}{\pi}\int |P|^2 e^{-96|z|^2}\,d^2z
 \le\frac{480}{\pi} M\int |P|e^{-48|z|^2}\,d^2z .
$$

For the real tilt $d$,

$$
 -48|z|^2+d\cdot z=-48|z-d/96|^2+|d|^2/192 .
$$

Translate the polynomial, apply the weighted supremum bound at $-d/96$, and restore the constant factor. This proves (3), including the zero polynomial.

## Uniformity and disintegration

For $N\ge3$ each link appears exactly once in each of six faces. The variable term in $-S_W$ from one such face is $2\operatorname{tr}_{\mathbf 2}U_p$. It is four times the scalar coordinate of a unit quaternion product. The other factors act orthogonally on the variable quaternion $q(U)$, as does inversion. Thus each linear functional has norm four, giving $|A|\le24$ for the sum, in the notation of (4).

For a complex link polynomial $J$ of degree at most four in each link separately, hold the other links fixed and write $W(U)=|J(U)|\exp(A\cdot q(U)/g^2)$. For a unit input $x$ the fiber at $y_0$ is the left coset $U_0\operatorname{Stab}(x)$ for any representative $U_0$ sending $x$ to $y_0$. The normalized stabilizer Haar probability gives a representative-independent probability on it. Left multiplication by a fixed group element transports this measure to the new fiber. Integrating these probabilities against uniform sphere probability gives a left-invariant probability, hence Haar. Local continuous sections and continuity of $W$ give the continuous version of $p_x$. A zero conditional normalizer has zero exterior marginal mass.

For the submitted chart write $r=|w|$. The angle $4\arctan r$ increases from zero to $\pi$, and the azimuth changes by a fixed quarter turn. The normalized radial density and the corresponding planar density are

$$
 \frac12\sin(4\arctan r)\frac4{1+r^2}
 =\frac{8r(1-r^2)}{(1+r^2)^3},\qquad
 \frac{4(1-r^2)}{\pi(1+r^2)^3}.
$$

The antipode has zero area. In a right-handed Pauli frame direct multiplication gives transverse entries $(-2bw,2aw)$ for $V=w\mathbf1+\mathrm i(a\sigma_1+b\sigma_2)$, using the checker's scalar letters here. The original checker used the opposite transverse signs. Its two axis tests use just the norm and the third coordinate, both unchanged. The correction changes exactly those signs. I checked the full Jacobian and independently compared all four entries of $V\sigma_3 V^\dagger$ with the corrected axis at all 3,150 sampled chart points.

Right multiplication by $U_0$ is linear in the chart quaternion. At $w=gz$, each monomial of quaternion degree $k\le4$ therefore produces a numerator of degree at most $2k$ and an additional factor $(1+g^2|z|^2)^{4-k}$ after clearing denominators. The total degree is at most eight, even for mixed or lower degree terms. On $W(U_0)>0$ the normalized $P_g$ has $P_g(0)=1$. The denominator exponent in (4) is $3+4=7$, and the exact exponent change is

$$
 \frac{A\cdot(q(V(gz)U_0)-q(U_0))}{g^2}
 =\frac{2(A_T/g)\cdot z-2A_0|z|^2}{1+g^2|z|^2}.
$$

Take a sequence realizing a finite lower limit in (4), allowing all data to vary. Rotate the integration variables so $A_T$ is along the first coordinate when nonzero. For $g\le2/5$ on the disk of radius $1/4$ centered at $(1,0)$, $z_1\ge3/4$, $|z|\le5/4$ and $g^2|z|^2\le1/4$. The integrand including $4/\pi$ is bounded below by

$$
 \frac3\pi(4/5)^7
 \exp\!\left(\frac{6|A_T|}{5g}-75\right)|P_g(z)|.
$$

The integral of the modulus on the disk is a norm on the fixed 45-dimensional complex space. Since $P_g(0)=1$, boundedness of (4) bounds both $|A_T|/g$ and all rotated coefficients. Take a subsequence with these coefficients, $A_0$ and $2A_T/g$ convergent. The limiting polynomial still equals one at zero. Fatou after zero extension and $A_0\le24$ give the lower bound $(4/\pi)(\pi/480)=1/120$ by (3). This argument includes arbitrarily small nonzero values of $J(U_0)$.

For any $0<\epsilon<1/120$, the chart integral of $W(V(w)U_0)$ against probability area is therefore at least $g^2(1/120-\epsilon)W(U_0)$ for all sufficiently small $g$, uniformly. At zero weight this holds directly. Return to common axes before integrating over the initial coset. The left side integrates to the conditional normalizer by the fiber transport just proved. Dividing gives $g^2p_x(y_0)\le(1/120-\epsilon)^{-1}$, proving (1). Fixed endpoint rotations only change the input and target.

## Truncation and scope

For $\epsilon>0$ and all small $g$, the density ceiling is $(120+\epsilon)/g^2$. A chord-radius $g\sqrt s$ cap has probability area $g^2s/4$. Consequently $X=|\operatorname{Ad}U\,x-y_0|^2/g^2$ satisfies

$$
 \mathbb E\min(X,1/30)
 \ge\int_0^{4/(120+\epsilon)}
        \left(1-\frac{120+\epsilon}{4}s\right)ds
 =\frac{2}{120+\epsilon}.
$$

Taking the uniform lower limit and then $\epsilon\downarrow0$ gives $1/60$. For the density ceiling alone, constant density $120/g^2$ on a cap of area $g^2/120$ makes $X$ uniform on $[0,1/30]$. Averaging over rotations tending to identity smooths the density while preserving the ceiling and approaching this moment. This explains sharpness at the cap step. For the polynomial class the second inequality for $M^2$ is strict at every nonzero polynomial since the weighted modulus decays to zero. Compactness of the unit sphere for the weighted integral norm even gives a strict improvement of that Gaussian constant in principle. The proof needs no optimality for Wilson laws.

The estimate precedes summing signed histories. It gives no lower bound on a signed partition function or uniform interacting critical-mass gap.

## Executed checks

```sh
base=2d52866867a67410928b43a1cee60bc93e99553d
first=eff60933194d9f215e877e6e050a39ab2c395ea3
rev=94ad49639d54d6a2d0deb5a787c7b785a9ac4022
sub=n1/research/november_majorana_transfer_20261201
git diff --check "$base" "$rev" || exit 1
git show "$first:$sub/check_wilson_angular_moment_dec13.py" | python3 -I -B -
git show "$rev:$sub/check_wilson_angular_moment_dec13.py" | python3 -I -B -
git show "$rev:n1/research/wilson_bare_coupling_window/verify_window.py" | python3 -I -B -
git show "$rev:n1/research/wilson_compact_ward_root/verify_ward.py" | python3 -I -B -c 'import sys; d={"__name__":"review"}; exec(sys.stdin.read(),d); d["signed_window_checks"](); print("signed_window_checks passed")'
```

Whitespace passed. Both checker revisions passed **15,820** exact assertions each, with $66+2+15^2\cdot14\cdot5+2=15820$. The earlier window program and the signed-window function of the Ward program also passed.

Independent arithmetic gave **317,064** checks.

| Calculation | Checks |
|---|---:|
| Monomial Gram inverse, diagonal, Bernstein interpolation, real-root count and tilt | 2,639 |
| Clifford relations, charge form, both hops under all spin signs | 213 |
| Rotation minors and all 4,096 Grassmann coefficient positions for each of two signs and 32 rational quaternions | 262,272 |
| Haar sphere moments against stabilizer and polar integration through total degree 12 | 1,820 |
| Full Pauli chart, area, all 70 quaternion monomials through degree four at four representatives and exponent shifts | 582 |
| Six-staple norm and action changes at every link on periodic sides 3 and 4 | 24,938 |
| Corrected checker axis against direct Pauli matrix multiplication | 12,600 |
| Exact cap thresholds and finite-tolerance integration | 12,000 |

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
