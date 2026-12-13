# A Wilson sign test with a local sum of squared plaquette chords

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. Allowing individual chords above the mass

Use [the site-potential form calculation §2](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**,
[the line inequality §2](wilson_residual_local_rows_dec13.md)
**ed33a822c6568f28a0dab68df37631abf69d9868**
and [the oriented sign calculation §§2–3](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**.
The last sign argument uses the literal adjoint kernel in the
[November gap calculation, lines 21–48 and 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216),
**db71bd3e8cf38dc64154e75552717e434acbc64d**,
and the [zero-background index theorem](../overlap_adjoint_20261205/nonabelian_center_index.md)
**154e3f550b563977d207c7684456a7356dab35a7**.

Consider the full Wilson–Majorana system on an even torus
of side $N$ with periodic $SU(2)$ links, zero center background
and either the physical thermal spin (periodic space and
antiperiodic time) or all four antiperiodic signs.
Write $P_m$ for the vacuum at the given links with negative
quadratic exponent and division by $\operatorname{Pf}(C)$.
Let $0<u\le1/2592$ and partition each axis into intervals
of $L\ge8$ sites with $L^{-2}\le u$. Thus $L$ divides $N$.
Assign every positive plaquette to the box of its base site.
On ordinary plaquettes assume the fundamental quaternion
chord $|1-U_f|$ is at most $\rho_0\le u/4096$. On the
other plaquettes use the actual condition

$$
  \sum_{\substack{f\ {\rm other\ faces}\\
                   {\rm base\ in}\ B}} |1-U_f|^2\le\delta^2
       \quad\text{for each box }B,\qquad\delta=10^{-6}.             \tag{1}
$$

Then simultaneously for $u\le v\le1$,

$$
 \boxed{\displaystyle
       \sigma_{\min}(D_W(-v))\ge v/2,\qquad P_{-v}>0 .}              \tag{2}
$$

Here $\sigma_{\min}$ is the smallest singular value.
At mass $+v$ the gap is at least $v$ and the sign positive
without (1), by the Hermitian real part and continuation
from large positive mass. Condition (1) concerns a field,
without putting any cutoff in the physical integral.

## 2. A covariant estimate on each box

Write $T_\mu$ for the unitary forward shift including the
adjoint transport and seam, $K=\operatorname{Re}D_W(0)$.
Take a unit column $z$ with all spin and color slots,
$h(x)=|z(x)|$. Then

$$
 2\langle z,Kz\rangle=\sum_{\mu\ {\rm axes}}\|(1-T_\mu)z\|^2 .
$$

On each line of a box in direction $\mu$, bound $h(x)^3$
by its average plus the sum of absolute successive differences
along that line. Denote this bound by $F_\mu(x_{\ne\mu})$.
As in the line inequality, apply Hölder with exponent three
to the other three factors when summing in each coordinate,

$$
 \begin{aligned}
 \|h\|_{4,B}^4
 &\le\sum_{x\in B\ {\rm sites}}\prod_{\mu\ {\rm axes}}
                                      F_\mu(x_{\ne\mu})^{1/3}\\
 &\le\prod_{\mu\ {\rm axes}}\left(
        \sum_{x_{\ne\mu}\ {\rm lines\ in}\ B} F_\mu(x_{\ne\mu})
                              \right)^{1/3}.
 \end{aligned}
$$

All norms use counting on their sites or edges. The line sum is
at most $\|h\|_{4,B}^2(L^{-1}\|h\|_{2,B}+3\|\partial_\mu h\|_{2,B})$,
where $\partial_\mu$ takes just the internal forward differences.
Indeed $|p^3-q^3|\le(3/2)(p^2+q^2)|p-q|$ for $p,q\ge0$,
and each site occurs at most twice as an endpoint.
Bound each difference norm by the square root of the sum of
their squares, divide by $\|h\|_{4,B}^{8/3}$ if positive
and take the power $3/4$. Squaring and using the reverse
triangle inequality on each edge gives

$$
 \sum_{B\ {\rm boxes}}\|h\|_{4,B}^2
              \le 2L^{-2}+36\langle z,Kz\rangle .                  \tag{3}
$$

There is no boundary-gradient term. Edges outside the internal
lists enter only the nonnegative upper bound on the right.

## 3. Cost of the mixed terms

Let $S_i,S_j$ be shifts on distinct axes or their adjoints,
$U$ the identity or one shift or its adjoint, and $G$ a
spin unitary. The summand of
$\langle Uz,G[S_i,S_j]z\rangle$ at output site $x$ is bounded by

$$
       2|1-U_{f(x)}|\, h(x') h(y)
            \le |1-U_{f(x)}|\,[h(x')^2+h(y)^2].
$$

Here $x'$ is the input of $U$ and $y$ the common input of
the two paths. The factor two is the adjoint chord bound
and the seam signs cancel. For each fixed choice of shifts,
$x',y$ and the positive base of $f(x)$ are translates of
$x$ by at most two sites in maximum distance. Thus for
either choice of endpoint, as it traverses a box, the
bases are distinct within one orientation and occupy
at most $3^4$ boxes, including across the periodic boundary.
By (1), Cauchy–Schwarz on that box costs at most
$9\delta\|h\|_{4,B}^2$ for the other faces and one endpoint.
Consequently each such commutator form costs at most

$$
           2\rho_0+18\delta(2L^{-2}+36\langle z,Kz\rangle).
$$

For $H_m=\mathrm{chir}\,D_W(m)$ the expansion of $H_{-1}^2$
in the site-potential calculation has six mixed axis pairs.
After its positive square is omitted, each pair costs at most
five of these bounds. Explicitly $A=1-T_i$ in the symmetrized
term $A^\dagger[A,L_j]$ gives two, with
$L_j=1-(T_j+T_j^\dagger)/2$. The two mixed commutators with
$(T_j-T_j^\dagger)/2$ or its $i$ counterpart and the commutator
of those skew differences cost one each. Hence

$$
 \begin{aligned}
 \|H_{-1}z\|^2
 &\ge1-60\rho_0-1080\delta L^{-2}-19440\delta\langle z,Kz\rangle\\
 &\ge1-(u+\langle z,Kz\rangle)/32 .                                \tag{4}
 \end{aligned}
$$

If $\|D_W(-v)z\|<v/2$, the real part against $z$ gives
$\langle z,Kz\rangle<3v/2$, while
$\|H_{-1}z\|<1-v/2$. This contradicts (4) since
$(1-v/2)^2\le1-3v/4$ and $u\le v$.

Every face chord is at most $\max(\rho_0,\delta)<1/960$.
The thermal mass-one kernel therefore has index divisible
by four, by the cited theorem with zero background.
The gap argument remains valid along all scalar spin phases,
since it uses unitary shifts and their commutators only.
Thus the negative complex rank of $H_{-v}$ stays equal to
$6N^4$ modulo four under the mass and seam interpolations.
At either real seam the charge congruence gives
$\operatorname{sign}P_{-v}=(-1)^{(n_-(H_{-v})-6N^4)/2}=1$,
where $n_-$ counts the negative complex eigenvalues with
multiplicity. This proves (2).

## 4. Reflected boxes

Take a cell of $L$ steps on each axis with its boundary sites
included. Assign each of its faces a nonnegative radius bounding
its chord and a label ordinary or other. Reflect the cell in
its bounding slices to a periodic grid of an even number of
cells per axis. A face lying on a reflecting slice is shared.
If the sum of squared other radii in the closed cell is at most
$\delta^2$, (1) holds on the resulting periodic array **for
every independent choice of the links satisfying those bounds**.
Indeed all positive faces based in a half-open box belong to its
closed cell. Within that closed cell reflection acts bijectively
on faces, including reversal of orientation. Only the labels
are copied. No reflection constraint on the integration variables
is used. The next estimate will apply this observation inside a
bound on the signed integral.

[Exact checks](check_wilson_box_sign_dec13.py) test the line and
form constants, the two competing inequalities, the base-site
permutations and reflected face incidence.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
