# Improved physical rank and cyclic threshold from the unrestricted pressure

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01, D02 and E11.
Human operator Li Botao. OpenAI Codex GPT-6 /root/gauge, analysis and checks,
16 December 2026. Input main **26b129885a391399e506eb9781f6badb5f4d6e26**.

Use [reflected pressure (1)–(2)](overlap_reflected_pressure_dec16.md)
with all its hypotheses. In particular $N=32b$, $b=3^i\ge3$,
$V=N^4$, $\beta/\log N$ stays in a compact positive interval and

$$
 s=\beta^{-53/50},\qquad \eta=\beta s=\beta^{-3/50},\qquad
 u=\beta^{-1},\qquad x_b=2/(b+1).
$$

We retain the original full thermal half overlap, the positive
Majorana exponent, the smooth collar and the untwisted quartet input
of [cyclic masses §1](../chiral_flow_20261216/chiral/mass_quotient.md).
Use $a$ for the mass argument of $R_k,Z_k,A_k$ in that note to keep
it distinct from the pressure allowance $s$.

## 1. Vacuum bounds on the sea and cyclic ensembles

For $0\le m\le 9/10$, the free sum of squared reciprocal singular
values is at most $CV$ by [the thermal grid](../joint65_20261211/thermal_mass_response_dec12.md).
Consequently

$$
 0\le\log (Z_m/Z_0)\le CV(m^2+m/\beta+s)\le C'V(m^2+s)                \tag{1}
$$

by reflected pressure (2) and $\beta^{-2}=o(s)$.
For any fixed $B>0$ there is $C_B$ such that the common event

$$
 \mathcal G=
 \left\{\#\{\sigma_i(D)\le N^{-1/6}\}\le C_B V s/\beta\right\}
$$

counting all complex coordinates including the kernel, satisfies

$$
 \sup_{0\le m\le64N^{-1/4}}\frac1{Z_0}
            \int_{\mathcal G^c} p_m\,d\mu_\beta\le e^{-B V s}.        \tag{2}
$$

Indeed each singular coordinate counted here has massive value
at most $2N^{-1/6}$ eventually by the overlap circle, so inserting
$C_m(u)$ in place of $p_m$ gains at least
$\frac12\log(N^{1/6}u/2)\ge c\beta$ in log per such coordinate
on $p_m>0$. Integrate using reflected pressure (1) at $p=1$ and
(1) here. Fields with $p_m=0$ contribute zero on the left.

For every $k\ge2$ and $0<a\le64N^{-1/4}$, (2) holds with
$R_k(a)$ in place of $p_m$, since $p_0\le R_k(a)\le p_a$.
For $0<v<1$, put $y=\sqrt{v/(1-v)}/a$ and
$t=k\operatorname{arsinh}(y/k)$. Concavity gives
$t\ge\operatorname{arsinh}y$, so
$v\coth^2t\le v+v/y^2$. The endpoints follow by continuity.
In particular $0\le\log(Z_k(a)/Z_0)\le CVs$ throughout this
range. At $0<a\le x_b$ the cyclic response of cyclic masses (7)
also satisfies

$$
                 0\le A_k(a)\le C V s/\beta .                      \tag{3}
$$

Each summand $4k\tanh(t/k)/\sinh(2t)$ is at most two including
the zero limit. On $\sqrt v>N^{-1/6}$ one has
$y\ge N^{5/6}/64$ and
$4k\tanh(t/k)/\sinh(2t)\le4t/\sinh(2t)\le C N^{-5/3}\log N$
by monotonicity and the same lower bound on $t$. Apply the
rank bound on $\mathcal G$ and (2) on its complement, using
$Z_k(a)\ge Z_0$. This is a bound on the growing total response.
It leaves the test at two open.

In [pressure cutoff §§2–3](overlap_pressure_cutoff_dec16.md) replace
the old $s$ by the present one. The sole exceptional integral required
there is (2), since $x_b\sqrt y\le64N^{-1/4}$ for $0\le y\le N^{3/2}$.
In each dyadic sum starting at $d$ through $4t\le N^{-1/6}$ use
the new count $C_B V s/\beta$. Above this range the dimension
estimate still costs at most
$C\sqrt{\beta/s}\,(1+\log N)N^{-1/4}=o(1)$ relative to the first
bound for $d\le N^{-1/4}$. Thus both comparisons there hold with

$$
 \epsilon_L=\frac{L(\log(Nd))}{N d^3}\beta^{-103/100}.
$$

For the fixed weight $L(z)=1+z$ this gives bounded comparison at
$d=N^{-1/3}\beta^{-1/100}$. For its moving spatial weight with
$L(\log(Nd))\le1+c$ it gives bounded comparison at
$d=N^{-1/3}\beta^{-103/300}$ for bounded $c$. Multiplying either
$d$ by a diverging factor within the stated range makes the
respective $\epsilon_L$ vanish at fixed $c$. The low readings and
the forced zero marks in the original comparisons remain.

## 2. The matched integer and the imaginary coefficient bound

Write $p_{2j}$ for the coefficient of $m^{2j}$ in the full mass
polynomial and $P_{2j}$ for its integral as in
[coefficient laws §§1–5](overlap_coefficient_laws_dec13.md).
At all integers $0\le j\le j_{\rm f}(1/2)$ take the same matching
mass $m\in[0,1/2]$ with free mean mark count $j_{\rm f}(m)=j$.
For the same simultaneous imaginary shifts
$U_e(i\tau)=e^{i\tau X_e}U_e$, with all fundamental
traceless anti-Hermitian generators of norm at most one,

$$
 \boxed{\begin{aligned}
 e^{-CVs}&\le m^{2j}P_{2j}/Z_m\le1,\\
 \mathbb E_{\rm g}\!\left[
  \left(\frac{Z_{\rm g}}{P_{2j}}
    \sup_{X,|\tau|\le u}|p_{2j}(U(i\tau))|\right)^2\right]
          &\le e^{CVs}.
 \end{aligned}}                                                       \tag{4}
$$

At zero use $0^0=1$. We give the changes to the coefficient proof,
because a direct inversion at $m=0$ or a bound on the partition at
a positive circle radius independent of $V$ would not suffice.

* The event $E$ of coefficient laws §2 with at least $dV$ quartets
  in $[d,1-d]$ retains its pure failure estimate $e^{-B V}$ for
  arbitrarily large fixed $B$ by the same choice of threshold.
  Reflected pressure (1) transfers this by Cauchy–Schwarz to each
  sea. As there $cVm^2\le j\le CVm^2$. For $1\le j\le KVs$
  with $K$ fixed the middle quartets give
  $P_{2j}/Z_0\ge(cV)^j/(2j!)$. Equation (1) and $j!\le j^j$
  give (4), first line, in this range.
* For $j>KVs$ and $|z|\le1$, use the pressure increment from $m$
  to $m e^{z/2}\le\sqrt e/2<9/10$. Its deviation from the free
  increment is bounded by
  $CV(m|z|/\beta+s)\le C'(j z^2+Vs)$.
  Thus the centered log generating function of the sea mark
  count is bounded by $C(jz^2+Vs)$ as in coefficient laws (4).
  Taking the two tilts $\pm\sqrt{Vs/j}$ bounds the distance of
  the conditional mean from $j$ by $C_1\sqrt{jVs}$ with probability
  at least $3/4$. On intersecting $E$, the conditional log
  generating function has second derivative at least $c'j$ on
  $[-1,1]$. This follows by summing the tilted Bernoulli variances
  of the middle quartets. For $K>(C_1/c')^2$ the conditional tilt
  reaching the integer mean therefore has modulus at most
  $C_1\sqrt{Vs/j}/c'<1$. The integer-mean probability lower bound
  $1/(36V^2)$ of coefficient laws §3 applies, including deterministic
  marks. Undoing the tilt costs $C Vs$ in log by convexity.
  The intersection has probability at least half and $\log V=o(Vs)$,
  proving the first line throughout.
* For the second line use the circle $|w|=m$ when $j>0$, and
  $w=0$ for $j=0$. In the two-sign determinant comparison of
  coefficient laws (5), split instead at $m=\eta$.
  At $m\le\eta$ the dominating additive square
  $h=C(u^2+um)$ is at most $C's$. The shifted real comparison
  has $m'^2=(m^2+h)/(1+h)$, $|m'-m|\le\sqrt h$.
  Its log pressure change costs at most
  $CV(h+\sqrt h/\beta+s)\le C' V s$ by the free grid
  and reflected pressure (2). Use reflected pressure (1) for
  the second moment at $m'$.
* At $m>\eta$ the same normalized matrix estimate of coefficient
  laws (6) on $E$ costs $C V u^2/m^4$ in log. Indeed $u/m=o(1)$,
  and completing the square against the negative
  $cVm^2\sin^2\arg w$ term there uses
  $u^2/\eta^4=\beta^{-44/25}\le s$.
  Apply reflected pressure (1) at $m$. On $E^c$ the same
  $e^{CV}$ operator and partition bounds are absorbed by choosing
  $B$ large, using for example reflected pressure (8) and the
  free log bound. The resulting integrated second moment on the
  circle is in $Z_m$ units. Cauchy extraction costs precisely
  $m^{-2j}$, paid after division by $P_{2j}$ by the first line.
  This proves (4) with no boundedness assumption on $Z_m/Z_0$.

## 3. Translated rows under the actual coefficient laws

Use the law $p_{2j}\,d\mu_\beta/P_{2j}$ at any count in §2.
Then [volume rank (1)](overlap_volume_rank_dec13.md) holds with
$\eta=\beta^{-3/50}$, $r_b=\lceil V\eta/b\rceil$. Explicitly,
for every fixed $0<\epsilon<4$ and $1\le K\le N^{4-\epsilon}$
the average over all fine origins of the entire transported
row square at ternary width $a'\le b$ satisfies

$$
 \left\|
  \frac{1}{12(N/a')^4}\operatorname{Tr}_K
     \left(\frac1V\sum_x Q_{a',x}^TQ_{a',x}\right)
 \right\|_{L^{r_b}}\le C_\epsilon\eta .                              \tag{5}
$$

Here $\operatorname{Tr}_K$ sums the largest $K$ eigenvalues with
fractional final weight for noninteger $K$. To verify the change
of scales in that proof, observe the following.

1. The second line of (4) is the sole pressure hypothesis of
   [many-line cancellation (2)](many_line_cancellation_dec12.md),
   with divisor $P_{2j}$. Holomorphy follows by polynomial
   extraction. A product of $q$ centered tests on disjoint
   words with $L\ge C\beta$ selected links as specified there
   therefore has expectation bounded in modulus by
   $\exp(CVs-cqL/\beta)$ with any bounded exterior multiplier
   of modulus at most one.
2. For $M\le Vs$ words the same split at
   $k_0=\lceil A V\eta/L\rceil$ in
   [centered estimates (3)–(5)](overlap_sign_variance_dec13.md)
   costs $2^M\exp(CVs-ck_0L/\beta)\le e^{-Vs}$ by $\eta=\beta s$
   and fixed large $A$. The low-degree polynomial comparison
   is unchanged. In [rectangular words §3](overlap_rectangular_words_dec13.md)
   its exceptional norm price remains
   $\sqrt{12M}\,e^{-Vs/q}\le C\sqrt q$ for $1\le q\le V$.
3. Both [longitudinal runs §§2–5](overlap_longitudinal_runs_dec13.md)
   and volume rank §§2–5 use widths $w$ bounded below by a fixed
   positive power of $N$ after excluding their elementary cases.
   This holds since $\eta^{-1}$ grows only as a fixed power of
   $\beta$. At each used child width $h\ge w$ the respective
   radices are $B=81,9$, word counts $M=V/(27 B^4 h)$ and
   $L\ge c h$. Thus $M\le Vs$, $L\ge C\beta$ and
   $(k_0+2r_b)/M\le C(\eta+h/V)\le C'\eta$, using $h\le b$.
   In the runs proof with rank $k\le a'N^{-\epsilon'}$,
   $0<\epsilon'<1$, the term $3k\log^2(2V)/h$ is
   $O(N^{-7\epsilon'/8}\log^2(2V))=o(\eta)$.
   Its stopping depth $J$ still costs $O(\log\beta)$ because
   the discarded relative trace decreases geometrically. Hence
   $(B^{4J}/\eta)(w/a')^3\le1$ eventually.
   In volume rank (5) the discarded cost at relative weight
   $\rho_t$ remains at most
   $C\rho_t N^{-5\epsilon/12}\log^2(2V)/\eta\le C'\rho_t\eta$.
   The same geometric sums and bounded numbers of width
   reductions give (5).

## 4. Contact and the cyclic response

Fix the original $4l$ rows $Q$ at finitely many terminal sites and
use the doubled coefficients $p_{2j}^Q$ of
[ordered pressure (1)](overlap_ordered_pressure_dec13.md).
Set $K=\lfloor N^3/4\rfloor$. For every $1\le j\le l$ the
ordered pressure estimate there holds with the present $\eta$.
Indeed (5) applies at rank $4K$ and count $j$. The two ordered
densities $B=R_{1,j}$ and $B=[t^j]F_1$ of that note satisfy
$0\le B\le p_{2j}\le\binom{3V}{j} B$ by exchange, including
at zeros. Hölder on the normalized $B$ law costs at most
$\binom{3V}{j}^{1/r_b}$, bounded since $j\log(3V)/r_b\to0$.
The origin average in ordered pressure (3) and its ensuing
saturated-sector calculation are fieldwise, unchanged. In
particular we have used (5) only for the coefficient laws.

For $k\ge2$ and $0<a\le x_b$ this gives

$$
 \boxed{\displaystyle
 T_j=\frac{x_b^{2j}}{Z_0}\int p_{2j}^Q\,d\mu_\beta
   \le C_l (x_b/a)^{2j}\beta^{-3/50}\frac{Z_k(a)}{Z_0}.}              \tag{6}
$$

Use [the noncontact comparison](../chiral_flow_20261216/noncontact.md)
at the new scale. In detail the first $j$ replacements in
$a^{2j}R_{1,j}$ cost at most $R_k(a)$ since
$v\coth^2 t\ge\max(v,a^2(1-v))$ by $t\le y$ and $\tanh t\le t$,
including the endpoints. Every later product from $[t^j]F_{K+1}$
vanishes if the vacuum vanishes. On invertible fields it costs
at most $p_0 r^j$ after weighting by $a^{2j}$, for
$r=a^2(1-v_{K+1})/v_{K+1}$ in increasing order.
If $r\le16/\log^2 K$, use this bound directly. Else each of
the first $K$ factors of $R_k(a)/p_0$ is at least
$1+4e^{-2/\sqrt r}\ge1+4/\sqrt K$. The first $j$ pay $r^j$,
so the rest give a saving of $e^{-\sqrt K}$ eventually.
Since $1/\log^2 K=o(\eta)$ and $Z_k(a)\ge Z_0$, this proves (6).

For the contact error $D_N$ defined in that comparison, retain
its full supremum over nonnegative site weights and let
$\Delta=\sum_{j=1}^l T_j$. Then $D_N\le\sqrt{\Delta(2+\Delta)}$
by [all-weight supremum (4)](overlap_all_weight_supremum_dec13.md).
At $a/x_b$ bounded below, a cyclic ratio $O(\beta^{3/50})$
therefore suffices for bounded terminal words. A bounded ratio
gives $D_N\le C_l'\beta^{-3/100}$. Conversely if $D_N\ge d_0>0$
eventually, $\Delta\ge\sqrt{1+d_0^2}-1$. By (6) and
[cyclic masses (8)](../chiral_flow_20261216/chiral/mass_quotient.md),

$$
 \frac{Z_k(a)}{Z_0}\ge c_{l,d_0}(a/x_b)^{2l}\beta^{3/50},
 \qquad
 A_k(a)\ge 2-C_{l,d_0}(x_b/a)^{2l}\beta^{-3/50}.
$$

In particular a persistent signal excludes a uniform response
strictly below two at $a=x_b\beta^{-\alpha}$ for
$0\le\alpha<3/(100l)$. These are implications. The estimates in
§1 still allow an extensive logarithm and do not supply either
the polynomial upper bound or a nonzero physical signal.

[Exact checks](check_overlap_reflected_pressure_dec16.py) test
the powers and finite identities. From this directory
`python3 -I -B check_overlap_reflected_pressure_dec16.py` returned

```text
Folded faces, interpolation entries, shifted mass pairs, mass laws, cyclic factors: 2248 441 1200 63 660
Pressure and translated trace powers: 53/50 3/50
```

They give no asymptotic certification independently of the proofs.

Signed by OpenAI Codex GPT-6 /root/gauge under Li Botao.
