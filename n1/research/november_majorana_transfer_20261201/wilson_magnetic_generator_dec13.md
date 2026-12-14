# The Wilson kinetic generator on the complete magnetic row

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. Time derivatives on the measured columns

Use [charged tails §1](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300** and
[charged slice §§1–2](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**.
Keep $V_s=N^3$, $\beta=4/g^2$ with $\beta/\log N$ in a
fixed positive compact interval, $|m|\le1/2592$, periodic
gauge links and spatial spin, antiperiodic spin time,
negative Majorana exponent and original signed partition.
Take the potential columns $\Psi$ there, including the
separated current at the physical clock $N/3$ when $3\mid N$,
the indicated signed-energy intervals, the parity columns
and the permitted bounded shifts and adjoints.

Let $B=vLL^\dagger$ be the full spatial multiplication
of [signed pressure (2)](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**,
with $v$ the spatial weight. In this note use the balanced
column $X=L^\dagger\sqrt v B^{-1/2}\Psi$. This pointwise
unitary change preserves the Hilbert–Schmidt norm
$\|\cdot\|_2$ and the entire gauge marginal. Keep the
[magnetic row of the increment estimate §1](wilson_magnetic_increments_dec13.md)
**14c7ed6b8ddf66afadb2d476a6e7b4217265e180**.
Following [Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7687341324),
multiply each real clover coefficient $F_{ij}(x)$ by its
own deterministic real $f_{ij}(x)$ **before** the full
mass frame. Write $\|f\|_2^2=\sum_{i<j\ {\rm spatial\ planes}}
\sum_{x\ {\rm sites}} f_{ij}(x)^2$. Set

$$
 A=g^{-1}\partial_m^k\widehat\chi_f,\qquad
 Q=K/\lambda_0^{3V_s},\qquad H_K=-\log Q ,
$$

using the four outputs together, the complete temporal
gauge convolution $K$ and its one-link constant eigenvalue
$\lambda_0$. Only the magnetic row is differentiated at
fixed canonical variables. The integer $k\ge0$ is fixed.
The physical profile uses $f_{ij}=V_s^{-1/2}$ on each plane.
One may also take the measured kinetic column
$X=\Xi$ of charged tails in the estimates below. In that case
$A$ is the specified multiplier on this column, with no
identification of the two centerings.

Write $[H_K,A]=H_K A-A H_K$, with $H_K$ acting trivially
on spectator and spinor labels, and iterate this operation
$p$ times to obtain $\operatorname{ad}_{H_K}^{p} A$.
For every fixed integer $p\ge1$, all sufficiently large
$N$ and all $t\ge0$,

$$
 \boxed{\displaystyle
 \|(\operatorname{ad}_{H_K}^{p} A) Q^t X\|_2
   \le C_{p,k}\beta^{(1-p)/2}
        e^{-c V_s\min(t,1)}\|f\|_2\|X\|_2 .}                         \tag{1}
$$

In particular there is a first derivative at zero in the
actual measured norm. For every $s\ge0$,

$$
 \boxed{\displaystyle
 \|[Q^s,A]X\|_2\le C_k\min(s,1)e^{-c V_s\min(s,1)}
                                 \|f\|_2\|X\|_2 .}                   \tag{2}
$$

Its supremum costs $C_k/V_s$ times the two norms, improving
the $V_s^{-1/2}$ in [fractional decay (1)](wilson_fractional_decay_dec13.md)
**b12525e151e760ae543009a5db7e5d9aacee4606**.
No inverse fractional power acts on a physical column.

## 2. Local angular moments in the balanced frame

For each spatial link $e$ use the doubled spin $l_e$ of
[kinetic cut §§1–3](wilson_kinetic_cut_dec13.md)
**6f98eefc66519ada12048b3d934343d7c0b5b9ad**.
On either column, for any fixed integer $r\ge1$,

$$
 \|(1+l_e/\sqrt\beta)^r X\|_2\le C_r\|X\|_2,\qquad
 \|Q^t X\|_2\le C e^{-c V_s\min(t,1)}\|X\|_2 .                       \tag{3}
$$

On $\Xi$ these follow from charged tails (1) and kinetic
cut (1). On the balanced potential column the second follows
by the input cut (2) and the damping (3) of fractional decay.
The cut cost there applies also to the bounded shifts by the
same charged factorization, or by charged tails (3) and
[charged curvature §§2–3](wilson_charged_curvature_dec13.md)
**d5e40b9498fc15633fd38715fa6cfcecc1bba5a8**. Specifically that factorization
bounds the logarithmic moment of the single-orientation
action by $CN+V_s[h\,3(N^4-1)/(4N^4)+C(h^2+o(1))]$ at
each fixed small positive $h$. Choose $h$ small enough
to use the threshold $4V_s/5$.

For the first bound put $Y=B^{-1/2}\Psi$ and let
$d=D/\sqrt\beta$ with $D$ a left derivative on $e$ in
one of the three generators $-i\sigma_j/2$. Use the
incident-face weight $M$ of charged slice §2.
Equations (3)–(4) and the interpolation there give

$$
 \|M^a B^{1/2} d_1\cdots d_bY\|_2\le C_{a,b}\|\Psi\|_2
$$

for all fixed nonnegative integers $a,b$ and any ordered
list on this link. Passing to $L^\dagger\sqrt v$ in place
of $B^{1/2}$ on the left preserves the norm.

Here are the bounds needed when the derivatives hit that
left factor. In the open [#292 connection (3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/analytic_continuation_20261205/complete_car_density_connection.md)
**9e5cc1d84873bb039fba306cca41d0905d825ce9**
the logarithmic derivative $L^{-1}DL$ contains a trace,
a number term and a pairing term. To see uniformity on
our mass cap, write $L=e^{-c^TA_{\rm can}c/2}
(\det B_m)^{1/2}\Gamma(B_m^{-1/2})$ as there. Here $c$
is the entire annihilation column, $\Gamma$ acts on every
exterior degree and $B_m=(4+m)1-\sum_{i\ {\rm spatial\ axes}}
(T_i+T_i^\dagger)/2$ on the original adjoint shifts.
Differentiating the annihilation exponential commutes
with its exponent. Conjugation by the exterior power
then gives the pairing coefficient
$-B_m^{-T/2}(D A_{\rm can})B_m^{-1/2}/2$.
The number coefficient is $B_m^{1/2}D(B_m^{-1/2})$
and the scalar is $\operatorname{Tr}(B_m^{-1}D B_m)/2$.

Every nonempty derivative of $B_m,A_{\rm can}$ on the link
has bounded trace norm since it is supported on two sites.
For a derivative of $B_m^{-1/2}$ use the resolvent formula
of magnetic increments §3. In a term with $j\ge1$ hits
on the matrix, take one in trace norm and the rest in
operator norm. The integral costs at most
$C_j\int_0^\infty y^{-1/2}(1+m+y)^{-j-1}dy\le C'_j$.
Use $B_m^{1/2}=B_m B_m^{-1/2}$ for positive powers.
Thus all fixed derivatives of the three coefficients
are bounded in absolute value or trace norm.
The canonical anticommutation relations bound each
quadratic operator by its coefficient trace norm by
singular value decomposition. Taking adjoints proves
the required bounds for $(D L^\dagger)L^{-\dagger}$,
and iterating Leibniz gives the higher ones.

The derivatives of $\sqrt v$ divided by $\sqrt v$
at scaled order $a$ cost $C_a M^a$ by
[mixed moments §2](../joint65_20261211/wilson_mixed_moments_dec12.md)
**aba50ca419663d79fbac18cbc42ea8bcfc620948**.
Leibniz on $X=L^\dagger\sqrt v\,Y$ now bounds every
ordered word of scaled derivatives. Taking powers of
$-4\sum_{j\ {\rm generators}}d_j^2=l_e(l_e+2)/\beta$
gives (3). Since the spin labels commute with $Q$,
Cauchy applied to the squared norm with moment $2r$
also gives the first bound of (3) on $Q^tX$, with
the damping in its second bound and a smaller $c$.

## 3. Spin changes without an exponential cost in walk length

On a spatial walk of length $n$ the coefficient in the
mass frame is obtained from the norm-convergent series

$$
 B_m^{-1/2}=\frac1{\sqrt{4+m}}
 \sum_{\substack{n\ge0\\{\rm binomial\ series}}}
   \frac{\binom{2n}n}{4^n}
   \left(\frac{\sum_{i\ {\rm spatial\ axes}}(T_i+T_i^\dagger)}
                    {2(4+m)}\right)^n .
$$

After $k$ mass derivatives the sum of absolute scalar
coefficients at length $n$, over walks from one site,
is at most $C_k(1+n)^k[3/(4+m)]^n$. Each remaining
operator for a fixed site and plane is a bounded odd
canonical row at the walk endpoint with a transported
four-leaf coefficient. Its norm is bounded independently
of the walk, also for the adjoint. Denote one such term
before its scalar coefficient, profile and $g^{-1}$ by $W$.

With $u_l=\log(I_1(\beta)/I_{l+1}(\beta))$ from kinetic cut,
$H_K=\sum_{e\ {\rm spatial\ links}}u_{l_e}$. The adjacent
ratio proof in its §3 gives
$0\le u_{l+1}-u_l\le(l+2)/\beta$.
A spin change on $e$ has size at most $2n+4$ by
[kinetic transport (3)–(4)](../joint65_20261211/wilson_kinetic_transport_dec12.md)
**638320f46db1e1318213e67d8cd290322bcb3a58**.
This support statement is just tensor multiplication,
valid for any length including repeats and windings.

In a $p$-fold commutator expand the sum in $H_K$
only on the at most $n+16$ touched links. Fix the
resulting ordered $p$ links. On their distinct members
fix the individual label differences $\delta_e$,
output minus input. With $P_l$ projecting onto the tuple
of input labels on just these members, the piece

$$
                  \sum_{l\ {\rm tuples}} P_{l+\delta} W P_l
$$

has norm at most $\|W\|$, since both the inputs and
outputs are orthogonal. Impossible labels give zero.
Each hit on $e$ contributes the scalar difference
$u_{l_e+\delta_e}-u_{l_e}$, bounded in modulus by

$$
       C(1+n)^2\beta^{-1/2}(1+l_e/\sqrt\beta).
$$

The product of $p$ final factors $1+l_e/\sqrt\beta$
is bounded by the sum of their $p$th powers. Thus (3)
bounds the norm on $Q^t X$ of this term with differences
by $C_p(1+n)^{2p}\beta^{-p/2} e^{-c V_s\min(t,1)}\|X\|_2$.
There are only $(n+16)^p(4n+9)^p$ choices to sum.
No other link label has to be fixed. The same proof
applies to the adjoint, and subtracting the one-link
multipliers preserves support.

At fixed $n$, fix the walk directions, plane and one
output and sum the translates with the given profile.
For the resulting odd operator $J$ and $Z=Q^tX$ use

$$
 \|JZ\|_2^2\le
 \langle Z,(J^\dagger J+JJ^\dagger)Z\rangle_2 .
$$

Two translated terms at periodic distance greater than
$2n+8$ anticommute, including with one adjointed.
For all the other terms use the two single-walk bounds
and Cauchy. At each displacement the absolute profile
products sum to at most the squared profile norm by
translation, and there are at most $(4n+17)^3$
displacements. Thus taking square roots costs at most
a further polynomial in $1+n$. This is the support
argument of [charged contacts §2](wilson_charged_contacts_dec13.md)
**bee2ba1c24735add79de90f99d7d72edadd5c864**,
with the specified link multipliers in place of
differential operators. Summing lengths and using
$g^{-1}=\sqrt\beta/2$ proves (1). All estimates
precede any intermediate projection to gauge singlets.
The proof on finite harmonic sums extends by (3) and
the absolutely summable bounds. At a fixed cutoff
all fixed powers of $H_K$ act on the columns by the
same local moments and the polynomial bound on $u_l$.

## 4. The short interval and the full positive axis

Write $\mathcal C_j=\operatorname{ad}_{H_K}^j A$,
$\mathcal C_0=A$. Taylor expansion at $r=0$ of
$Q^r A Q^{s-r}X$ gives, at every integer $p\ge1$,

$$
 \left\| Q^s A X-
   \sum_{\substack{0\le j<p\\{\rm Taylor\ orders}}}
     \frac{(-s)^j}{j!}\mathcal C_j Q^s X\right\|_2
 \le \frac{C_{p,k}s^p}{p!}\beta^{(1-p)/2}\|f\|_2\|X\|_2 .           \tag{4}
$$

Indeed the derivative of order $p$ is
$(-1)^p Q^r\mathcal C_p Q^{s-r}X$, bounded by (1).
At fixed cutoff use finite input harmonics first,
then the bounds of §3 and the integral remainder.

Set $p=2$. For $s\le L\log V_s/V_s$ at fixed $L>0$,
the first-order term has the desired damping by (1).
The error also satisfies (2), since
$s e^{c s V_s}\le L(\log V_s)V_s^{-1+cL}$, bounded
for $cL<1$. For the larger times use the canonical
square to get $\|A\|\le C_k\sqrt\beta\|f\|_2$.
For the balanced potential column $Q^s A X$ satisfies
the same damping as in (3) times this operator bound,
by the same input cut, since $A$ is multiplication.
For the kinetic column, which has no such spatial cut,
use instead the following spectral estimate.

In kinetic cut (4) and (6) take $j=\lceil\sqrt\beta\log\beta\rceil$.
In (4) the right side is $o(V_s)$ and $u_l\le4l\log(1+l/\beta)$.
A union bound over the three directions and the lower
tail in (6) therefore give, for

$$
 H_{\rm tr}=\sum_{e\ {\rm spatial\ links}} u_{\min(l_e,j)},
 \qquad
 \|\mathbf1_{\{H_{\rm tr}<V_s\}}\Xi\|_2
                 \le C e^{-c V_s}\|\Xi\|_2 .                         \tag{5}
$$

Indeed impose $H_K\ge 3 V_s/2$ and require each direction
to contribute at most $V_s/6$ through labels $l_e\ge j$.
These exponential estimates extend to the shifts by
the same trace bound, using charged tails (3) in kinetic
cut (2). This multiplier is used for a support test only.
Its successive one-link increments are at most
$(j+2)/\beta\le1$ eventually. Each walk of length
$n\le V_s/8$ changes it by at most $2n+4$ by counting
the factors of **each individual leaf**. Thus on the
input $H_{\rm tr}\ge V_s$ every such walk has output
$H_K\ge H_{\rm tr}\ge V_s/2$ for large $N$.
There is no count of input harmonics in this implication.
The longer walks have total operator norm at most
$C_k\sqrt{\beta V_s}\exp(-cV_s)\|f\|_2$ even after
summing the absolute site profile. Consequently the
whole short sum has operator norm at most
$C_k\sqrt\beta\|f\|_2$ by subtraction from $A$.
This proves the needed bound on $Q^s A\Xi$.

With $u=\min(s,1)$ both separate terms now cost at most
$C_k\sqrt\beta e^{-c_0 u V_s}\|f\|_2\|X\|_2$.
Choose $L>4/c_0$ and finally $c<\min(c_0/2,1/(2L))$
also within (1). This absorbs $\sqrt\beta/u$ into the
exponential in the large range, proving (2).

For $b\ge1$ and **every** $0<\alpha<1$ the scalar
Laplace formulas in fractional decay §5 now give

$$
 \begin{aligned}
 \|[(b+H_K)^{-1},A]X\|_2&\le
 C_k(b+V_s)^{-2}\|f\|_2\|X\|_2,\\
 \|[(b+H_K)^\alpha,A]X\|_2&\le
 C_{k,\alpha}(b+V_s)^{\alpha-1}\|f\|_2\|X\|_2 .
 \end{aligned}                                                       \tag{6}
$$

The two integrals up to one use respectively $s$ and
$s^{-\alpha}$ times $e^{-(b+cV_s)s}$. The tails cost
$C_{k,\alpha}e^{-b-cV_s}$ in the same norm units.

The [finite tests](check_wilson_magnetic_generator_dec13.py)
check the uniform support, energy differences, repeated-link
blocks, anticommuting terms and the ordered Taylor coefficients.
These estimates do not compare the full two-arc Ward
determinants or divide by the damped gauge column.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
