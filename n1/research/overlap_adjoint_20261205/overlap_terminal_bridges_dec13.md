# A bounded number of ratios for the physical terminal normalization

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation and
diagnostics. 13 December 2026, Los Angeles.

## 1. Result on the original link integral

Keep the [two mass polynomial, §§1–2](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1** on the full thermal
adjoint half overlap with periodic links and spatial spin,
antiperiodic gluino time, positive Majorana exponent and the original
smooth gauge collar. Take $N=32b$, $b=3^j\ge3$, $V=N^4$,
$\beta/\log N$ in a compact positive interval, $R=6\cdot32^4$,
$x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$. The mass arguments on the
transported terminal rows and the complementary coordinates are
$x_b s$ and $x_b t$. Use the original complete nonnegative polynomial
$H_U(s,t)$ at links $U$, with counts $A\le R$, $B\ge0$, and integral
$H_b(s,t)$ against $d\mu_\beta$. In particular $H_b(t,t)=Z_{x_b t}$.
All monomials including those supported on vacuum-null fields enter.

We give an adaptive evaluation of

$$
  L_0=\log\frac{H_b(1,0)}{Z_0},\qquad Z_0=H_b(0,0)>0.
$$

The physical top divided by the vacuum is $s_b^R\exp L_0$.
By the [terminal equivalence](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**, boundedness of $L_0$
at fixed resolution is equivalent to boundedness of all the original
terminal words against bounded gauge spectators.

For sufficiently large $N$ fix $t=\exp(-V/\beta)$ and vary only
$t\le s\le1$. All ensembles sampled below use **strictly positive**
masses. Denote their gauge probabilities by
$\nu_s=H_U(s,t)d\mu_\beta/H_b(s,t)$, suppressing $t$.
There is a partition with at most $16R+1$ steps. Each step uses
a nonnegative observable center and two probabilities at least
$1/32$. The exact logarithm is a sum of the centers, differences of
the logs of these probabilities and a bounded endpoint correction.
In particular, even if $L_0$ diverges, the number of required ratios
and the absolute accuracy needed on each probability at fixed target
precision are independent of $N$.

Given independent exact gauge draws at requested masses, for
$0<\varepsilon,\alpha<1/2$ the procedure below estimates $L_0$ to
absolute error $\varepsilon$ with failure probability at most $\alpha$
using at most

$$
 C\left[J\log(8J/\alpha)+R^2\varepsilon^{-2}\log(2/\alpha)\right],
 \quad
 J=(16R+1)(2+\lceil\log_2\lceil8RV/\beta\rceil\rceil)             \tag{1}
$$

draws, for a numerical constant $C$. The first term finds the masses.
Compare the [positive mass ladder, (3)–(6)](physical_mass_conditioning_and_ladder.md)
which uses a power of the volume in its step count. Here separate
terminal and complementary masses and access to the positive tilted
gauge laws are essential. Neither an efficient sampler nor a uniform
bound on the centers is asserted. The terminal rank is fixed but large.

## 2. The endpoint and the measurable ratios

The only large-volume input for the chosen $t$ is
$\log(Z_{x_b}/Z_0)\le C V\beta^{-221/220}$ from
[the integrated pressure estimate (3)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**.
Indeed every term with $B>0$ costs at most $t$ times its value at
$(1,1)$ for $s\le1$. At $(t,t)$ the nonconstant terms cost at most
$t^2$ by evenness. Thus

$$
 0\le H_b(1,t)-H_b(1,0)\le t Z_{x_b},\qquad
 0\le H_b(t,t)-Z_0\le t^2 Z_{x_b}.
$$

Both errors divided by $Z_0$ are at most $e^{-V/(2\beta)}$ eventually.
For an *exact* correction take the two means

$$
 p_1=\mathbb E_{\nu_1}\frac{H_U(1,0)}{H_U(1,t)},\qquad
 p_0=\mathbb E_{\nu_t}\frac{H_U(0,0)}{H_U(t,t)} .
$$

Both readings belong to $[0,1]$, both means are at least $1/2$
eventually, and

$$
 L_0=\log\frac{H_b(1,t)}{H_b(t,t)}+\log p_1-\log p_0.               \tag{2}
$$

These are probabilities of $B=0$ and $A+B=0$ in the respective
joint laws. Their evaluation never divides by a zero-mass
Pfaffian. For strictly positive arguments alone, omitting the last
two logs costs at most $e^{-V/(2\beta)}$ since they have the same
sign and $\log(1+v)\le v$ for $v\ge0$. At any finite cutoff the
argument works for any $0<t<1$ with the two means at least $1/2$,
using $\log(1/t)$ in place of $V/\beta$ in (1).

For $t\le a<d\le1$ set

$$
  \ell(U)=\log\frac{H_U(d,t)}{H_U(a,t)},\qquad
  y=\log\frac{H_b(d,t)}{H_b(a,t)} .
$$

Both lie in $[0,R\log(d/a)]$ by positivity. The ratio at each
field can be evaluated at terminal size. With $m=x_b t$,
$D_m=D+m(1-D)$ and $B_m=Q_b(1-D)D_m^{-1}Q_b^T$,

$$
  \ell=\tfrac12\log
    \frac{\det(1+x_b(d-t)B_m)}{\det(1+x_b(a-t)B_m)} .               \tag{3}
$$

For the November [Safe.polar_square, Safe.polar_star and WilsonFrame.gw,
lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
the safe Hermitian kernel has nonzero spectrum, so its sign squares
to one by spectral calculus. Multiplication by chirality gives a
unitary $2D-1$ on the whole space. Hence
$D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$ and $D_m$ is invertible,
including on fields contributing through saturation. Apply
[the doubled integral (1)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905** to square each
polynomial. Factor out $D_m$ and exchange rectangular determinant
factors as in [positive parity (4)](overlap_positive_parity_dec13.md).
Each positive polynomial is at least $H_U(t,t)>0$.
This gives (3) with no phase choice. The solve for $D_m$ still
involves the entire fine lattice.

## 3. A comparison that tests its own accuracy

For a real center $c$ use two bounded readings

$$
  P(c)=\mathbb E_{\nu_a}\min(1,e^{\ell-c}),\qquad
  Q(c)=\mathbb E_{\nu_d}\min(1,e^{c-\ell}).
$$

Since $d\nu_d/d\nu_a=e^{\ell-y}$,

$$
      y=c+\log P(c)-\log Q(c),\qquad
      P(y)=Q(y)=1-\|\nu_d-\nu_a\|_{\rm TV}.                         \tag{4}
$$

Here total variation distance is the supremum over events, half the
integral of the absolute density difference. Changing $c$ from $y$
decreases either mean by at most a factor $\exp(|c-y|)$.

A trial takes the sample median $c$ of $\ell$ under $\nu_a$ and
fresh sample means for $P(c),Q(c)$ in their respective laws. Accept
when both estimates are at least $1/16$. The following two statements
hold on a single high-probability event for all trials.

* Every accepted pair has both true means at least $1/32$.
* Every rejected pair has total variation distance greater than $1/8$.

Indeed request mean errors at most $1/32$. If distance is at most
$1/8$, then under $\nu_a$ the upper tail $\ell>y+\log8$ has
probability at most $1/8$ by the expectation of $e^{\ell-y}$.
The lower tail $\ell<y-\log8$ has probability at most $1/8$ under
$\nu_d$ by the reciprocal identity, hence at most $1/4$ under
$\nu_a$. Therefore except for the median sampling error,
$|c-y|\le\log8$ and both means are at least $7/64$. Even after
the stated mean error this trial passes.

For definiteness use an odd sample count $n\ge512\log(16J/\alpha)$
in each of the three batches. For independent readings in $[0,1]$
the one-sided error bound at deviation $v$ is $\exp(-2nv^2)$.
Indeed the second derivative of the log moment generating function
of one reading is a tilted variance at most $1/4$. Integrate twice
after centering and optimize the exponential Markov bound.
Apply this also to the two median tail indicators with deviation
$1/4$. Conditional on past trials the same bounds apply. A union
bound over at most $J$ trials costs at most $\alpha/2$.

## 4. Finding the steps without knowing any partition function

The gauge distance obeys a stronger bound than a worst-case
determinant estimate. Denote by $\bar A(s)$ the mean of $A$ in the
full gauge and monomial probability at $(s,t)$. Then

$$
 \|\nu_d-\nu_a\|_{\rm TV}
 \le \bar A(d)-\bar A(a),\qquad
 \|\nu_d-\nu_a\|_{\rm TV}\le1-e^{-R\log(d/a)}.                       \tag{5}
$$

For the first bound the joint likelihood ratio is $(d/a)^A e^{-y}$.
On the joint space the maximizing event for the signed difference
is thus an upper tail of $A$. Each upper-tail probability increases
under this tilt by the covariance of two increasing functions of
one count, divided by the normalizing factor. The covariance is
nonnegative by taking two independent copies and multiplying the
increments. The sum of differences of all tails at integers
$1,\ldots,R$ is exactly the difference of means. Restricting the
test events to gauge events proves the inequality. For the second
bound the gauge likelihood ratio is at least $e^{-R\log(d/a)}$.

On the log interval from $\log t$ to zero make
$K=\lceil8R\log(1/t)\rceil$ equal steps. Adjacent nodes pass by
(5). Starting at node $i$, first test node $K$ and finish if it
passes. Otherwise keep an accepted lower index (initially $i$ with
the identity comparison) and a rejected upper index $K$. Test the
integer midpoint against $i$ until the two indices differ by one,
replacing the bound of the corresponding outcome. Move to the
accepted index $j$ and retain its center. Always $j>i$ since the
adjacent comparison passes. No monotonicity of trial outcomes is
needed. Each move other than the final one has a rejection at $j+1$,
so by (5)

$$
                  \bar A(s_{j+1})-\bar A(s_i)>1/8 .
$$

Here $s_i$ denotes the mass argument of node $i$. Each elementary
grid step occurs in at most two such extended intervals since starts
and accepted ends strictly increase. The sum of increments is at
most $2R$. Consequently fewer than $16R$ nonfinal moves occur.
Stop with declared failure if the trial budget $J$ is exhausted or
a move stalls. This cannot happen on the event of §3.

Summing (4) with (2) gives the deterministic certificate

$$
 \boxed{\displaystyle
    \left|L_0-\sum_{i\ {\rm accepted\ steps}} c_i\right|
            \le (16R+1)\log32+\log2 .}                             \tag{6}
$$

One may equally use population medians and exact means with the
same pass rule. Since all centers are nonnegative, at fixed
resolution a uniform upper bound on the largest selected center
is necessary and sufficient for terminal normalization.
The constants in (6) are large. For numerical accuracy use the
ratios in (4) as follows.

## 5. Estimating the sum of logs at quadratic cost in the rank

Condition on a successful selection with the true lower bounds.
There are $M\le2(16R+1)+2$ signed logarithms of probabilities
including the two in (2). Convert each bounded reading to an
independent Bernoulli trial by comparison to a fresh uniform
variable. For a mean $p\ge1/32$, count failures $F$ before the
first success. Put $W=\sum_{j=1}^{F}1/j$ with empty value zero.
Then

$$
  \mathbb E W=\sum_{j\ge1}(1-p)^j/j=-\log p,\qquad
  \mathbb E W^2\le\mathbb E F^2
        =(1-p)(2-p)/p^2\le2048.
$$

Replace each $\log p$ by $-W$. One repetition with these independent logarithm
estimates has variance at most $2048M$ and costs at most $32M$
draws in expectation. Add the measured centers exactly.
Average $n'=\lceil32768M/\varepsilon^2\rceil$ repetitions.
The probability of error above $\varepsilon$ is at most $1/16$
by Chebyshev. Cap that batch at $512M n'$ draws and count overflow
as failure. The chance of overflow is at most $1/16$ by Markov.
These are bounds for the uncapped experiment, so truncation needs
no assumption of unbiasedness. Independent batches with an odd
count at least $8\log(2/\alpha)$ and their median give conditional
failure at most $\alpha/2$ by the same bounded-tail estimate.
Together with §3 this proves (1).

For any fixed ordered word $F_0$ on $2h$ terminal unit rows the
[zero-centered disk (1)](overlap_zero_centered_disk_dec13.md)
**b46233a76f1928e085a4d9e824a73237405caea2** at $(1,0)$ gives
$|F_0(U)|\le2^h H_U(1,0)$. Hence $F_0(U)/H_U(1,t)$ is a bounded
reading in $\nu_1$, also with a bounded gauge spectator, retaining
every noise contact. Its mean times $\exp(L_0)/p_1$ is the
normalized word. This controls sampling in units of the terminal
integral. Absolute error in vacuum units may grow with $\exp L_0$.

The unresolved physical estimate is a uniform bound on the
selected determinant centers or equivalently on $L_0$.
The argument requires neither dropping null fields nor a mixing
time claim. The small $t$ can demand high arithmetic precision.
No physical gauge samples were generated in the
[exact finite checks](check_overlap_terminal_bridges_dec13.py).
There is no score or all-depth induction claim.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
